# (c) 2026 Vlad-Andrei Pomirleanu
"""Law 4: indefinite squared-distance operator, spectral start and stress majorisation (all O(N)).

Operator.  D2 = S_D + C W C^T with C = squared pivot distances (N x p) and W = the ridge pseudoinverse of the
pivot block (symmetric, indefinite). With W = W_+ - W_- this is S_D + U_+ U_+^T - U_- U_-^T. A Euclidean point
set in R^3 has rank(D2) = 5 with one positive direction, so five pivots in general position already make the
completion exact.
Spectral start.  B v = -1/2 J D2 (J v), J = I - 1 1^T / N. Block subspace iteration on q = 12 vectors, a 12 x 12
Rayleigh-Ritz step, and X = (B E) chol(E^T B E)^{-T} for the top three Ritz vectors E. With E fixed this has the
exact first derivative of X X^T inside the span of E; the iteration itself carries no derivative.
Majorisation.  x_i <- sum_j w_ij (x_j + d_ij (x_i - x_j) / |x_i - x_j|) / sum_j w_ij over active edges, pivot pairs
and near pairs (hard sphere). The pivot pairs act on both end points, so the weights are symmetric and the
update is the minimiser of a separable majoriser step: x - diag(L)^{-1} grad/2 with lambda_max(diag(L)^{-1} L) < 2
for a connected non-bipartite graph, which makes the stress decrease strictly until a stationary point.

(c) 2026 Vlad-Andrei Pomirleanu.
"""
from __future__ import annotations

import torch as mx

from .lsh import knn
from .kernels import orthonormal, spd_inverse, sym_eig

Q_SUB = 12
IT_SUB = 6
MIX = 0.1                       # fixed random part of the start block: exact distances give a rank-5 start
SHIFT = 0.05                    # spectral shift: keeps the block at full column rank when B has rank 3


def krein_lift(X):
    """(U_+, U_-) with |x_i - x_j|^2 = (U_+ U_+^T - U_- U_-^T)_ij: one positive direction, D + 1 negative."""
    s = (X * X).sum(-1, keepdim=True)
    h = 0.5 ** 0.5
    return h * (s + 1.0), mx.concatenate([h * (s - 1.0), 2.0 ** 0.5 * X], dim=-1)


def symmetric_pinv(M, eps_rel: float, refine: int = 0):
    """(M^2 + eps^2 I)^{-1} M for symmetric indefinite M (p, p), eps = eps_rel |M|_F; exact first derivative.
    `refine` adds steps W <- W (2 I - M W) of iterated regularisation."""
    A = M @ M
    A = A + (eps_rel ** 2 * mx.diagonal(A).sum() + 1e-12) * mx.eye(M.shape[0])
    X0 = spd_inverse(mx.detach(A)[None])[0]
    W = (2.0 * X0 - X0 @ (A @ X0)) @ M
    for _ in range(refine):
        W = 2.0 * W - W @ (M @ W)
    return 0.5 * (W + W.T)


def distance_operator(C, W, Sd, sup):
    """v -> D2 v for v (N, k)."""
    def op(v):
        y = C @ (W @ (C.T @ v))
        if Sd is not None:
            y = y + (Sd[:, None, :] @ v[sup.nbr])[:, 0]
        return y
    return op


def _centre(v):
    return v - v.mean(0, keepdim=True)


def schoenberg(op, start, iters: int = IT_SUB, floor_rel: float = 1e-4):
    """Coordinates (N, 3) from the matvec of D2. `start` (N, q) holds the probe vectors."""
    gram = lambda v: -0.5 * _centre(op(_centre(v)))                                  # noqa: E731
    S = _centre(mx.detach(start))
    S = S * mx.rsqrt((S * S).mean(0, keepdim=True) + 1e-12)
    Q = orthonormal(S + MIX * noise(S))
    for _ in range(iters):
        Y = mx.detach(gram(Q))
        Q = orthonormal(Y + SHIFT * mx.sqrt((Y * Y).sum(0).max()) * Q)
    T = mx.detach(Q.T @ gram(Q))
    w, V = sym_eig(0.5 * (T + T.T))
    E = mx.detach(Q @ V[:, :3])
    Y = gram(E)
    T = E.T @ Y
    return Y @ _inv_chol3(0.5 * (T + T.T), floor_rel).T, w


