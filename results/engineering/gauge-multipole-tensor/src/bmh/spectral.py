"""Pillar 1, block 0: landmark geodesics, Nystrom Gram factor and the spectral warm start (GPU).

Geodesics. Hop distances d(a, i) on G = chain + chords from m = 32 anchors spaced evenly along the
chain. One round = exact chain relaxation by two cumulative minima,
    d_j <- min( j + cummin_{k<=j}(d_k - k),  -j + cummin_{k>=j}(d_k + k) ),
then chord relaxation d_i <- min(d_i, d_p(i) + 1). Rounds repeat until no distance changes (the number of
rounds is one more than the largest number of chords on a shortest path). O(m N) per round.

Nystrom Gram. Delta (N, m) squared geodesics to the landmarks, A = Delta[anchors] (m, m). Centred at the
landmark centroid:
    K_mm = -1/2 H A H,   K_nm = -1/2 (Delta - 1 a^T - b 1^T + abar),
    a = column means of A, b_i = mean_a Delta_ia, abar = mean of A,
    K+ = (K_mm + |K_mm|_eps) / 2,  |K|_eps = (K^2 + eps^2 I)^{1/2}   (positive part; hop distances are not
                                                                 Euclidean, so K_mm can be indefinite)
    G_geo = K_nm W K_nm^T,   W = (K+^2 + eps^2 I)^{-1} K+   (Newton-Schulz square root and inverse, GPU).
G_geo is positive semidefinite. For Euclidean landmark distances K+ = K_mm and W -> K_mm^+ as eps -> 0 and G_geo is the Nystrom Gram matrix (exact when
the landmarks span the affine hull). The m x m inverse is the only inversion; it never touches N.

Warm start. G_k = a_k^2 G_geo + Z diag(c_k^2) Z^T per fiber k, with Z learned projections of the filtered
ensemble and of its Woodbury precision features. Subspace iteration X <- orth(G_k X) in R^N (products with
the thin factors only, O(N (m + z) D_0)), then the Rayleigh quotient S_k = Q^T G_k Q (D_0 x D_0) and its
Cholesky factor L_k give X0_k = Q L_k with X0 X0^T = Q S Q^T: the distances of the rank-D_0 truncation of
G_k. Every step is a product, a sum or an element-wise map: GPU, differentiable.

(c) 2026 Vlad-Andrei Pomirleanu.
"""
from __future__ import annotations

import mlx.core as mx

from .linalg import gram_schmidt, ns_inverse, ns_sqrt_pair

N_LANDMARKS = 32
BIG = 1e9


def anchors(N: int, m: int = N_LANDMARKS):
    m = min(m, N)
    return mx.round(mx.linspace(0, N - 1, m)).astype(mx.int32)


def geodesics(N: int, partner: mx.array, anc: mx.array, max_rounds: int = 256):
    """Hop distances (m, N) from the anchors on chain + chords; partner (N, w) with -1 for none."""
    m = anc.shape[0]
    j = mx.arange(N).astype(mx.float32)
    d = mx.full((m, N), BIG)
    d = mx.put_along_axis(d, anc[:, None], mx.zeros((m, 1)), axis=1)
    rounds = 0
    for rounds in range(1, max_rounds + 1):
        f = j + mx.cummin(d - j, axis=1)
        b = -j + mx.cummin(d + j, axis=1, reverse=True)
        dn = mx.minimum(d, mx.minimum(f, b))
        for c in range(partner.shape[1]):
            p = partner[:, c]
            via = mx.where(p >= 0, mx.take(dn, mx.maximum(p, 0), axis=1) + 1.0, BIG)
            dn = mx.minimum(dn, via)
        same = mx.array_equal(dn, d).item()
        d = dn
        if same:
            break
    return d, rounds


