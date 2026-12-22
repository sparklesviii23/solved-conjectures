# (c) 2026 Vlad-Andrei Pomirleanu
"""A single masked dense quotient and a pair of regularized anchored crosses."""

from math import sqrt
from omega import pairs
from omega.linalg import cross_inverse
from omega.dyadic import gather


def support(o, b):
    layout = b["layout"]
    if layout.dense:
        return pairs.Support(layout, b["piv"], None, None, None, None)
    if o.device != "metal":
        return pairs.support(o, dict(layout=layout, piv=b["piv"], static=b["nbr"]))
    from .metal import incidence

    valid = b["nbr"] >= 0
    nbr = o.xp.where(valid, b["nbr"], 0)
    reverse, tri = incidence(nbr, valid)
    return pairs.Support(layout, b["piv"], nbr, valid, reverse.reshape(-1), tri)


def sample_product(o, modes, s):
    """J[i,j] is a matrix of sixteen sample products before any projection."""
    n, p = s.layout.n, s.layout.p
    m = modes.swapaxes(1, 2).reshape(n * 4, 64)
    if s.layout.dense:
        return (m @ m.T).reshape(n, 4, n, 4).swapaxes(1, 2).reshape(n, n, 16)
    cross = (
        (m @ modes[s.piv].swapaxes(1, 2).reshape(p * 4, 64).T).reshape(n, 4, p, 4).swapaxes(1, 2)
    )
    if o.device == "metal":
        from .metal import sample

        edge = sample(modes, s.nbr)
    else:
        edge = (modes.swapaxes(1, 2)[:, None] @ modes[s.nbr]).reshape(n, s.layout.k, 16)
    return o.cat((cross.reshape(n, p, 16), cross.swapaxes(2, 3).reshape(n, p, 16), edge), 1)


def lift(o, x, s):
    """Left and right endpoint fields on all stored slots."""
    n, p = s.layout.n, s.layout.p
    k = s.layout.k
    size = x.shape[1]
    if s.layout.dense:
        return x[:, None], x[None, :]
    point = o.xp.broadcast_to(x[:, None], (n, p + k, size))
    anchor = o.xp.broadcast_to(gather(o, x, s.piv)[None], (n, p, size))
    return o.cat((point[:, :p], anchor, point[:, p:]), 1), o.cat(
        (anchor, point[:, :p], pairs.neighbors(o, x, s)), 1
    )


def contractions(o, s, cfg):
    if o.device == "metal":
        from .metal import products

        return products(s)
    return (
        lambda a, b: pairs.edge_dot(o, a, b, s, cfg),
        lambda a, b: pairs.sparse_times(o, a, b, s, cfg),
        lambda a, b: pairs.sparse_product(o, a, b, s, cfg.chunk),
    )


def triangle(o, a, b, s, cfg):
    """Evaluate the exact restricted product of the two represented matrices."""
    if s.layout.dense:
        return (a.moveaxis(-1, 0) @ b.moveaxis(-1, 0).swapaxes(1, 2)).moveaxis(0, -1)
    p = s.layout.p
    edge, times, common = contractions(o, s, cfg)
    d = a.shape[-1]
    z = o.cat((a, b))
    c = z[:, :p].swapaxes(1, 2)
    v = z[:, p : 2 * p].swapaxes(1, 2)
    pivot = gather(o, c, s.piv).swapaxes(0, 1)
    inv = cross_inverse(o, pivot, cfg)
    u = (c.swapaxes(0, 1) @ inv).swapaxes(0, 1)
    r = (z[:, 2 * p :] - edge(u, v)) * o.float(s.valid)[..., None]
    ua, ub = u[:, :d], u[:, d:]
    va, vb = v[:, :d], v[:, d:]
    sv = times(r, o.cat((vb, va), 1))
    middle = va.moveaxis(0, -1) @ vb.swapaxes(0, 1)
    left = o.cat((sv[:, :d] + (ua.swapaxes(0, 1) @ middle).swapaxes(0, 1), ua))
    right = o.cat((ub, sv[:, d:]))

    def anchors(x, y):
        yp = gather(o, y, s.piv)
        return (x.swapaxes(0, 1) @ yp.moveaxis(0, -1)).moveaxis(0, -1)

    active = edge(left, right) + common(r[..., :d], r[..., d:])
    return o.cat((anchors(left, right), anchors(right, left), active), 1)


def attention(o, h, valid, cfg):
    """Mask self-pairs and padding before the row normalization."""
    n, m = h.shape[:2]
    d = cfg.head_dim
    z = h.reshape(n, m, 3, cfg.heads, d)
    q, k, v = [z[:, :, t].swapaxes(1, 2) for t in range(3)]
    mask = o.xp.where(valid[:, None, None, :], 0.0, -1.0e6)
    if n > 512 and o.device == "metal":
        out = o.attention(q, k, v, mask)
    else:
        weights = o.softmax((q @ k.swapaxes(2, 3)) * (1 / sqrt(d)) + mask, -1)
        out = weights @ v
    return out.swapaxes(1, 2).reshape(n, m, d * cfg.heads) * o.float(valid)[..., None]