def _inv_chol3(T, floor_rel):
    """L^{-1} of a 3 x 3 matrix T = L L^T with pivots clamped from below (closed form, differentiable)."""
    lo = floor_rel * mx.detach(mx.abs(mx.diagonal(T)).max()) + 1e-6
    a = mx.sqrt(mx.maximum(T[0, 0], lo))
    b, c = T[1, 0] / a, T[2, 0] / a
    d = mx.sqrt(mx.maximum(T[1, 1] - b * b, lo))
    e = (T[2, 1] - c * b) / d
    f = mx.sqrt(mx.maximum(T[2, 2] - c * c - e * e, lo))
    z = mx.zeros_like(a)
    return mx.stack([mx.stack([1 / a, z, z]), mx.stack([-b / (a * d), 1 / d, z]),
                     mx.stack([(b * e - c * d) / (a * d * f), -e / (d * f), 1 / f])])


def _len(v):
    return mx.sqrt((v * v).sum(-1) + 1e-8)


def stress(X, sup, dE, wE, dP, wP):
    """sum over undirected edges and pivot pairs of w (d - |x_i - x_j|)^2."""
    rE = _len(X[:, None] - X[sup.nbr])
    rP = _len(X[:, None] - X[sup.piv][None])
    return 0.5 * (wE * (dE - rE) ** 2).sum() + (wP * (dP - rP) ** 2).sum()


def optimal_scale(X, sup, dE, wE, dP, wP):
    """Stress-optimal uniform scale (closed form): never increases the stress."""
    rE = _len(X[:, None] - X[sup.nbr])
    rP = _len(X[:, None] - X[sup.piv][None])
    num = 0.5 * (wE * dE * rE).sum() + (wP * dP * rP).sum()
    den = 0.5 * (wE * rE * rE).sum() + (wP * rP * rP).sum()
    return X * (num / (den + 1e-8))


def guttman_step(X, sup, dE, wE, dP, wP, near=None):
    """One simultaneous majorisation update. wE is symmetric and zero on inactive slots."""
    XJ, XP = X[sup.nbr], X[sup.piv]
    e = X[:, None] - XJ
    tE = (dE / _len(e))[..., None] * e
    g = X[:, None] - XP[None]
    tP = (dP / _len(g))[..., None] * g
    num = (wE[..., None] * (XJ + tE)).sum(1) + (wP[..., None] * (XP[None] + tP)).sum(1)
    den = wE.sum(1) + wP.sum(1)
    num = num.index_add(0,sup.piv,(wP[..., None] * (X[:, None] - tP)).sum(0))            # reaction on the pivots
    den = den.index_add(0,sup.piv,wP.sum(0))
    if near is not None:
        nb, ok, r_rep, w_rep = near
        XN = X[nb]
        h = X[:, None] - XN
        r = _len(h)
        w = w_rep * mx.detach((ok & (r < r_rep)).to(mx.float32))
        num = num + (w[..., None] * (XN + (r_rep / r)[..., None] * h)).sum(1)
        den = den + w.sum(1)
    return num / (den[:, None] + 1e-8)


def near_pairs(X, r_rep: float, w_rep: float, k: int = 8):
    """Close pairs |i - j| >= 2 from the multi-probe Z-order hash, for the hard-sphere term."""
    nb, ok = knn(mx.detach(X)[None], k=k, window=1)
    return nb[0], ok[0], r_rep, w_rep


def separate(X, r_rep: float, rounds: int = 3):
    """Hard-sphere projection: each vertex of a close pair moves half of the missing distance."""
    for _ in range(rounds):
        nb, ok, _, _ = near_pairs(X, r_rep, 1.0)
        h = X[:, None] - X[nb]
        r = _len(h)
        miss = mx.clamp_min(r_rep - r, 0.0) * ok
        X = X + (0.5 * (miss / r)[..., None] * h).sum(1)
    return X


def repulsion(X, r_min: float):
    nb, ok, _, _ = near_pairs(X, r_min, 1.0)
    r = _len(X[:, None] - X[nb])
    return 0.5 * (mx.clamp_min(r_min - r, 0.0) ** 2 * ok).sum()

_NOISE = {}
def noise(x):
    if tuple(x.shape) in _NOISE:
        return _NOISE[tuple(x.shape)].to(x)
    return mx.randn(x.shape,device=x.device,generator=mx.Generator(device=x.device).manual_seed(11))
