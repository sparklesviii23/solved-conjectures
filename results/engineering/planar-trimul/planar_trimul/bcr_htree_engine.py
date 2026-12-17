"""Bridge 4 (v4): far-field contraction structure and adaptive per-block rank.

1. Far x far term. With orthonormal leaf bases Q_k, A[u, k] = Q_u S^a_uk Q_k^T and B[v, k] = Q_v S^b_vk Q_k^T
   give Q_u (sum_k S^a_uk S^b_vk^T) Q_v^T: the far x far part of Y = A B^T is the block product
   Yc = Sa Sb^T of the [M r, M r] core matrices (zero blocks where (u, k) is near). ``far_far_flat`` is that
   GEMM; ``far_far_levels`` evaluates the same sum split by dual-tree level of the summation cluster k
   (BCR non-standard form: contributions of one level are a block product of that level's rows). Both are
   exact and agree to rounding; the split exposes per-level work but does not reduce the M^3 r^3 count
   for strongly admissible far sets, because every leaf k still meets every far pair (u, v).

2. Adaptive rank. ``adaptive_ranks`` chooses for each far block and channel the smallest rank whose
   discarded singular energy is <= tol^2 of the block energy, and returns the storage that per-block
   ranks would need (factor form U_k S_k V_k^T, 2 r r_k + r_k entries) relative to the full r x r cores.

The v4 profile (RESULTS_V4.md) puts the far x far GEMM at about 6 % of one block at N = 4096, so a
reduction of this term bounds the attainable block speed-up at about 1.07x; this is why the v4 engine
keeps the flat GEMM.
"""
from __future__ import annotations

import numpy as np


def far_far_flat(Sa: np.ndarray, Sb: np.ndarray) -> np.ndarray:
    """Sa, Sb: [M, M, r, r] cores (zero on near pairs). Returns Yc [M, M, r, r] = sum_k Sa[u,k] Sb[v,k]^T."""
    M, _, r, _ = Sa.shape
    A = Sa.transpose(0, 2, 1, 3).reshape(M * r, M * r)
    B = Sb.transpose(0, 2, 1, 3).reshape(M * r, M * r)
    return (A @ B.T).reshape(M, r, M, r).transpose(0, 2, 1, 3)


def far_far_levels(Sa: np.ndarray, Sb: np.ndarray, level_of_k: np.ndarray) -> tuple[np.ndarray, dict]:
    """Same sum, grouped by the tree level ``level_of_k[k]`` assigned to each summation leaf.
    Returns (Yc, flops per level)."""
    M, _, r, _ = Sa.shape
    Y = np.zeros((M, M, r, r), dtype=np.result_type(Sa, Sb))
    flops = {}
    for lev in np.unique(level_of_k):
        ks = np.flatnonzero(level_of_k == lev)
        rows_u = np.flatnonzero(np.abs(Sa[:, ks]).reshape(M, -1).max(1) > 0)
        rows_v = np.flatnonzero(np.abs(Sb[:, ks]).reshape(M, -1).max(1) > 0)
        if len(rows_u) == 0 or len(rows_v) == 0:
            continue
        A = Sa[np.ix_(rows_u, ks)].transpose(0, 2, 1, 3).reshape(len(rows_u) * r, len(ks) * r)
        B = Sb[np.ix_(rows_v, ks)].transpose(0, 2, 1, 3).reshape(len(rows_v) * r, len(ks) * r)
        Y[np.ix_(rows_u, rows_v)] += (A @ B.T).reshape(len(rows_u), r, len(rows_v), r).transpose(0, 2, 1, 3)
        flops[int(lev)] = 2 * A.shape[0] * A.shape[1] * B.shape[0]
    return Y, flops


def adaptive_ranks(core: np.ndarray, tol: float) -> dict:
    """core: [F, C, r, r]. Per block and channel, smallest rank with tail energy <= tol^2 * energy."""
    F, C, r, _ = core.shape
    s = np.linalg.svd(core.astype(np.float64), compute_uv=False)  # [F, C, r]
    e = s ** 2
    tail = np.cumsum(e[..., ::-1], -1)[..., ::-1]  # tail[..., k] = sum_{i >= k}
    tot = tail[..., :1]
    ok = np.concatenate([tail[..., 1:], np.zeros_like(tot)], -1) <= (tol ** 2) * tot
    rk = ok.argmax(-1) + 1  # first k with sum_{i >= k} <= tol^2 E
    err = np.sqrt(np.take_along_axis(np.concatenate([tail, np.zeros_like(tot)], -1), rk[..., None], -1)[..., 0].sum()
                  / max(tot.sum(), 1e-300))
    stored = (2 * r * rk + rk).sum()
    return dict(tol=tol, mean_rank=float(rk.mean()), max_rank=int(rk.max()), rel_err=float(err),
                storage_ratio=float(stored / (F * C * r * r)), rank_hist=np.bincount(rk.ravel(), minlength=r + 1).tolist())
