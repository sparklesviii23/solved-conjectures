# (c) 2026 Vlad-Andrei Pomirleanu
"""A single masked dense quotient and a pair of regularized anchored crosses."""

from math import sqrt
from omega import pairs
from omega.dyadic import gather


def support(o, b):
    from .multigrid import plan

    return plan(o, b)


def sample_product(o, modes, s):
    """J[i,j] is a matrix of sixteen sample products before any projection."""
    n, p = s.layout.n, s.layout.p
    m = modes.swapaxes(1, 2).reshape(n * 4, 64)
    if s.layout.dense:
        return (m @ m.T).reshape(n, 4, n, 4).swapaxes(1, 2).reshape(n, n, 16)
    cross = (
        (m @ modes[s.piv].swapaxes(1, 2).reshape(p * 4, 64).T).reshape(n, 4, p, 4).swapaxes(1, 2)
    )
    if s.layout.local:
        idx = s.lp[o.ids(n) // 64]
        local = modes.swapaxes(1, 2)[:, None] @ modes[idx]
        cross = o.cat((cross, local), 1)
        p = s.layout.a
    if o.device == "metal":
        from .metal_v2 import sample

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
    if s.layout.local:
        idx = s.lp.reshape(-1)
        # A leaf broadcasts one gather. The transpose is a fixed reduction over 64 rows.
        local = gather(o,x,idx).reshape(-1,s.layout.local,size)
        local = o.xp.broadcast_to(local[:,None],(len(local),64,s.layout.local,size))
        local = local.reshape(-1,s.layout.local,size)[:n]
        anchor = o.cat((anchor, local), 1)
        p = s.layout.a
        point = o.xp.broadcast_to(x[:, None], (n, p + k, size))
    return o.cat((point[:, :p], anchor, point[:, p:]), 1), o.cat(
        (anchor, point[:, :p], pairs.neighbors(o, x, s)), 1
    )


def contractions(o, s, cfg):
    if o.device == "metal":
        from .metal_v2 import products

        return products(s)
    return (
        lambda a, b: pairs.edge_dot(o, a, b, s, cfg),
        lambda a, b: pairs.sparse_times(o, a, b, s, cfg),
        lambda a, b: pairs.sparse_product(o, a, b, s, cfg.chunk),
    )


def triangle(o, a, b, s, cfg):
    from .multigrid import restricted

    return restricted(o, a, b, s, cfg)


def attention(o, h, valid, cfg):
    """Mask self-pairs and padding before the row normalization."""
    if o.device == "metal":
        from .metal_v2 import attention as resident

        return resident(h, valid)
    return attention_reference(o, h, valid, cfg)


def attention_reference(o, h, valid, cfg):
    n, m = h.shape[:2]
    d = cfg.head_dim
    z = h.reshape(n, m, 3, cfg.heads, d)
    q, k, v = [z[:, :, t].swapaxes(1, 2) for t in range(3)]
    mask = o.xp.where(valid[:, None, None, :], 0.0, -1.0e6)
    weights = o.softmax((q @ k.swapaxes(2, 3)) * (1 / sqrt(d)) + mask, -1)
    out = weights @ v
    return out.swapaxes(1, 2).reshape(n, m, d * cfg.heads) * o.float(valid)[..., None]
