# (c) 2026 Vlad-Andrei Pomirleanu
"""Tree transport, relative phases and candidate proposals."""

import math

from .dyadic import gather
from .ops import norm


def exp_se3(o, twist):
    """Exponential in angular, linear order. Translation uses the left Jacobian."""
    xp = o.xp
    w, v = twist[..., :3], twist[..., 3:]
    x, y, z = w[..., 0], w[..., 1], w[..., 2]
    zero = x * 0
    a = o.stack((zero, -z, y, z, zero, -x, -y, x, zero)).reshape(*x.shape, 3, 3)
    s = (w * w).sum(-1)
    small = s < 0.04
    safe = xp.where(small, 1.0, s)
    t = xp.sqrt(safe)
    sinc = xp.where(small, 1 - s / 6 + s * s / 120 - s * s * s / 5040, xp.sin(t) / t)
    cosc = xp.where(small, 0.5 - s / 24 + s * s / 720 - s * s * s / 40320, (1 - xp.cos(t)) / safe)
    sincc = xp.where(
        small, 1 / 6 - s / 120 + s * s / 5040 - s * s * s / 362880, (t - xp.sin(t)) / (t * safe)
    )
    sq = a @ a
    r = o.eye(3) + sinc[..., None, None] * a + cosc[..., None, None] * sq
    j = o.eye(3) + cosc[..., None, None] * a + sincc[..., None, None] * sq
    return r, (j @ v[..., None])[..., 0]


def prefix(o, r, t, jumps, deterministic=True):
    """Pointer doubling. Composition order is ancestor followed by descendant."""
    for up in jumps:
        a = gather(o, r, up, deterministic)
        t = gather(o, t, up, deterministic) + (a @ t[..., None])[..., 0]
        r = a @ r
    return r, t


def transport(o, b, node, w, cfg):
    n, k = len(node), cfg.views
    up = b["jumps"][0]
    parent = gather(o, node, up, cfg.deterministic)
    h = o.cat((node, parent, b["parent_info"]))
    delta = o.xp.tanh(h @ w["screw"] + w["screw_bias"]).reshape(n, k, 6)
    d = b["parent_info"][:, -1, None]
    chain = b["parent_info"][:, 0, None]
    angle = o.float(o.ids(k))[None, :] * float(2 * math.pi / k)
    size = (b["cov"] + b["cov"][up])[:, None]
    if b["task"] == "R1":
        theta = 2 * math.pi / 11
        size = chain * size + (1 - chain) * 14.0
        axial = 0.48
    elif b["task"] == "R2":
        theta = 1.91
        axial = 0.35
    else:
        theta = 1.745
        axial = 0.56
    z = d + 0 * angle
    phase = angle + 0.35 * d
    prior = o.stack(
        (
            0.15 * o.xp.cos(phase),
            0.15 * o.xp.sin(phase),
            theta * z,
            size * math.sqrt(1 - axial**2) * o.xp.cos(angle) * z,
            size * math.sqrt(1 - axial**2) * o.xp.sin(angle) * z,
            size * axial * z,
        )
    )
    perturb = delta * o.constant([0.50, 0.50, 0.40, 0.25, 0.25, 0.25], o.fp)
    screw = (prior + perturb) * o.float(up != o.ids(n))[:, None, None]
    rot, pos = exp_se3(o, screw)
    return prefix(o, rot, pos, b["jumps"], cfg.deterministic)


def geodesic(o, b, i, j):
    """Unweighted distance on the rooted spanning tree by binary lifting."""
    if b["layout"].dense:
        return b["tree_paths"][i, j]
    depth = b["depth"]
    di, dj = depth[i], depth[j]
    a = o.xp.where(di >= dj, i, j)
    c = o.xp.where(di >= dj, j, i)
    gap = o.xp.abs(di - dj)
    for k, jump in enumerate(b["jumps"]):
        a = o.xp.where(((gap >> k) & 1) != 0, jump[a], a)
    for jump in reversed(b["jumps"]):
        u, v = jump[a], jump[c]
        diff = u != v
        a, c = o.xp.where(diff, u, a), o.xp.where(diff, v, c)
    lca = o.xp.where(a == c, a, b["jumps"][0][a])
    return di + dj - 2 * depth[lca]


def relative(o, b, i, j):
    """Phases use edge differences only. A change of graph can change the paths."""
    g = o.float(geodesic(o, b, i, j))
    s = o.float(j - i)
    d = o.xp.abs(s)
    phase = s * float(2 * math.pi / (11 if b["task"] == "R1" else 3.6))
    topo = o.float((b["bonds"][i] == j[..., None]).any(-1))
    link = o.float((b["links"][i] == j[..., None]).any(-1))
    return o.stack(
        (
            topo,
            link,
            g / (g + 4),
            d / (d + 8),
            s / (d + 4),
            o.xp.sin(phase),
            o.xp.cos(phase),
            o.float(i == j),
        )
    )


def projected_neighbors(o, positions):
    """Two neighbors per tree view in a sorted spatial projection."""
    n, k = positions.shape[:2]
    pos = o.stop(positions)
    axis = o.float(o.ids(k)) * float(2 * math.pi / k)
    direction = o.stack((o.xp.cos(axis), o.xp.sin(axis), 0.5 + 0 * axis))
    key = (pos * direction[None]).sum(-1).T
    # Lexicographic order by a half-unit cell and site ID. Distances below
    # use unrounded positions. The integer composite key cannot overflow.
    cap = ((1 << 30) - 1) // n
    cell = o.cast(o.clip(o.xp.floor(2 * key + 0.5), -cap, cap), o.index)
    perm = o.sortidx(cell * n + o.ids(n)[None, :])
    inv = o.sortidx(perm)
    prev = o.take(perm, (inv + n - 1) % n)
    nxt = o.take(perm, (inv + 1) % n)
    return o.cat((prev.T, nxt.T))


def proximity(o, positions, idx, scale, deterministic):
    """Soft union of spatial hypotheses with one resolution per view."""
    y = gather(o, positions, idx, deterministic)
    diff = y - positions[:, None]
    d = norm(o, diff)
    responses = 1 / (1 + (d / scale) ** 2)
    return responses
