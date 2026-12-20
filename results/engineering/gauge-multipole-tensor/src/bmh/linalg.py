"""Matrix functions from matrix products only (GPU, differentiable).

MLX runs its factorisations (inv, cholesky, eigh, qr) on the CPU stream. The functions below use
products, sums and element-wise operations only, so they run on the GPU and differentiate through.

  ns_sqrt_pair(A):   coupled Newton-Schulz iteration  Y <- Y T, Z <- T Z,  T = (3 I - Z Y) / 2,
                     Y_0 = A / c, Z_0 = I, c = |A|_F:  Y -> A^{1/2}, Z -> A^{-1/2}  (A symmetric positive definite)
  ns_inverse(A):     Newton-Schulz  X <- X (2 I - A X),  X_0 = I / |A|_F  (A symmetric positive definite)
  gram_schmidt(Q):   column orthonormalisation, two passes
  householder_stiefel(V, D_out):  W = H_1 ... H_k [I; 0],  H_j = I - 2 v_j v_j^T / |v_j|^2,  W^T W = I

(c) 2026 Vlad-Andrei Pomirleanu.
"""
from __future__ import annotations

import mlx.core as mx


def _eye_like(A):
    n = A.shape[-1]
    return mx.broadcast_to(mx.eye(n), A.shape)


def ns_sqrt_pair(A: mx.array, iters: int = 40):
    """(A^{1/2}, A^{-1/2}) for symmetric positive definite A (..., n, n)."""
    c = mx.sqrt((A * A).sum(axis=(-2, -1), keepdims=True))
    I = _eye_like(A)
    Y, Z = A / c, I
    for _ in range(iters):
        T = 0.5 * (3.0 * I - Z @ Y)
        Y, Z = Y @ T, T @ Z
    s = mx.sqrt(c)
    return Y * s, Z / s


def ns_inverse(A: mx.array, iters: int = 40):
    """A^{-1} for symmetric positive definite A (..., n, n)."""
    c = mx.sqrt((A * A).sum(axis=(-2, -1), keepdims=True))
    I = _eye_like(A)
    X = I / c
    for _ in range(iters):
        X = X @ (2.0 * I - A @ X)
    return X


def gram_schmidt(Q: mx.array, eps: float = 1e-12):
    """Orthonormal columns spanning the columns of Q (..., n, k): classical Gram-Schmidt with one
    re-orthogonalisation pass per column (CGS2)."""
    U = None
    for j in range(Q.shape[-1]):
        v = Q[..., j:j + 1]
        if U is not None:
            for _ in range(2):
                v = v - U @ (U.swapaxes(-1, -2) @ v)
        v = v * mx.rsqrt((v * v).sum(-2, keepdims=True) + eps)
        U = v if U is None else mx.concatenate([U, v], axis=-1)
    return U


def householder_stiefel(V: mx.array, D_out: int):
    """Point of the Stiefel manifold St(D_in, D_out) from k Householder vectors V (k, D_in)."""
    D_in = V.shape[-1]
    W = mx.eye(D_in)[:, :D_out]
    for j in range(V.shape[0] - 1, -1, -1):
        v = V[j]
        W = W - (2.0 / ((v * v).sum() + 1e-12)) * v[:, None] * (v[None, :] @ W)
    return W
