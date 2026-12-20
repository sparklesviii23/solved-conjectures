# (c) 2026 Vlad-Andrei Pomirleanu
"""Tree transport, relative phases and candidate proposals."""

import math

from omega.dyadic import gather
from omega.ops import norm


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
    sq = product(a, a)
    r = o.eye(3) + sinc[..., None, None] * a + cosc[..., None, None] * sq
    j = o.eye(3) + cosc[..., None, None] * a + sincc[..., None, None] * sq
    return r, (product(j, v[..., None]))[..., 0]


def prefix(o, r, t, jumps, deterministic=True):
    """Pointer doubling. Composition order is ancestor followed by descendant."""
    for up in jumps:
        a = gather(o, r, up, deterministic)
        t = gather(o, t, up, deterministic) + (product(a, t[..., None]))[..., 0]
        r = product(a, r)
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


def product(a, b):
    return (a[..., :, 0:1] * b[..., 0:1, :] + a[..., :, 1:2] * b[..., 1:2, :]) + a[..., :, 2:3] * b[
        ..., 2:3, :
    ]
