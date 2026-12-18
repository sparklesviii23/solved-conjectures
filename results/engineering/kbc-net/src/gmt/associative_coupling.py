"""Component 2: associative factored ensemble coupling M^T (M V).

M in R^{S x N x c_m} is an ensemble of S noisy observations of N vertices. The dense pair coupling
J = M^T M / S (N x N per channel pair) is never formed:

    U   = M V                      (S x c_m x r)      O(S N c_m r) time, O(S c_m r) memory
    U'  = channel mixing of U      (S x c_m x r)
    out = M^T U' / S               (N x r)            O(S N c_m r) time

By associativity, out = (M^T W M / S) V exactly, with W the channel-mixing matrix.

Sparse coupling edges E_corr. The score of a pair (i, j) is the channel-summed correlation
C_ij = sum_{s,c} M_sic M_sjc / S. Two extractors are provided:
  * `topk_exact`: blockwise screening, O(N^2 S c_m) time and O(block N) memory (no N x N array);
  * `topk_sketch`: candidate pairs from sorted random projections of the normalised vertex vectors,
    then exact scores of the candidates: O(P N log N + P N w S c_m) time, O(N w) memory.

(c) 2026 Vlad-Andrei Pomirleanu.
"""
from __future__ import annotations

import mlx.core as mx
import mlx.nn as nn
import numpy as np


def mtmv(M: mx.array, V: mx.array, W: mx.array | None = None) -> mx.array:
    """(M^T W M / S) V without forming M^T M. M: (S, N, c), V: (N, r), W: (c, c) or None."""
    S = M.shape[0]
    U = mx.einsum("snc,nr->scr", M, V)
    if W is not None:
        U = mx.einsum("scr,dc->sdr", U, W)
    return mx.einsum("snd,sdr->nr", M, U) / S


def dense_coupling(M: mx.array) -> mx.array:
    """Explicit J = M^T M / S of shape (N, N, c, c); reference only (O(S N^2 c^2))."""
    return mx.einsum("sic,sjd->ijcd", M, M) / M.shape[0]


class EnsembleCoupling(nn.Module):
    """h <- h + W_out (M^T W_mix M / S) W_in LN(h), with a learned channel mixing W_mix."""

    def __init__(self, d: int, c_m: int, r: int = 16):
        super().__init__()
        self.norm = nn.LayerNorm(d)
        self.inp = nn.Linear(d, r, bias=False)
        self.mix = mx.eye(c_m) + 0.01 * mx.random.normal((c_m, c_m))
        self.out = nn.Linear(r, d)
        self.scale = mx.array(0.1)

    def __call__(self, h: mx.array, M: mx.array) -> mx.array:
        v = self.inp(self.norm(h))
        u = mtmv(M, v, self.mix)
        n = mx.sqrt((u * u).mean(axis=-1, keepdims=True) + 1e-6)
        return h + self.scale * self.out(u / n)


# --------------------------------------------------------------------------- sparse coupling edges
def _scores(Mf: np.ndarray, i: np.ndarray, j: np.ndarray) -> np.ndarray:
    return (Mf[:, i] * Mf[:, j]).sum(0)


def topk_exact(M: np.ndarray, k: int, window: int = 4, block: int = 512):
    """Top-k partners j of every vertex i by C_ij, |i - j| > window. Returns (N, k) indices, (N, k) scores."""
    S, N, c = M.shape
    Mf = (M.transpose(0, 2, 1).reshape(S * c, N) / np.sqrt(S)).astype(np.float32)
    idx = np.empty((N, k), np.int64)
    val = np.empty((N, k), np.float32)
    jj = np.arange(N)
    for i0 in range(0, N, block):
        i1 = min(N, i0 + block)
        C = Mf[:, i0:i1].T @ Mf                                  # (b, N)
        ii = np.arange(i0, i1)[:, None]
        C = np.where(np.abs(ii - jj[None]) <= window, -np.inf, C)
        sel = np.argpartition(-C, k - 1, axis=1)[:, :k]
        idx[i0:i1] = sel
        val[i0:i1] = np.take_along_axis(C, sel, 1)
    return idx, val


def topk_sketch(M: np.ndarray, k: int, window: int = 4, n_proj: int = 8, w: int = 16, seed: int = 0):
    """Approximate top-k partners from sorted random projections of the normalised vertex vectors."""
    S, N, c = M.shape
    rng = np.random.default_rng(seed)
    Mf = (M.transpose(0, 2, 1).reshape(S * c, N) / np.sqrt(S)).astype(np.float32)
    Z = Mf / (np.linalg.norm(Mf, axis=0, keepdims=True) + 1e-12)
    G = rng.normal(size=(n_proj, S * c)).astype(np.float32)
    proj = G @ Z                                                  # (P, N)
    offs = np.concatenate([np.arange(-w, 0), np.arange(1, w + 1)])
    cands = []
    for p in range(n_proj):
        o = np.argsort(proj[p], kind="stable")
        pos = np.clip(np.arange(N)[:, None] + offs[None], 0, N - 1)
        cs = o[pos]
        cc = np.empty_like(cs)
        cc[o] = cs
        cands.append(cc)
    cand = np.concatenate(cands, 1)                               # (N, 2 w P)
    ii = np.arange(N)[:, None]
    sc = np.empty(cand.shape, np.float32)
    MT = np.ascontiguousarray(Mf.T)                               # (N, S c): row gathers are contiguous
    step = max(1, 2 ** 26 // (cand.shape[1] * S * c))
    for i0 in range(0, N, step):
        i1 = min(N, i0 + step)
        sc[i0:i1] = np.matmul(MT[cand[i0:i1]], MT[i0:i1, :, None])[..., 0]
    sc = np.where(np.abs(cand - ii) <= window, -np.inf, sc)
    # drop duplicate candidates
    srt = np.argsort(cand, axis=1, kind="stable")
    cs = np.take_along_axis(cand, srt, 1)
    dup = np.zeros_like(cs, bool)
    dup[:, 1:] = cs[:, 1:] == cs[:, :-1]
    sc_s = np.where(dup, -np.inf, np.take_along_axis(sc, srt, 1))
    sel = np.argpartition(-sc_s, k - 1, axis=1)[:, :k]
    return np.take_along_axis(cs, sel, 1), np.take_along_axis(sc_s, sel, 1)


def topk_recall(exact_idx: np.ndarray, approx_idx: np.ndarray) -> float:
    hit = [len(set(a) & set(b)) for a, b in zip(exact_idx.tolist(), approx_idx.tolist())]
    return float(np.sum(hit) / exact_idx.size)
