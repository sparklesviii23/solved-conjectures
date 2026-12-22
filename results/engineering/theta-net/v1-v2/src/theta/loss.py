# (c) 2026 Vlad-Andrei Pomirleanu
"""Supervision is separate from all observation and prediction functions."""

import numpy as np
from omega.geometry import volume
from omega.objective import proper_rotation
from .origami import phase_energy, distances
from .config import LENGTH


def calibration(training):
    positives = 0
    count = 0
    for sample in training:
        y = sample["X"].astype(float)
        i, j = np.triu_indices(len(y), 12)
        positives += int((((y[i] - y[j]) ** 2).sum(1) < 64.0).sum())
        count += len(i)
    return dict(
        pairs=count,
        hits=positives,
        logit=float(np.log((positives + 0.5) / (count - positives + 0.5))),
    )


def weighted(x, mask):
    return (x * mask).sum() / (mask.sum() + 1.0e-6)


def rigid(o, x, y, proper):
    u = x - x.mean(0)
    v = y - y.mean(0)
    if not proper:
        a = o.stop(u).T @ v
        det = (
            a[0, 0] * (a[1, 1] * a[2, 2] - a[1, 2] * a[2, 1])
            - a[0, 1] * (a[1, 0] * a[2, 2] - a[1, 2] * a[2, 0])
            + a[0, 2] * (a[1, 0] * a[2, 1] - a[1, 1] * a[2, 0])
        )
        u = o.xp.where(det < 0, -u, u)
    transform = proper_rotation(o, u, v)
    diff = u @ transform - v
    return o.xp.sqrt((diff * diff).sum(-1).mean() + 1.0e-6)


def polarity_target(o, x, y, floor):
    """Smooth sign of the normalized, centered cross covariance."""
    from omega.geometry import cross
    a=x-x.mean(0,keepdims=True)
    b=y-y.mean(0,keepdims=True)
    h=a.T@b/o.xp.sqrt((a*a).sum()*(b*b).sum()+1.e-12)
    det=(h[0]*cross(o,h[1],h[2])).sum()
    return det/o.xp.sqrt(det*det+floor*floor)


def polarity_cost(o, b, out, y):
    """Compare two proper fits. The discrete sheet choice has no derivative."""
    active=o.float(b["coarse"][2]).sum()
    far=o.float(active>0.)
    sigma=b["signed_near"]+b["signed_far"]*b["angle_weight"]*far
    sign=out["polarity"]/sigma
    first=polarity_target(o,b["initial"],y,b["signed_floor"])
    second=polarity_target(o,b["other"],y,b["signed_floor"])
    z=o.stop(.5*(first-second))
    return o.xp.sqrt(1.+sign*sign)-z*sign


def loss(o, b, out, y, tile_rows=4096):
    xp = o.xp
    task = b["task"]
    length = LENGTH[task]
    x = out["X"]
    if len(x) > 512:
        from .geometry_rows import objective
        return objective(o,b,out,y,length,tile_rows)
    d = distances(o, y)
    pred = distances(o, x)
    valid = 1.0 - o.eye(len(x))

    def smooth(z):
        return xp.sqrt(z * z + 0.04) - 0.2

    metric = weighted(smooth((out["d0"] - d) / length), valid)
    if task == "D":

        def rel(a, c):
            return xp.sqrt(((a - c) ** 2).sum() / ((c * c).sum() + 1.0e-6) + 1.0e-9)

        return 6.0 * rel(pred, d) + 0.75 * rel(pred * pred, d * d) + 0.32 * metric
    discrepancy = weighted(smooth((pred - d) / length), valid)
    if task=="A" and b.get("bond_softening",0.):
        # The chord derivative remains bounded near a coincident pair.
        e = b["bond_softening"]**2
        residual = xp.sqrt(pred*pred+e)-xp.sqrt(d*d+e)
    else:
        residual = pred-d
    bond = weighted(smooth(residual / length),o.float(b["bond"]))
    idx = o.ids(len(x))
    far = o.float(idx[None, :] - idx[:, None] >= 12)
    hit = o.float(d < 8.0)
    prob = out["P"]
    logloss = -weighted(hit * xp.log(prob) + (1.0 - hit) * xp.log1p(-prob), far)
    volume_true = xp.tanh(volume(o, y / length, b["stars"]))
    orientation = weighted((volume_true - out["chi"]) ** 2, o.float(b["star_valid"]))
    rigidity = rigid(o, x, y, task != "A") / length
    acc = weighted(1.0 - 1.0 / (1.0 + ((pred - d) / 1.65) ** 2), valid * o.float(d < 15.0))
    if task == "R1":
        from .chirality import signed

        coarse_target = signed(o, y, b["coarse"])
        orientation = orientation + weighted(
            (coarse_target - out["global_chi"]) ** 2, o.float(b["coarse"][2])
        )
        mixture = weighted(phase_energy(o, d, prob, out["d1"], out["d0"]), far)
        # Fit the likelihood ratio under equal class weights. Restore the
        # empirical log odds in the physical potential and in inference.
        log_ratio = out["log_ratio"]

        def balanced(mask):
            pos = mask * hit
            neg = mask * (1.0 - hit)
            return 0.5 * (
                weighted(xp.log1p(xp.exp(-log_ratio)), pos)
                + weighted(xp.log1p(xp.exp(log_ratio)), neg)
            )

        detection = balanced(far) + 0.25 * balanced(o.float(b["active"]))
        order_loss=0.
        if b.get("signed_weight",0.)>0.:
            order_loss=b["signed_weight"]*polarity_cost(o,b,out,y)
        return (
            0.36 * metric
            + 0.36 * discrepancy
            + 0.29 * rigidity
            + 0.8 * bond
            + 0.32 * acc
            + 0.23 * mixture
            + 0.45 * logloss
            + 0.55 * detection
            + 0.15 * orientation
            + order_loss
        )
    if task == "R2":
        return (
            0.7 * metric
            + 0.9 * discrepancy
            + 0.40 * rigidity
            + 3.4 * bond
            + 0.48 * orientation
            + 2.1 * weighted(smooth(2.0 * (out["d0"] - d) / length), o.float(b["bond"]))
        )
    return (
        b.get("metric_weight",.25) * metric
        + 0.13 * discrepancy
        + 0.67 * rigidity
        + 0.3 * bond
        + 1.25 * acc
        + 0.24 * logloss
        + 0.08 * orientation
    )
