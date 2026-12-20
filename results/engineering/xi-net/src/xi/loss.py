# (c) 2026 Vlad-Andrei Pomirleanu
"""Supervision on the complete metric and on the live incidence set."""

import numpy as np
from omega.objective import _top_quaternion, unit, cross
from .connection import oriented, center
from .model import phase_energy
from .observations import SCALE
from .capacity import total
from .tiles import allsum, tile, square, width


def prior(training):
    hits = 0
    count = 0
    for sample in training:
        x = sample["X"]
        i, j = np.triu_indices(len(x), 12)
        hits += int((((x[i] - x[j]) ** 2).sum(1) < 64).sum())
        count += len(i)
    return float(np.log((hits + 0.5) / (count - hits + 0.5)))


def proper_rotation(o, x, y):
    """Kabsch optimum via Horn's unit quaternion. Inputs are row coordinates."""
    # Both operands have already been centered on live sites.
    m = total(o, tile(o, o.stop(x)[:, :, None] * o.stop(y)[:, None, :]), 0)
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
        from omega.cuda_grid import principal_quaternion

        quat = principal_quaternion(k)
    else:
        quat = _top_quaternion(o, k)
    quat = unit(o, quat)
    a, u = quat[0], quat[1:]
    skew = cross(o, o.xp.broadcast_to(u[None, :], (3, 3)), o.eye(3))
    return (2 * a * a - 1) * o.eye(3) + 2 * u[:, None] * u[None, :] + 2 * a * skew


def distances(o, x):
    y = tile(o, x)
    return o.xp.sqrt(((y[:, None] - y[None]) ** 2).sum(-1) + 1e-6)[: len(x), : len(x)]


def loss(o, b, result, y):
    xp = o.xp
    task = b["task"]
    length = SCALE[task]
    x = result["X"]
    live = o.float(b["live"])
    n = live.sum()
    valid = live[:, None] * live[None, :]
    j = o.cast(result["index"], o.index)
    m = result["mask"]
    dp = distances(o, x)
    dt = distances(o, y)
    d = o.take(dt, j) if len(x) > 64 else dt

    def mean(z, weight):
        return allsum(o, z * weight) / (allsum(o, weight) + 1e-6)

    def smooth(z):
        return xp.sqrt(z * z + 0.01) - 0.1

    # A rank-16 sketch approximates the four-coordinate Gram at each site.
    z = tile(o, result["sketch"])
    residual = 4.0 * (z @ z.swapaxes(1, 2)) - tile(o, b["raw"][:, 20:36]).reshape(-1, 4, 4)
    fidelity = ((residual * residual).sum() + 2.0 * (tile(o, result["defect"]) ** 2).sum()) / (
        16.0 * n
    )
    pair = mean(smooth((result["d0"] - d) / length), m)
    if task == "D":

        def relative(a, b):
            return xp.sqrt((((a - b) ** 2) * valid).sum() / ((b * b * valid).sum() + 1e-8) + 1e-8)

        return (
            0.01 * fidelity
            + 6.0 * relative(dp, dt)
            + relative(dp * dp, dt * dt)
            + 0.45 * pair
            + 0.02 * result["E"].mean()
        )
    i = o.ids(len(x))[:, None]
    p = result["P"] + (1.0 - m) * 0.5
    hit = o.float(d < 8.0)
    far = m * o.float(xp.abs(i - j) >= 12)
    factor = 12.0 if task == "R1" else 1.0
    contact = -mean(factor * hit * xp.log(p) + (1.0 - hit) * xp.log1p(-p), far)
    free = mean(phase_energy(o, d, p, result["d1"], result["d0"], length), m)
    full = mean(smooth((dp - dt) / length), valid)
    from .junction import selected as restrict

    selected = dp if len(x) <= 64 else restrict(o, dp, j, m > 0.0)
    local = mean(smooth((selected - d) / length), result["bond"])
    y = center(o, y, live)
    rigid = x @ proper_rotation(o, x, y) - y
    rms = xp.sqrt(allsum(o, rigid * rigid) / n + 1e-6) / length
    target = xp.tanh(oriented(o, b, y[:, None] / length)[0][..., 0])
    chiral = mean((target - result["chi"]) ** 2, b["turn"])
    occupied = o.float((far * hit).sum(1) > 0)
    capacity = mean((result["capacity"] - occupied) ** 2, live)
    remote = 0.0
    if task == "R1":
        label = o.float(dt < 8.0)
        a = (8.0 - dp) / 1.5
        entropy = xp.log1p(xp.exp(-xp.abs(a))) + 0.5 * (a + xp.abs(a)) - a * label
        remote = mean((1.0 + 15.0 * label) * entropy, valid * o.float(i.T - i >= 12))
    # Supervise the metric before the nonlinear corrector and the two-hop
    # prediction independently. The latter is also the insertion score.
    start = mean(smooth((distances(o, result["seed"]) - dt) / length), valid)
    closure = mean(smooth((result["tropical"] - d) / length), m * (1.0 - result["bond"]))
    global_term = 0.45 * full + 0.5 * start + 0.3 * rms + 0.5 * pair + 0.2 * free
    constraints = (
        1.6 * local
        + 0.12 * chiral
        + 0.1 * contact
        + 0.05 * capacity
        + 0.1 * remote
        + 0.02 * closure
    )
    return (
        global_term
        + constraints
        + 0.015 * result["E"].mean()
        + (0.12 if task == "A" else 0.04) * fidelity
    ) / 3.955
