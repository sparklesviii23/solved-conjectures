"""Pillar 3: GPU multi-probe spatial hashing for dynamic proximity edges (no CPU work).

For each probe p = 1..P (P = 4): a fixed random orthonormal map A_p (D -> 3) and a fixed random shift s_p;
the projected points are quantised to 10 bits per axis and ordered by their 30-bit Morton (Z-order) key
(`mx.argsort`, O(N log N)). Every vertex takes the w = 16 vertices nearest to it in each of the P orders
as candidates; exact distances in R^D select the k = 8 nearest candidates with |i - j| > window. One round
of neighbour-of-neighbour descent then adds the k^2 neighbours of the current neighbours as candidates
and selects again (O(N k^2), GPU).
Shifted and rotated Z-orders cut space at different places, so a neighbour split by one curve is usually
adjacent on another.

(c) 2026 Vlad-Andrei Pomirleanu.
"""
from __future__ import annotations

import mlx.core as mx
import numpy as np

N_PROBES = 4
W_SCAN = 16
K_NN = 8
BITS = 10

_PROBES = {}


def probes(D: int, P: int = N_PROBES):
    """(P, D, 3) orthonormal maps and (P, 3) shifts in [0, 1/2)."""
    if (D, P) not in _PROBES:
        rng = np.random.default_rng([53, D])
        A = []
        for _ in range(P):
            Q, _ = np.linalg.qr(rng.normal(size=(D, D)))
            A.append(Q[:, :3])
        S = rng.uniform(0.0, 0.5, size=(P, 3))
        _PROBES[(D, P)] = (mx.array(np.stack(A).astype(np.float32)), mx.array(S.astype(np.float32)))
    return _PROBES[(D, P)]


def _spread(x: mx.array) -> mx.array:
    """Insert two zero bits between the 10 low bits of x (uint32)."""
    u = lambda v: mx.array(v, dtype=mx.uint32)
    x = mx.bitwise_and(x, u(0x3FF))
    x = mx.bitwise_and(mx.bitwise_or(x, mx.left_shift(x, u(16))), u(0x030000FF))
    x = mx.bitwise_and(mx.bitwise_or(x, mx.left_shift(x, u(8))), u(0x0300F00F))
    x = mx.bitwise_and(mx.bitwise_or(x, mx.left_shift(x, u(4))), u(0x030C30C3))
    x = mx.bitwise_and(mx.bitwise_or(x, mx.left_shift(x, u(2))), u(0x09249249))
    return x


def morton_keys(X: mx.array, P: int = N_PROBES):
    """X (B, N, D) -> int32 keys (B, P, N)."""
    B, N, D = X.shape
    A, S = probes(D, P)
    Y = mx.einsum("bnd,pde->bpne", X, A)                     # (B, P, N, 3)
    lo = Y.min(axis=2, keepdims=True)
    ext = (Y.max(axis=2, keepdims=True) - lo).max(axis=-1, keepdims=True) + 1e-6
    U = (Y - lo) / ext * (2.0 / 3.0) + S[None, :, None, :] * (2.0 / 3.0)   # in [0, 1)
    I = mx.clip(mx.floor(U * (2 ** BITS)), 0, 2 ** BITS - 1).astype(mx.uint32)
    code = mx.bitwise_or(mx.bitwise_or(_spread(I[..., 0]), mx.left_shift(_spread(I[..., 1]), mx.array(1, dtype=mx.uint32))),
                         mx.left_shift(_spread(I[..., 2]), mx.array(2, dtype=mx.uint32)))
    return code.astype(mx.int32)


def _select(X, cand, k, window):
    """Exact top-k (smallest distance) among candidate ids (B, N, C), excluding |i - j| <= window and repeats."""
    B, N, D = X.shape
    C = cand.shape[-1]
    cand = mx.sort(cand, axis=-1)
    dup = mx.concatenate([mx.zeros((B, N, 1), dtype=mx.bool_), cand[..., 1:] == cand[..., :-1]], axis=-1)
    i = mx.arange(N, dtype=mx.int32)[None, :, None]
    bad = dup | (mx.abs(cand - i) <= window)
    gid = (cand + (mx.arange(B, dtype=mx.int32) * N)[:, None, None]).reshape(-1)
    Xc = mx.take(X.reshape(B * N, D), gid, axis=0).reshape(B, N, C, D)
    d2 = ((Xc - X[:, :, None, :]) ** 2).sum(-1)
    d2 = mx.where(bad, mx.inf, d2)
    top = mx.argpartition(d2, k - 1, axis=-1)[..., :k]
    return mx.take_along_axis(cand, top, axis=-1), mx.isfinite(mx.take_along_axis(d2, top, axis=-1))


def knn(X: mx.array, k: int = K_NN, w: int = W_SCAN, window: int = 4, P: int = N_PROBES, refine: int = 1):
    """Approximate k nearest neighbours (B, N, k) int32 with |i - j| > window, and a validity mask.

    Stage 1: P shifted, rotated Z-orders, w candidates each. Stage 2 (`refine` rounds): the neighbours of
    the current neighbours join the candidates (one round of neighbour-of-neighbour descent, O(N k^2))."""
    X = mx.stop_gradient(X)
    B, N, D = X.shape
    order = mx.argsort(morton_keys(X, P), axis=-1).astype(mx.int32)          # (B, P, N)
    ar = mx.broadcast_to(mx.arange(N, dtype=mx.int32), order.shape)
    rank = mx.put_along_axis(mx.zeros(order.shape, dtype=mx.int32), order, ar, axis=-1)
    half = w // 2
    offs = mx.concatenate([mx.arange(-half, 0), mx.arange(1, w - half + 1)]).astype(mx.int32)
    pos = mx.clip(rank[..., None] + offs, 0, N - 1)                            # (B, P, N, w)
    cand = mx.take_along_axis(order[:, :, None, :], pos.reshape(B, P, 1, N * w), axis=-1).reshape(B, P, N, w)
    cand = cand.transpose(0, 2, 1, 3).reshape(B, N, P * w)
    nb, valid = _select(X, cand, k, window)
    for _ in range(refine):
        gid = (nb + (mx.arange(B, dtype=mx.int32) * N)[:, None, None]).reshape(-1)
        nn2 = mx.take(nb.reshape(B * N, k), gid, axis=0).reshape(B, N, k * k)
        nb, valid = _select(X, mx.concatenate([nb, nn2], axis=-1), k, window)
    return nb, valid


def exact_knn_np(X: np.ndarray, k: int = K_NN, window: int = 4):
    """Reference: exact k nearest neighbours with |i - j| > window (O(N^2), tests only)."""
    N = len(X)
    out = np.empty((N, k), np.int64)
    idx = np.arange(N)
    for a in range(0, N, 1024):
        d = ((X[a:a + 1024, None] - X[None]) ** 2).sum(-1)
        d[np.abs(idx[a:a + 1024, None] - idx[None]) <= window] = np.inf
        out[a:a + 1024] = np.argsort(d, axis=1)[:, :k]
    return out


def recall(exact: np.ndarray, approx: np.ndarray) -> float:
    hits = sum(len(set(e) & set(a)) for e, a in zip(exact, approx))
    return hits / exact.size
