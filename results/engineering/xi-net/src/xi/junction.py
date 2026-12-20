# (c) 2026 Vlad-Andrei Pomirleanu
"""Mutual nonlocal selection and one log-semiring composition."""

from .tiles import square, tile, width, cut, scalar_rows
from .algebra import topology, transpose, common, cols, edge
from .capacity import packets, scale
from .observations import FIXED, EXTRA
from omega.dyadic import gather

BETA = 0.36


def initial(o, b, explicit=False):
    live = b["live"]
    n = len(live)
    if n <= 64:
        idx = o.xp.broadcast_to(o.ids(n)[None, :], (n, n))
        return topology(o, idx, live[:, None] & live[None, :], not explicit)
    idx = b["fixed"]
    return topology(o, o.clip(idx, 0, n - 1), idx >= 0)


def gather_pairs(o, z, slots):
    return z[o.ids(len(z))[:, None], slots]


def selected(o, values, indices, live):
    if o.device == "cuda":
        from .kernels import Selection

        return Selection.apply(values, indices, live)
    return gather_pairs(o, values, indices) * o.float(live)


def promote(o, score, candidates, valid):
    """Integer score followed by increasing global column index."""
    n = len(score)
    i = o.ids(n)[:, None]
    allowed = valid & (o.xp.abs(i - candidates) >= 12)
    quant = o.cast(o.xp.floor(o.clip(o.stop(score), -64.0, 64.0) * 64.0 + 0.5), o.index)
    code = (4096 - quant) * (n + 1) + candidates
    order = o.sortidx(o.xp.where(allowed, code, 10000 * (n + 1)))[:, :EXTRA]
    target = gather_pairs(o, candidates, order)
    active = gather_pairs(o, allowed, order)
    mutual = ((target[target] == i[:, :, None]) & active[target]).any(-1) & active
    return order, target, mutual


def tropical(o, h, local, anchor, bonus, beta=BETA):
    # h = exp(-beta*d). A Boolean union counts a local landmark only once.
    via = local | anchor[None, :]
    value = ((h * o.float(via)) * bonus[None, :]) @ h
    return -o.xp.log(o.clip(value, 1e-30, 1e20)) / beta


def bounded(o, b, f, bonus, boost, left, right):
    """Evaluate the same finite sum on a bounded symmetric proposal graph."""
    n = len(f)
    grid = b["candidates"]
    env = topology(o, o.clip(grid, 0, n - 1), grid >= 0)
    k = env.nbr.shape[1]
    direct = o.cat((boost, o.zeros((n, k - FIXED))))
    local = f[:, None, :] * cols(o, f, env)
    h = local.sum(-1) + direct
    # Sum first over local intermediates outside the landmark set.
    eligible = b["local"] & ~b["anchor"][env.nbr]
    a = h * o.float(eligible) * bonus[env.nbr]
    summary = (a[..., None] * cols(o, f, env)).sum(1)
    y = (summary[:, None] * cols(o, f, env)).sum(-1)
    y = y + common(o, env, a[..., None], direct[..., None])[..., 0]
    # The complete landmark term has exactly sixteen columns.
    p = b["piv"]
    sparse = (direct[:, :, None] * o.float(env.nbr[:, :, None] == p[None, None, :])).sum(1)
    columns = f @ gather(o, f, p).T + sparse
    w = columns * (bonus[p] * o.float(b["ap"]))[None, :]
    value = y + (w[:, None, :] * cols(o, columns, env)).sum(-1)
    dist = -o.xp.log(o.clip(value, 1e-30, 1e20)) / BETA
    z = 0.5 * (
        (left[:, None] * cols(o, right, env)).sum(-1)
        + (right[:, None] * cols(o, left, env)).sum(-1)
    )
    return env, dist, z


def update(o, b, s, h, node, w, enabled=True):
    """Insert only mutually selected pairs. Occupancy does not penalize degree."""
    xp = o.xp
    n = len(node)
    live = o.float(b["live"])
    valid = o.float(s.valid)
    pooled = scalar_rows(o, h * valid[..., None]) / (1.0 + valid.sum(1, keepdims=True))
    raw = (tile(o, o.cat((node, pooled, b["boundary"][:, None]))) @ w["gate"])[:n]
    u = xp.sigmoid(raw[:, 0]) * live
    packet = xp.sigmoid(raw[:, 1:17]) + 1e-3
    a, c = packets(o, u, packet[:, :8], packet[:, 8:])
    f = 0.042 * xp.sigmoid(raw[:, 17:25]) * live[:, None]
    bonus = xp.exp((BETA * 4.5) * b["boundary"]) * live
    order = xp.abs(s.nbr - o.ids(n)[:, None])
    input_h = square(o, h) if n <= 64 else tile(o, h)
    intensity = (input_h @ w["tight"])[:n, : h.shape[1], 0]
    intensity = 0.5 * (intensity + transpose(o, intensity, s))
    sites = s.nbr if n <= 512 else o.xp.broadcast_to(o.ids(FIXED)[None, :], s.nbr.shape)
    path = gather_pairs(o, b["path"], sites)
    link = gather_pairs(o, b["edge"], sites)
    bond = gather_pairs(o, b["bond"], sites)
    baseline = xp.where(bond > 0, 1.5 + 3.9 * (b["task"] == "R1"), 4.7 + 1.6 * path - 1.6 * link)
    base = xp.exp(-BETA * baseline + 0.45 * xp.tanh(intensity))
    boost = valid * xp.where(order == 0, 1.0, base)
    if n <= 512:
        z = cut(scale(o, tile(o, u), tile(o, a), tile(o, c), cap=True, dense=True), n)
        if n > 64:
            # Missing slots map to distinct private columns outside the live array.
            keys = xp.where(s.valid, s.nbr, n + o.ids(FIXED)[None, :])
            buffer = o.zeros((n, n + FIXED))
            if o.device == "cuda":
                from .kernels import Insertion

                full = Insertion.apply(o.zeros((n, n)), s.nbr, s.valid, boost)
            elif o.is_torch:
                full = buffer.scatter(1, keys, boost)[:, :n]
            else:
                full = xp.put_along_axis(buffer, keys, boost, 1)[:, :n]
        else:
            full = boost
        ft = tile(o, f)
        d = cut(
            tropical(
                o,
                ft @ ft.T + square(o, full),
                square(o, b["local"]),
                tile(o, b["anchor"]),
                tile(o, bonus),
            ),
            n,
        )
        d = 0.5 * (d + d.T)
        grid = xp.broadcast_to(o.ids(n)[None, :], (n, n))
        eligible = b["live"][:, None] & b["live"][None, :] & ~b["local"]
    else:
        left, right = scale(o, u, a, c, cap=True)
        env, d, z = bounded(o, b, f, bonus, boost, left, right)
        d = 0.5 * (d + transpose(o, d, env))
        grid = env.nbr
        eligible = env.valid & ~b["local"]
    if n <= 64:
        return s, sites, z, d, u
    score = xp.log1p(z * live.sum() * 2.0) - BETA * d
    chosen, ids, mutual = promote(o, score, grid, eligible)
    if not enabled:
        mutual = mutual & False
    idx = o.cat((s.nbr, ids))
    valid = o.cat((s.valid, mutual))
    slots = o.cat((sites, chosen))
    # An empty slot has one encoding, independent of the rejected proposal.
    idx = xp.where(valid, idx, 0)
    slots = xp.where(valid, slots, 0)
    new = topology(o, idx, valid)
    return new, slots, selected(o, z, slots, valid), selected(o, d, slots, valid), u
