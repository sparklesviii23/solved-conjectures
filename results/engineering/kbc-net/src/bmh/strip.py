"""Pillar 4: log-dilated geodesic strip with E(D)-equivariant message passing (GPU edge lists).

Edge types (directed, both directions), O(N) edges in total:
  0 chain       |i - j| = 1
  1 window      |i - j| in {2, 3, 4}
  2 dilated     |i - j| in {8, 16, 32, 64}   (with types 0-1: |i - j| in {1, 2, 4, ..., 64})
  3 chord       known chord pairs
  4 contact     E_corr from the Woodbury precision (values: raw correlation, partial correlation)
  5 proximity   dynamic k nearest neighbours from the GPU hash (per fiber, per block)

Message passing on fiber coordinates x (dimension D):
  m_ij = phi_e(g_i, g_j, rbf(|x_i - x_j|), type_ij, values_ij [, R_i^T (x_j - x_i)])
  g_i <- g_i + phi_n(g_i, sum_j m_ij / deg_i)
  x_i <- x_i + sum_j (x_i - x_j) / (1 + |x_i - x_j|) tanh(a(m_ij)) s(m_ij) / deg_i,
  s(m) = S0 exp(clip(b(m), -2, 2)): an adaptive per-edge step in (S0 e^-2, S0 e^2) instead of a fixed 1/4.
Hard-sphere displacement and energy on every edge with |x_i - x_j| < r_min, as in GMT-Net.

(c) 2026 Vlad-Andrei Pomirleanu.
"""
from __future__ import annotations

import mlx.core as mx
import mlx.nn as nn

N_TYPES = 6
N_RBF = 8
RBF_MAX = 12.0
DILATIONS = (8, 16, 32, 64)
S0 = 0.25


def _pairs(N, offsets, t):
    src, dst, et = [], [], []
    for o in offsets:
        if o >= N:
            continue
        i = mx.arange(N - o, dtype=mx.int32)
        for a, b in ((i, i + o), (i + o, i)):
            src.append(a), dst.append(b), et.append(mx.full(a.shape, t, dtype=mx.int32))
    return src, dst, et


def static_edges(N: int, chords: mx.array, corr=None, window: int = 4, dilated: bool = True):
    """Static edge lists (MLX). corr = (idx (N, k), rho, raw, valid) or None."""
    src, dst, et = _pairs(N, [1], 0)
    for o, t in ((list(range(2, window + 1)), 1), (list(DILATIONS) if dilated else [], 2)):
        s, d, e = _pairs(N, o, t)
        src += s
        dst += d
        et += e
    vals = [mx.zeros((sum(a.shape[0] for a in src), 2))]
    ew = [mx.ones((sum(a.shape[0] for a in src),))]
    if chords.shape[0]:
        c = chords.astype(mx.int32)
        for a, b in ((c[:, 0], c[:, 1]), (c[:, 1], c[:, 0])):
            src.append(a), dst.append(b), et.append(mx.full(a.shape, 3, dtype=mx.int32))
            vals.append(mx.zeros((a.shape[0], 2)))
            ew.append(mx.ones((a.shape[0],)))
    if corr is not None:
        idx, rho, raw, valid = corr
        k = idx.shape[1]
        i = mx.repeat(mx.arange(N, dtype=mx.int32), k)
        j = idx.reshape(-1).astype(mx.int32)
        v = mx.stack([raw.reshape(-1), rho.reshape(-1)], axis=-1)
        w = valid.reshape(-1).astype(mx.float32)
        for a, b in ((j, i), (i, j)):
            src.append(a), dst.append(b), et.append(mx.full(a.shape, 4, dtype=mx.int32))
            vals.append(v)
            ew.append(w)
    return dict(src=mx.concatenate(src), dst=mx.concatenate(dst), etype=mx.concatenate(et),
                value=mx.concatenate(vals), ew=mx.concatenate(ew), N=N)


