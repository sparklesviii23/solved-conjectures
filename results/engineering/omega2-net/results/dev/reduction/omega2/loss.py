# (c) 2026 Vlad-Andrei Pomirleanu
import numpy as np
from omega.objective import _top_quaternion, centered, unit, cross
from .tiles import tile, sumall
from .operators import energy, volume, total


def prior(training):
    hits = 0
    count = 0
    for sample in training:
        x = sample["X"]
        i, j = np.triu_indices(len(x), 12)
        hits += int((((x[i] - x[j]) ** 2).sum(1) < 64).sum())
        count += len(i)
    return float(np.log((hits + 0.5) / (count - hits + 0.5)))


def loss(o, b, out, y):
    xp = o.xp
    live = o.float(b["live"])
    n = live.sum()
    idx = b["index"]
    x = out["X"]
    d = xp.sqrt(((y[:, None] - y[idx]) ** 2).sum(-1) + 1e-6)
    mask = out["mask"]
    p = out["P"]
    free = energy(o, d, p, out["d1"], out["d0"], 0.6, 1.5)
    nonlocal_mask = mask * o.float(xp.abs(idx - o.ids(len(x))[:, None]) >= 12)
    hit = nonlocal_mask * o.float(d < 8)
    miss = nonlocal_mask - hit
    bce = -sumall(o, hit * xp.log(p)) / (1 + hit.sum()) - sumall(
        o, miss * xp.log1p(-p)
    ) / (1 + miss.sum())
    if b["task"]=="D":
        valid=live[:,None]*live[None,:]
        def distances(z):
            return xp.sqrt(((z[:,None]-z[None,:])**2).sum(-1)+1e-8)*valid
        def relative(a,b):
            return xp.sqrt(((a-b)**2).sum()/((b*b).sum()+1e-8)+1e-8)
        dp,dt=distances(x),distances(y)
        return 4*relative(dp,dt)+2*relative(dp*dp,dt*dt)+sumall(o,mask*free)/mask.sum()+.1*out["E"].mean()
    y = (y - tile(o, y * live[:, None]).sum(0) / n) * live[:, None]
    occupied = o.float(hit.sum(1) > 0)
    capacity_loss = sumall(o, ((out["capacity"] - occupied) ** 2) * live) / n
    i = o.ids(len(x))[:, None] + idx * 0
    q = o.float(b["chord"] & (idx > i + 1))
    v = volume(
        o,
        y,
        o.clip(i.reshape(-1), 0, len(x) - 2),
        o.clip(idx.reshape(-1), 1, len(x) - 1),
    )
    v = xp.tanh(0.01 * v.reshape(idx.shape))
    chirality = sumall(o, q * (out["chi"][:, None] - v) ** 2) / (1 + q.sum())
    error = x @ proper_rotation(o, tile(o, x), tile(o, y)) - y
    seed = out["seed"]
    pre = seed @ proper_rotation(o, tile(o, seed), tile(o, y)) - y
    initial = xp.sqrt(sumall(o, pre * pre) / n + 1e-8)
    return (
        initial
        + xp.sqrt(sumall(o, error * error) / n + 1e-8)
        + sumall(o, mask * free) / mask.sum()
        + capacity_loss
        + chirality
        + 0.5 * bce
        + 0.1 * out["E"].mean()
    )


def proper_rotation(o, x, y):
    """Kabsch optimum via Horn's unit quaternion. Inputs are row coordinates."""
    # Both operands have already been centered on live sites.
    m = total(o, o.stop(x)[:,:,None] * o.stop(y)[:,None,:],0)
    trace = (m * o.eye(3)).sum()
    delta = o.stack((m[1, 2] - m[2, 1], m[2, 0] - m[0, 2], m[0, 1] - m[1, 0]))
    k = o.cat(
        (
            o.cat((trace.reshape(1), delta))[None],
            o.cat((delta[:, None], m + m.T - trace * o.eye(3))),
        ),
        0,
    )
    quat = _top_quaternion(o, k)
    quat = unit(o, quat)
    a, u = quat[0], quat[1:]
    skew = cross(o, o.xp.broadcast_to(u[None, :], (3, 3)), o.eye(3))
    return (2 * a * a - 1) * o.eye(3) + 2 * u[:, None] * u[None, :] + 2 * a * skew
