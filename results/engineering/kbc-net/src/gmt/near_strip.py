"""Component 4: thin sparse near-field strip with exact equivariant message passing.

Edge set E_near (directed, both directions), degree d_near << N:
  type 0  chain       |i - j| = 1
  type 1  window      2 <= |i - j| <= w          (w = 4)
  type 2  chord       given nested (outerplanar) chord pairs
  type 3  coupling    top-k ensemble partners from Component 2
  type 4  proximity   dynamic k nearest neighbours from the tree order of Component 3

Message passing (E(D)-equivariant, D = current fiber dimension):

  m_ij  = phi_e(g_i, g_j, rbf(|x_i - x_j|), type_ij, value_ij [, R_i^T (x_j - x_i)])
  g_i  <- g_i + phi_n(g_i, sum_j m_ij / deg_i)
  x_i  <- x_i + sum_j (x_i - x_j) / (1 + |x_i - x_j|) phi_x(m_ij) / deg_i,   |phi_x| <= 1/4

The local coordinates R_i^T (x_j - x_i) enter only in the SE(3) frame blocks; they are invariant.

Hard-sphere term on every strip edge with |x_i - x_j| < r_min:

  E_rep = sum_(i,j) relu(r_min - |x_i - x_j|)^2,
  x_i  <- x_i + eta sum_j relu(r_min - d_ij) (x_i - x_j) / d_ij.

(c) 2026 Vlad-Andrei Pomirleanu.
"""
from __future__ import annotations

from dataclasses import dataclass

import mlx.core as mx
import mlx.nn as nn
import numpy as np

N_TYPES = 5
N_RBF = 8
RBF_MAX = 12.0


@dataclass
class StaticEdges:
    src: np.ndarray
    dst: np.ndarray
    etype: np.ndarray
    value: np.ndarray


def static_edges(N: int, window: int = 4, chords: np.ndarray | None = None,
                 corr_idx: np.ndarray | None = None, corr_val: np.ndarray | None = None) -> StaticEdges:
    src, dst, et, val = [], [], [], []
    for o in range(1, window + 1):
        i = np.arange(N - o)
        t = 0 if o == 1 else 1
        for a, b in ((i, i + o), (i + o, i)):
            src.append(a), dst.append(b), et.append(np.full(len(a), t)), val.append(np.zeros(len(a)))
    if chords is not None and len(chords):
        c = np.asarray(chords, np.int64)
        for a, b in ((c[:, 0], c[:, 1]), (c[:, 1], c[:, 0])):
            src.append(a), dst.append(b), et.append(np.full(len(a), 2)), val.append(np.zeros(len(a)))
    if corr_idx is not None:
        k = corr_idx.shape[1]
        i = np.repeat(np.arange(N), k)
        j = corr_idx.reshape(-1)
        v = np.asarray(corr_val, np.float64).reshape(-1)
        v = np.where(np.isfinite(v), v, 0.0)
        for a, b in ((j, i), (i, j)):
            src.append(a), dst.append(b), et.append(np.full(len(a), 3)), val.append(v)
    return StaticEdges(np.concatenate(src), np.concatenate(dst), np.concatenate(et).astype(np.int64),
                       np.concatenate(val).astype(np.float32))


def batch_edges(se: StaticEdges, B: int, N: int, knn: np.ndarray | None):
    """Static edges replicated over B fibers plus per-fiber proximity edges; global node ids b*N + i."""
    off = (np.arange(B) * N)[:, None]
    src = (se.src[None] + off).reshape(-1)
    dst = (se.dst[None] + off).reshape(-1)
    et = np.tile(se.etype, B)
    val = np.tile(se.value, B)
    if knn is not None:
        k = knn.shape[2]
        i = np.repeat(np.arange(N), k)[None] + off
        j = knn.reshape(B, -1) + off
        keep = (i != j).reshape(-1)
        src = np.concatenate([src, j.reshape(-1)[keep]])
        dst = np.concatenate([dst, i.reshape(-1)[keep]])
        et = np.concatenate([et, np.full(int(keep.sum()), 4)])
        val = np.concatenate([val, np.zeros(int(keep.sum()), np.float32)])
    deg = np.bincount(dst, minlength=B * N).astype(np.float32)
    return dict(src=mx.array(src.astype(np.int32)), dst=mx.array(dst.astype(np.int32)),
                etype=mx.array(et.astype(np.int32)), value=mx.array(val.astype(np.float32)),
                inv_deg=mx.array(1.0 / np.maximum(deg, 1.0)), n_edges=len(src))


def rbf(d: mx.array) -> mx.array:
    mu = mx.linspace(0.0, RBF_MAX, N_RBF)
    s = RBF_MAX / (N_RBF - 1)
    return mx.exp(-((d[..., None] - mu) / s) ** 2)


class StripLayer(nn.Module):
    def __init__(self, d_f: int, frame: bool = False):
        super().__init__()
        self.frame = frame
        self.type_emb = nn.Embedding(N_TYPES, 8)
        n_in = 2 * d_f + N_RBF + 8 + 1 + (3 if frame else 0)
        self.e1 = nn.Linear(n_in, d_f)
        self.e2 = nn.Linear(d_f, d_f)
        self.x_head = nn.Linear(d_f, 1)
        self.n1 = nn.Linear(2 * d_f, d_f)
        self.n2 = nn.Linear(d_f, d_f)
        self.norm = nn.LayerNorm(d_f)

    def __call__(self, g, X, E, R=None):
        """g: (B*N, F), X: (B*N, D), R: (B*N, 3, 3) or None. Returns g update, x update, mean message."""
        src, dst = E["src"], E["dst"]
        gn = self.norm(g)
        dx = mx.take(X, dst, axis=0) - mx.take(X, src, axis=0)          # x_i - x_j
        d = mx.sqrt((dx * dx).sum(-1) + 1e-8)
        feats = [mx.take(gn, dst, axis=0), mx.take(gn, src, axis=0), rbf(d),
                 self.type_emb(E["etype"]), E["value"][:, None]]
        if self.frame:
            Ri = mx.take(R, dst, axis=0)
            feats.append(mx.einsum("eab,ea->eb", Ri, -dx) / 4.0)          # R_i^T (x_j - x_i)
        m = self.e2(nn.silu(self.e1(mx.concatenate(feats, axis=-1))))
        inv = E["inv_deg"][:, None]
        agg = mx.zeros((g.shape[0], m.shape[-1])).at[dst].add(m) * inv
        dg = self.n2(nn.silu(self.n1(mx.concatenate([gn, agg], axis=-1))))
        w = mx.tanh(self.x_head(m)) * 0.25
        dX = mx.zeros(X.shape).at[dst].add(dx / (1.0 + d[:, None]) * w) * inv
        return dg, dX, agg


def repulsion(X: mx.array, E, r_min: float = 1.0):
    """Hard-sphere displacement and energy over the strip edges (global ids)."""
    src, dst = E["src"], E["dst"]
    dx = mx.take(X, dst, axis=0) - mx.take(X, src, axis=0)
    d = mx.sqrt((dx * dx).sum(-1) + 1e-8)
    over = mx.maximum(r_min - d, 0.0)
    step = mx.zeros(X.shape).at[dst].add(dx * (over / d)[:, None])
    return step, (over * over).sum() * 0.5