def batch_edges(se, B: int, N: int, nb=None, nb_valid=None):
    """Static edges replicated over B fibers plus per-fiber proximity edges; global ids b N + i."""
    off = (mx.arange(B, dtype=mx.int32) * N)[:, None]
    E = se["src"].shape[0]
    src = (se["src"][None] + off).reshape(-1)
    dst = (se["dst"][None] + off).reshape(-1)
    et = mx.broadcast_to(se["etype"][None], (B, E)).reshape(-1)
    val = mx.broadcast_to(se["value"][None], (B, E, 2)).reshape(-1, 2)
    ew = mx.broadcast_to(se["ew"][None], (B, E)).reshape(-1)
    if nb is not None:
        k = nb.shape[-1]
        i = (mx.repeat(mx.arange(N, dtype=mx.int32), k)[None] + off).reshape(-1)
        j = (nb.reshape(B, N * k) + off).reshape(-1)
        src = mx.concatenate([src, j])
        dst = mx.concatenate([dst, i])
        et = mx.concatenate([et, mx.full(j.shape, 5, dtype=mx.int32)])
        val = mx.concatenate([val, mx.zeros((j.shape[0], 2))])
        ew = mx.concatenate([ew, nb_valid.reshape(-1).astype(mx.float32)])
    deg = mx.zeros((B * N,)).at[dst].add(ew)
    return dict(src=src, dst=dst, etype=et, value=val, ew=ew, inv_deg=1.0 / mx.maximum(deg, 1.0))


def rbf(d: mx.array) -> mx.array:
    mu = mx.linspace(0.0, RBF_MAX, N_RBF)
    s = RBF_MAX / (N_RBF - 1)
    return mx.exp(-((d[..., None] - mu) / s) ** 2)


class StripLayer(nn.Module):
    def __init__(self, d_f: int, frame: bool = False):
        super().__init__()
        self.frame = frame
        self.type_emb = nn.Embedding(N_TYPES, 8)
        n_in = 2 * d_f + N_RBF + 8 + 2 + (3 if frame else 0)
        self.e1 = nn.Linear(n_in, d_f)
        self.e2 = nn.Linear(d_f, d_f)
        self.x_head = nn.Linear(d_f, 2)
        self.n1 = nn.Linear(2 * d_f, d_f)
        self.n2 = nn.Linear(d_f, d_f)
        self.norm = nn.LayerNorm(d_f)

    def __call__(self, g, X, E, R=None):
        """g (B N, F), X (B N, D), R (B N, 3, 3) or None -> (dg, dX)."""
        src, dst = E["src"], E["dst"]
        gn = self.norm(g)
        dx = mx.take(X, dst, axis=0) - mx.take(X, src, axis=0)             # x_i - x_j
        d = mx.sqrt((dx * dx).sum(-1) + 1e-8)
        feats = [mx.take(gn, dst, axis=0), mx.take(gn, src, axis=0), rbf(d), self.type_emb(E["etype"]),
                 mx.tanh(E["value"])]
        if self.frame:
            Ri = mx.take(R, dst, axis=0)
            feats.append(mx.einsum("eab,ea->eb", Ri, -dx) / 4.0)               # R_i^T (x_j - x_i)
        m = self.e2(nn.silu(self.e1(mx.concatenate(feats, axis=-1)))) * E["ew"][:, None]
        inv = E["inv_deg"][:, None]
        agg = mx.zeros((g.shape[0], m.shape[-1])).at[dst].add(m) * inv
        dg = self.n2(nn.silu(self.n1(mx.concatenate([gn, agg], axis=-1))))
        ab = self.x_head(m)
        w = mx.tanh(ab[:, 0]) * S0 * mx.exp(mx.clip(ab[:, 1], -2.0, 2.0)) * E["ew"]
        dX = mx.zeros(X.shape).at[dst].add(dx / (1.0 + d[:, None]) * w[:, None]) * inv
        return dg, dX


def repulsion(X: mx.array, E, r_min: float = 1.0):
    src, dst = E["src"], E["dst"]
    dx = mx.take(X, dst, axis=0) - mx.take(X, src, axis=0)
    d = mx.sqrt((dx * dx).sum(-1) + 1e-8)
    over = mx.maximum(r_min - d, 0.0) * E["ew"]
    step = mx.zeros(X.shape).at[dst].add(dx * (over / d)[:, None])
    return step, (over * over).sum() * 0.5
