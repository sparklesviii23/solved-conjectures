"""Component 1: multi-fiber dimensional annealing R^16 -> R^8 -> R^4 -> R^3 and SE(3) frames.

Schedule over the L = 8 blocks: D_l = 16, 16, 8, 8, 4, 4, 3, 3.

Projection at a dimension drop. With the centroid mu and the principal axes V (columns, decreasing
variance, sign fixed by the third moment; V is held constant for differentiation):

    X <- (X - mu) V[:, :D_new].

The discarded coordinates carry the smallest variances. The cooling regulariser of blocks 2..5 is
the variance fraction outside the leading 3 principal axes:

    R_cool(X) = sum_{a > 3} ||(X - mu) v_a||^2 / ||X - mu||^2.

Why D > 3 first. A closed polygonal curve can be knotted in R^3 but not in R^D for D >= 4
(every knot in R^4 is isotopic to the unknot); in R^D, D >= 4, strands can pass each other without
crossing. The schedule starts the coordinates in R^16 and drives their extra variance to zero with
R_cool before the last two blocks fix the curve in R^3.

Frames (blocks 6-7). g_i = (R_i, t_i) in SE(3), t_i = x_i. R_i is built from the chain by
Gram-Schmidt on (x_{i+1} - x_i, x_{i-1} - x_i) and a cross product, so R_i transforms as R R_i
under a proper rotation R. Updates use the SE(3) exponential:

    R_i <- R_i exp([w]_x),   t_i <- t_i + R_i V(w) u,
    V(w) = I + (1 - cos a)/a^2 [w]_x + (a - sin a)/a^3 [w]_x^2,   a = |w|,

with (w, u) predicted from invariant features, so the update is SE(3)-equivariant.

(c) 2026 Vlad-Andrei Pomirleanu.
"""
from __future__ import annotations

import mlx.core as mx
import numpy as np

from .octree_fmm import principal_frame

SCHEDULE = (16, 16, 8, 8, 4, 4, 3, 3)
SCHEDULE_3D = (3, 3, 3, 3, 3, 3, 3, 3)


def pca_basis(X: mx.array):
    """Per batch element: principal axes (B, D, D) as a constant array, and variances (B, D)."""
    Xn = np.array(mx.stop_gradient(X), dtype=np.float64)
    A, W = [], []
    for b in range(Xn.shape[0]):
        _, V, w = principal_frame(Xn[b])
        A.append(V)
        W.append(w)
    return mx.array(np.stack(A).astype(np.float32)), np.stack(W)


def to_principal(X: mx.array, A: mx.array, D_new: int | None = None) -> mx.array:
    mu = X.mean(axis=1, keepdims=True)
    A = A if D_new is None else A[:, :, :D_new]
    return (X - mu) @ A


def project(X: mx.array, D_new: int) -> mx.array:
    A, _ = pca_basis(X)
    return to_principal(X, A, D_new)


def cooling_penalty(X: mx.array, A: mx.array | None = None) -> mx.array:
    """Variance fraction outside the leading 3 principal axes, mean over the batch (differentiable)."""
    if X.shape[-1] <= 3:
        return mx.array(0.0)
    if A is None:
        A, _ = pca_basis(X)
    Y = to_principal(X, A)
    tot = (Y * Y).sum(axis=(1, 2))
    ext = (Y[..., 3:] ** 2).sum(axis=(1, 2))
    return (ext / (tot + 1e-9)).mean()


def extra_dim_ratio(X: mx.array) -> np.ndarray:
    """sqrt of the variance fraction outside the leading 3 principal axes, per batch element."""
    if X.shape[-1] <= 3:
        return np.zeros(X.shape[0])
    _, W = pca_basis(X)
    W = np.maximum(W, 0)
    return np.sqrt(W[:, 3:].sum(1) / W.sum(1))


# --------------------------------------------------------------------------- SE(3)
def _normalize(v, eps=1e-8):
    return v / mx.sqrt((v * v).sum(-1, keepdims=True) + eps)


def frames_from_chain(X: mx.array) -> mx.array:
    """Rotation R_i (B, N, 3, 3) with columns e1, e2, e3 from the chain neighbours of x_i."""
    N = X.shape[1]
    nxt = np.minimum(np.arange(N) + 1, N - 1)
    prv = np.maximum(np.arange(N) - 1, 0)
    nxt[-1], prv[-1] = N - 2, N - 3
    prv[0] = 2
    a = X[:, mx.array(nxt)] - X
    b = X[:, mx.array(prv)] - X
    e1 = _normalize(a)
    u = b - (b * e1).sum(-1, keepdims=True) * e1
    e2 = _normalize(u)
    e3 = mx.stack([e1[..., 1] * e2[..., 2] - e1[..., 2] * e2[..., 1],
                   e1[..., 2] * e2[..., 0] - e1[..., 0] * e2[..., 2],
                   e1[..., 0] * e2[..., 1] - e1[..., 1] * e2[..., 0]], axis=-1)
    return mx.stack([e1, e2, e3], axis=-1)


def _hat(w):
    z = mx.zeros(w.shape[:-1])
    return mx.stack([mx.stack([z, -w[..., 2], w[..., 1]], -1),
                     mx.stack([w[..., 2], z, -w[..., 0]], -1),
                     mx.stack([-w[..., 1], w[..., 0], z], -1)], axis=-2)


def se3_exp(w: mx.array, u: mx.array):
    """exp of the twist (w, u): rotation (..., 3, 3) and translation V(w) u (..., 3)."""
    a2 = (w * w).sum(-1)[..., None, None]
    a = mx.sqrt(a2 + 1e-12)
    small = a2 < 1e-8
    A = mx.where(small, 1.0 - a2 / 6.0, mx.sin(a) / a)
    Bc = mx.where(small, 0.5 - a2 / 24.0, (1.0 - mx.cos(a)) / (a2 + 1e-12))
    Cc = mx.where(small, 1.0 / 6.0 - a2 / 120.0, (a - mx.sin(a)) / (a2 * a + 1e-12))
    K = _hat(w)
    K2 = K @ K
    I = mx.eye(3)
    Rm = I + A * K + Bc * K2
    V = I + Bc * K + Cc * K2
    return Rm, (V @ u[..., None])[..., 0]


def frame_update(R: mx.array, X: mx.array, w: mx.array, u: mx.array):
    """g_i <- g_i exp(w_i, u_i): R_i <- R_i exp(w_i), x_i <- x_i + R_i V(w_i) u_i."""
    dR, dt = se3_exp(w, u)
    return R @ dR, X + (R @ dt[..., None])[..., 0]