def cholesky(S: mx.array, floor: mx.array):
    """Lower Cholesky factor of symmetric S (..., D, D); pivots clamped below at `floor` (stays finite)."""
    D = S.shape[-1]
    L = None
    for j in range(D):
        if L is None:
            s = S[..., j, j]
        else:
            s = S[..., j, j] - (L[..., j, :] ** 2).sum(-1)
        ljj = mx.sqrt(mx.maximum(s, floor))
        below = S[..., j + 1:, j]
        if L is not None:
            below = below - (L[..., j + 1:, :] @ L[..., j, :, None])[..., 0]
        col = mx.concatenate([mx.zeros(S.shape[:-2] + (j,)), ljj[..., None], below / ljj[..., None]], axis=-1)
        L = col[..., None] if L is None else mx.concatenate([L, col[..., None]], axis=-1)
    return L


def nystrom_parts(d: mx.array, anc: mx.array, eps_rel: float = 1e-2, normalise: bool = True):
    """K_nm (N, m) and W = (K_mm^2 + eps^2 I)^{-1} K_mm (m, m) from landmark distances d (m, N).

    G_geo = K_nm W K_nm^T is the Nystrom Gram matrix (W = K_mm^+ up to the eps regularisation). With
    normalise, K_nm is scaled so that the mean diagonal of G_geo is 1.
    """
    Delta = (d * d).T                                     # (N, m)
    A = mx.take(Delta, anc, axis=0)                       # (m, m)
    a = A.mean(axis=0)
    abar = A.mean()
    b = Delta.mean(axis=1, keepdims=True)
    Knm = -0.5 * (Delta - a[None, :] - b + abar)
    Kmm = -0.5 * (A - a[None, :] - a[:, None] + abar)
    Kmm = 0.5 * (Kmm + Kmm.T)
    m = Kmm.shape[0]
    eps = eps_rel * mx.sqrt((Kmm * Kmm).sum())
    I = mx.eye(m)
    absK, _ = ns_sqrt_pair(Kmm @ Kmm + (eps * eps) * I, 40)         # |K_mm|_eps
    Kp = 0.5 * (Kmm + absK)                                            # positive part: G_geo is PSD
    Kp = 0.5 * (Kp + Kp.T)
    W = ns_inverse(Kp @ Kp + (eps * eps) * I, 60) @ Kp
    W = 0.5 * (W + W.T)
    if normalise:
        diag = ((Knm @ W) * Knm).sum(-1).mean()
        Knm = Knm * mx.rsqrt(mx.abs(diag) + 1e-12)
    return Knm, W


def rms_rows(Z: mx.array):
    return Z * mx.rsqrt((Z * Z).sum(-1).mean() + 1e-12)


def spectral_coords(Knm: mx.array, W: mx.array, Z: mx.array, a: mx.array, c: mx.array, D0: int, iters: int = 3):
    """X0 (K, N, D0) with X0 X0^T = Q^T-restriction of G_k = a_k^2 K_nm W K_nm^T + Z diag(c_k^2) Z^T to its
    leading D0-dimensional invariant subspace (subspace iteration in R^N, Gram-Schmidt, Cholesky of the
    D0 x D0 Rayleigh quotient). Distances of X0 are those of the rank-D0 truncation of G_k."""
    K = a.shape[0]
    N, m = Knm.shape

    def G(Q):
        t = W @ (Knm.T @ Q)                                             # (K, m, D0)
        y = (a * a)[:, None, None] * (Knm @ t)
        return y + Z @ ((c * c)[:, :, None] * (Z.T @ Q))

    basis = mx.concatenate([Knm, Z], axis=-1)                           # (N, m + z)
    nb = basis.shape[-1]
    R0 = mx.cos(1.7 * mx.arange(nb * D0).reshape(nb, D0).astype(mx.float32))
    Q = mx.broadcast_to(gram_schmidt(basis @ R0)[None], (K, N, D0))
    for _ in range(iters):
        Q = gram_schmidt(G(Q))
    S = Q.swapaxes(-1, -2) @ G(Q)
    S = 0.5 * (S + S.swapaxes(-1, -2))
    tr = mx.trace(S, axis1=-2, axis2=-1)
    S = S + (1e-5 * mx.abs(tr) / D0)[:, None, None] * mx.eye(D0)
    Lc = cholesky(S, 1e-6 * mx.abs(tr) / D0 + 1e-12)
    return Q @ Lc
