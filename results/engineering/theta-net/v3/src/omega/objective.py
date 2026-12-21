# (c) 2026 Vlad-Andrei Pomirleanu
"""Proper rigid alignment, local-frame errors and pair supervision."""

from .dyadic import gather
from .geometry import centered, length_scale, volume
from .ops import cross, norm, unit


def _top_quaternion(o, a):
    # Three disjoint pair sweeps per cycle. The matrix is only 4 by 4.
    eye = o.eye(4)
    vectors = eye
    indices = o.ids(4)
    for _ in range(6):
        for xor in (1, 2, 3):
            target = indices ^ xor
            other = eye[target]
            diag = (a * eye).sum(-1)
            off = (a * other).sum(-1)
            delta = diag[target] - diag
            sign = o.xp.where(
                delta == 0,
                o.xp.where(target > indices, 1.0, -1.0),
                o.xp.where(delta > 0, 1.0, -1.0),
            )
            t = (
                2
                * off
                * sign
                / (o.xp.abs(delta) + o.xp.sqrt(delta * delta + 4 * off * off + 1e-30))
            )
            c = o.xp.rsqrt(1 + t * t)
            q = c[:, None] * (eye + t[:, None] * other)
            a = q.T @ a @ q
            a = 0.5 * (a + a.T)
            vectors = vectors @ q
    index = o.xp.argmax((a * eye).sum(-1))
    if o.is_torch:
        return vectors.index_select(1, index.reshape(1))[:, 0]
    return vectors[:, index]


def proper_rotation(o, x, y):
    """Kabsch optimum via Horn's unit quaternion. Inputs are row coordinates."""
    m = o.stop(centered(x)).T @ o.stop(centered(y))
    trace = (m * o.eye(3)).sum()
    delta = o.stack((m[1, 2] - m[2, 1], m[2, 0] - m[0, 2], m[0, 1] - m[1, 0]))
    k = o.cat(
        (
            o.cat((trace.reshape(1), delta))[None],
            o.cat((delta[:, None], m + m.T - trace * o.eye(3))),
        ),
        0,
    )
    if o.device == "cuda":
        from .cuda_grid import principal_quaternion

        quat = principal_quaternion(k)
    elif o.device == "metal":
        from theta3.metal_small import horn
        quat = horn(k)
    elif o.is_torch:
        quat = o.xp.linalg.eigh(k)[1][:, -1]
    else:
        quat = _top_quaternion(o, k)
    quat = unit(o, quat)
    a, u = quat[0], quat[1:]
    skew = cross(o, o.xp.broadcast_to(u[None, :], (3, 3)), o.eye(3))
    return (2 * a * a - 1) * o.eye(3) + 2 * u[:, None] * u[None, :] + 2 * a * skew


def tangent_rmsd(o, x, y):
    # The envelope derivative holds away from nonunique optima. Holding
    # the optimal rotation fixed avoids differentiating singular vectors.
    alignment = proper_rotation(o, x, y)
    error = centered(x) @ alignment - centered(y)
    return o.xp.sqrt((error * error).sum(-1).mean() + 1e-8)


def _local(o, x, stars, idx, cfg, scale):
    arms = gather(o, x, stars, cfg.deterministic) - x[:, None]
    u = unit(o, arms[:, 0], (0.30 * scale) ** 2)
    w = unit(o, cross(o, u, arms[:, 1]), (0.40 * scale) ** 2)
    v = cross(o, w, u)
    frame = o.stack((u, v, w))
    relative = gather(o, x, idx, cfg.deterministic) - x[:, None]
    return relative @ frame


def weighted(o, x, mask):
    weight = o.float(mask)
    return (x * weight).sum() / o.clip(weight.sum(), 1.0, 1e12)


def fape(o, b, x, y, idx, mask, cfg):
    local = _local(o, x, b["stars"], idx, cfg, length_scale(b))
    expected = _local(o, y, b["stars"], idx, cfg, length_scale(b))
    scale = length_scale(b)
    error = norm(o, local - expected, (0.05 * scale) ** 2) - 0.05 * scale
    bounded = error * o.xp.rsqrt(1 + (error / (10 * scale)) ** 2)
    return weighted(o, bounded, mask & b["frames"][:, None])


