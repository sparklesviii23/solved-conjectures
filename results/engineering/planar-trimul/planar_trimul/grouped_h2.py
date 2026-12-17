"""Bridge 3A: channel-grouped persistent H^2 state and the grouped basis maps.

G channel groups of C_g = C / G channels share one basis per cluster, Q [G, M, b, r]. The far cores
stay [M*M, C, r, r] (channel c belongs to group c // C_g). Every basis map is written so that the
C_g channels of a group form the wide dimension of a single GEMM (p x r times r x (C_g r), then
(p C_g) x r times r x q), instead of C separate p x r x r products.

Lifetime rules used by the v3 engine: at most z, a, b live during stage A; a and b are freed right
after the contraction; the contraction runs one channel group at a time; an mx.eval boundary closes
every chunk; the allocator cache can be capped with ``set_cache_limit``.
"""
from __future__ import annotations

import numpy as np

try:
    import mlx.core as mx
except ImportError:  # pragma: no cover
    mx = None


def expand_groups(Qg, C: int):
    """[G, M, b, r] -> per-channel [C, M, b, r] (channel c uses group c // (C / G))."""
    G = Qg.shape[0]
    return mx.repeat(Qg, C // G, axis=0)


def restrict(core, Lu, Lv):
    """Evaluate compressed blocks at selected rows / columns.

    core [F, C, r, r]; Lu [G, F, p, r], Lv [G, F, q, r] (restricted bases of the row / column cluster).
    Returns channel-last X [F, p, q, C] with X[f, :, :, c] = Lu[g(c), f] core[f, c] Lv[g(c), f]^T."""
    F, C, r, _ = core.shape
    G, _, p, _ = Lu.shape
    q = Lv.shape[2]
    Cg = C // G
    S = core.reshape(F, G, Cg, r, r).transpose(0, 1, 3, 2, 4).reshape(F, G, r, Cg * r)  # rows r, cols (c, r)
    T = Lu.transpose(1, 0, 2, 3) @ S  # [F, G, p, Cg r]
    T = T.reshape(F, G, p * Cg, r) @ Lv.transpose(1, 0, 3, 2)  # [F, G, p Cg, q]
    return T.reshape(F, G, p, Cg, q).transpose(0, 2, 4, 1, 3).reshape(F, p, q, C)


def lift(X, Pu, Pv):
    """Inverse direction: channel-last X [F, p, q, C], Pu [G, F, r, p], Pv [G, F, r, q] ->
    core [F, C, r, r] with core[f, c] = Pu[g(c), f] X[f, :, :, c] Pv[g(c), f]^T."""
    F, p, q, C = X.shape
    G, _, r, _ = Pu.shape
    Cg = C // G
    X5 = X.reshape(F, p, q, G, Cg).transpose(0, 3, 1, 4, 2).reshape(F, G, p, Cg * q)
    T = Pu.transpose(1, 0, 2, 3) @ X5  # [F, G, r, Cg q]
    T = T.reshape(F, G, r * Cg, q) @ Pv.transpose(1, 0, 3, 2)  # [F, G, r Cg, r]
    return T.reshape(F, G, r, Cg, r).transpose(0, 1, 3, 2, 4).reshape(F, C, r, r)


def fiber_gram(Y, G: int, transpose: bool = False):
    """Row-space Gram matrices of channel-last fibers, per group.

    Y [F, b, p, C] (or [F, p, b, C] with transpose=True, i.e. transposed fibers whose b axis is the
    column cluster). Returns [F, G, b, b] = sum over (p, channels of the group) of y y^T."""
    if transpose:
        Y = Y.transpose(0, 2, 1, 3)
    F, b, p, C = Y.shape
    Cg = C // G
    Xg = Y.reshape(F, b, p, G, Cg).transpose(0, 3, 1, 2, 4).reshape(F, G, b, p * Cg).astype(mx.float32)
    return Xg @ Xg.swapaxes(-1, -2)


def core_energy(core, M: int) -> np.ndarray:
    """Frobenius energy of every pair's core summed over channels -> numpy [M, M]."""
    e = mx.sum(core.astype(mx.float32) ** 2, axis=(1, 2, 3))
    return np.array(e).reshape(M, M)


def set_cache_limit(gb: float | None):
    """Cap the MLX allocator cache (None leaves the default)."""
    if gb is not None:
        mx.set_cache_limit(int(gb * 2 ** 30))
