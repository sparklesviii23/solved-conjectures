# (c) 2026 Vlad-Andrei Pomirleanu
"""Independent Cl(4,1) algebra control for the reduced oriented-volume operator.

Blades are addressed by subsets of the ordered orthogonal frame. The first
four generators square to one. The fifth generator squares to minus one.
"""

import math
from functools import lru_cache

import numpy as np


@lru_cache(maxsize=2)
def table(exterior):
    # For output mask k, each left mask i has one right mask j = i xor k.
    left = np.arange(32, dtype=np.int32)[None, :]
    right = left ^ left.T
    sign = np.empty((32, 32), np.float32)
    for k in range(32):
        for i in range(32):
            j = i ^ k
            swaps = sum((j & ((1 << a) - 1)).bit_count() for a in range(5) if i >> a & 1)
            metric = int(bool(i & j & 16))
            sign[k, i] = 0 if exterior and i & j else (-1) ** (swaps + metric)
    return right, sign


def product(o, a, b, exterior=False):
    """Geometric product or exterior product of two multivectors."""
    if a.shape[-1] != 32 or b.shape[-1] != 32:
        raise ValueError("A multivector requires 32 coefficients")
    right, sign = table(exterior)
    return (a[..., None, :] * b[..., o.array(right, o.index)] * o.array(sign)).sum(-1)


def vector(o, v):
    if v.shape[-1] != 5:
        raise ValueError("A vector requires five coordinates")
    return v @ o.eye(32)[o.constant([1, 2, 4, 8, 16], o.index)]


def lift(o, x):
    """Return a null vector for each Euclidean point."""
    h = 0.5 * (x * x).sum(-1)
    z = o.stack(((1 - h) / math.sqrt(2), (1 + h) / math.sqrt(2)))
    return vector(o, o.cat((x, z)))


def infinity(o):
    r = 1 / math.sqrt(2)
    return vector(o, o.constant([0.0, 0.0, 0.0, -r, r], o.fp))


def simplex(o, x, stars):
    """Grade-five coefficient of four null points and the point at infinity."""
    points = lift(o, x)
    result = points
    for j in range(3):
        result = product(o, result, points[stars[:, j]], exterior=True)
    return -product(o, result, infinity(o), exterior=True)[..., 31] / 6