def target(o, x):
    return norm(o, x[:, None] - x[None])


def components(o, b, result, y, cfg):
    x = result["X"]
    dt = target(o, y)
    dp = target(o, x)
    task = b["task"]
    scale = length_scale(b)
    index = result["index"]
    mask = result["mask"]
    i = o.ids(len(x))[:, None]

    def smooth(delta):
        eps = 0.05 * scale
        return o.xp.sqrt(delta * delta + eps * eps) - eps

    err = smooth(dp - dt)
    full = weighted(o, err, i < o.ids(len(x))[None, :]) / scale
    if task == "D":

        def relative(a, b):
            return o.xp.sqrt(((a - b) ** 2).sum() / ((b * b).sum() + 1e-8) + 1e-8)

        full = 4 * relative(dp, dt) + 2 * relative(dp * dp, dt * dt)
    pair = weighted(o, smooth(result["d"] - o.take(dt, index)), mask) / scale
    aux = result["proposals"]
    idx = aux["index"]
    ok = aux["allowed"]
    if task == "R1":
        ok = ok & (o.xp.abs(idx - i) >= 12)
    truth_distance = o.take(dt, idx)
    # Supervise the transport before the metric lift. Each tree view has
    # a direct distance residual, including views with a small mixture weight.
    virtual = o.xp.sqrt(aux["virtual_sq"] + 1e-6)
    transport = (
        weighted(o, smooth(virtual - truth_distance[..., None]).mean(-1), aux["allowed"]) / scale
    )
    truth = o.float(truth_distance < {"R1": 8.0, "R2": 3.0, "A": 6.0, "D": 8.0}[task])
    logit = aux["logits"]
    # Positive weighting only modifies training. The test scorer uses the
    # original fixed distance threshold on the recovered coordinates.
    mult = 1 + truth * (15.0 if task == "R1" else 1.0)
    bce = o.xp.log1p(o.xp.exp(-o.xp.abs(logit))) + 0.5 * (logit + o.xp.abs(logit)) - truth * logit
    contact = weighted(o, mult * bce, ok)
    zero = x.sum() * 0
    local = far = zero
    if task in ("R1", "R2"):
        # The dense training distance table is already available. A Boolean
        # edge mask avoids a many-to-one gather derivative on this table.
        bonded = (b["bonds"][:, :, None] == o.ids(len(x))[None, None, :]).any(1)
        local = weighted(o, err, bonded) / scale
    if task == "R1":
        # A smooth score on the recovered coordinates also penalizes
        # short predictions for remote pairs that are far apart.
        z = (8.0 - dp) / 1.5
        positive = o.float(dt < 8.0)
        entropy = o.xp.log1p(o.xp.exp(-o.xp.abs(z))) + 0.5 * (z + o.xp.abs(z)) - z * positive
        far = weighted(o, (1 + 15 * positive) * entropy, (o.ids(len(x))[None, :] - i) >= 12)
    rigid = frame = chiral = zero
    if task != "D":
        rigid = tangent_rmsd(o, x, y) / scale
        frame = fape(o, b, x, y, index, mask, cfg) / scale
        if cfg.use_chirality:
            v = o.xp.tanh(volume(o, y / scale, b["stars"]))
            u = o.xp.tanh(volume(o, x / scale, b["stars"], cfg.deterministic))
            chiral = weighted(o, (v - result["chi"]) ** 2 + (v - u) ** 2, b["star_valid"])
    return dict(
        distance=full,
        pair=pair,
        contact=contact,
        rigid=rigid,
        frame=frame,
        volume=chiral,
        transport=transport,
        local=local,
        far=far,
    )


def loss(o, b, result, y, cfg):
    c = components(o, b, result, y, cfg)
    rigid = {"R1": 1.5, "R2": 1.0}.get(b["task"], 0.45)
    return (
        c["distance"]
        + 0.5 * c["pair"]
        + 0.10 * c["contact"]
        + rigid * c["rigid"]
        + 0.10 * c["frame"]
        + 0.25 * c["volume"]
        + 0.20 * c["transport"]
        + 0.6 * c["local"]
        + 0.35 * c["far"]
    )
