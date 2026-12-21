# (c) 2026 Vlad-Andrei Pomirleanu
"""Ising patch recruitment and a constrained extension on four sheets."""


def smooth(o, h, mask, parallel, square):
    n = len(h)
    z = o.clip(h, 0.0, 1.0e5) * o.float(mask)
    edge = o.zeros((1, n))
    pad = o.cat((edge, z, edge), 0)
    side = o.zeros((n + 2, 1))
    pad = o.cat((side, pad, side), 1)
    diagonal = pad[:-2, :-2] + pad[2:, 2:] + pad[:-2, 2:] + pad[2:, :-2]
    lateral = pad[:-2, 1:-1] + pad[2:, 1:-1] + pad[1:-1, :-2] + pad[1:-1, 2:]
    return h + parallel * diagonal + square * lateral


def extract(o,h,b):
    from .recruit import select
    return select(o,h,b)[:2]


def inverse(o, h, iterations=10):
    """Scaled Newton-Schulz inverse of a diagonally regularized Gram matrix."""
    eye = o.eye(h.shape[-1])
    row = o.xp.abs(h).sum(-1)
    scale = o.max(row, -1)[:, None, None]
    x = eye / scale
    for _ in range(iterations):
        x = x @ (2.0 * eye - h @ x)
    return 0.5 * (x + x.swapaxes(-1, -2))


def incidence(o, order, centers, short):
    n = len(order)
    idx = o.ids(n)
    offset = o.ids(9)
    i = (centers[:, 0:1] + offset[None, :] // 3 - 1).reshape(-1)
    j = (centers[:, 1:2] + offset[None, :] % 3 - 1).reshape(-1)
    stage = o.ids(27) // 9 + 1
    safe = (i >= 0) & (j < n) & (i < j)
    i = o.clip(i, 0, n - 1)
    j = o.clip(j, 0, n - 1)
    valid = safe & (order[i, j] == stage)
    v = (o.float(idx[:, None] == i[None, :]) - o.float(idx[:, None] == j[None, :])) * o.float(
        valid
    )[None, :]
    enabled = o.float(o.ids(4)[:, None] >= stage[None, :])
    return v, enabled, short[i, j] * o.float(valid)


def extension(o, b, order, centers, short):
    """Four Schur complements of the same positive band and chord stiffness."""
    from .origami import woodbury

    v, enabled, length = incidence(o, order, centers, short)
    a = v[None] * enabled[:, None, :]
    z = woodbury(o, b["wood"], a)
    gram = a.swapaxes(-1, -2) @ z
    h = gram + o.eye(27) * b["compliance"]
    return a, z @ inverse(o, h), length
