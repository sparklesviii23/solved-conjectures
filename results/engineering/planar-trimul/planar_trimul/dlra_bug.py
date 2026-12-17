"""Bridge 2: basis update from cross fibers (a one-pass basis-update step in the spirit of the BUG
integrator of Ceruti, Kusch and Lubich).

For every cluster u a few far partners v are sampled (highest core energy plus one stratified random
partner). The map is evaluated exactly on the full-height fiber X[u-rows, J_v] (b x p entries per
channel) and on the transposed fiber X[J_u, v-columns]. Their row-space Gram matrices, accumulated per
channel group and cluster, give the new basis as the top-r eigenvectors (an orthonormal basis by
construction). Cost: O(M s b p C^2) map evaluations, linear in N, instead of the O(N^2 C^2) two-pass
sketch of v2.

With r >= #real rows the identity on the real rows is returned (no compression, exact).
"""
from __future__ import annotations

import numpy as np


def sample_partners(far: np.ndarray, energy: np.ndarray | None, s_blocks: int, seed: int = 0):
    """Per cluster u: up to s_blocks far partners v (top energy, one random). Returns int arrays (u, v)."""
    M = far.shape[0]
    rng = np.random.default_rng(seed)
    us, vs = [], []
    for u in range(M):  # setup-size loop
        fv = np.flatnonzero(far[u])
        if len(fv) == 0:
            continue
        if energy is not None and s_blocks > 1:
            top = fv[np.argsort(-energy[u, fv])[: s_blocks - 1]]
        else:
            top = fv[: max(0, s_blocks - 1)]
        rest = np.setdiff1d(fv, top)
        pick = list(top) + ([int(rng.choice(rest))] if len(rest) else [])
        for v in pick[:s_blocks]:
            us.append(u)
            vs.append(v)
    return np.array(us, dtype=np.int64), np.array(vs, dtype=np.int64)


def basis_from_gram(gram: np.ndarray, real: np.ndarray, r: int) -> np.ndarray:
    """gram: [G, M, b, b] accumulated fiber row-space Grams. Returns Q [G, M, b, r] (orthonormal columns
    on the real rows, zero elsewhere): top-r eigenvectors; the identity when r >= #real rows."""
    G, M, b, _ = gram.shape
    Q = np.zeros((G, M, b, r), dtype=np.float32)
    for u in range(M):  # M batched eigensolves over G groups
        ridx = np.flatnonzero(real[u] > 0)
        n = len(ridx)
        if r >= n:
            Q[:, u, ridx, np.arange(n)] = 1.0
            continue
        Gu = gram[:, u][:, ridx][:, :, ridx].astype(np.float64)
        Gu = 0.5 * (Gu + np.swapaxes(Gu, -1, -2))
        tr = np.trace(Gu, axis1=-2, axis2=-1)[:, None, None]
        _, V = np.linalg.eigh(Gu + 1e-12 * tr * np.eye(n))
        Q[:, u, ridx, :] = V[..., ::-1][..., :r]
    return Q


def orth_error(Q: np.ndarray, real: np.ndarray) -> float:
    """max |Q^T Q - I| over the clusters whose basis is full (not the identity padding case)."""
    G, M, b, r = Q.shape
    I = np.einsum("gmbi,gmbj->gmij", Q.astype(np.float64), Q.astype(np.float64))
    return float(np.abs(I - np.eye(r)).max())


def basis_from_gram_rr(gram, real: np.ndarray, r: int, oversample: int = 8, power: int = 0, seed: int = 0):
    """Randomized Rayleigh-Ritz on the GPU Gram matrices (mx [G, M, b, b]) -> numpy Q [G, M, b, r].

    Y = gram^(1+power) Omega with k = r + oversample columns on the GPU; QR of Y and the k x k
    Rayleigh quotient Q^T gram Q in float64 on the CPU (batched, small); Q = Q_k V_r. Clusters with
    r >= #real rows get the identity on their real rows (exact)."""
    import mlx.core as mx

    G, M, b, _ = gram.shape
    k = min(b, r + oversample)
    rng = np.random.default_rng(seed)
    om = mx.array(rng.standard_normal((b, k)).astype(np.float32))
    realm = mx.array(real.astype(np.float32))[None, :, :, None]
    Y = (gram @ om) * realm
    for _ in range(power):
        Y = Y / (mx.sqrt(mx.sum(Y * Y, axis=(-2, -1), keepdims=True)) + 1e-30)
        Y = (gram @ Y) * realm
    Y = Y / (mx.sqrt(mx.sum(Y * Y, axis=(-2, -1), keepdims=True)) + 1e-30)

    # orthonormalization and Rayleigh-Ritz in float64 on the CPU (small: [G M, b, k])
    Yn = np.array(Y.astype(mx.float32)).astype(np.float64)
    Gn = np.array(gram.astype(mx.float32)).astype(np.float64)
    Qk, _ = np.linalg.qr(Yn)
    B = np.swapaxes(Qk, -1, -2) @ Gn @ Qk
    _, V = np.linalg.eigh(0.5 * (B + np.swapaxes(B, -1, -2)))
    Q = (Qk @ V[..., ::-1][..., :r]).astype(np.float32)
    for u in range(M):  # identity for clusters that cannot be compressed
        ridx = np.flatnonzero(real[u] > 0)
        if r >= len(ridx):
            Q[:, u] = 0
            Q[:, u, ridx, np.arange(len(ridx))] = 1.0
    return Q
