# (c) 2026 Vlad-Andrei Pomirleanu
"""Proper fits of both global gauges and signed tetrahedra at two resolutions."""

import numpy as np
from omega.geometry import volume
from .priors import proper, screw, metric_seed, project_metric


def strain(y,stacks,shape=()):
    total = 0.0
    count = 0
    for row in stacks:
        ids = row.ravel()
        ideal = screw(len(row),shape).reshape(-1, 3)
        fit = proper(ideal, y[ids])
        total += np.sum((fit - y[ids]) ** 2)
        count += len(ids)
    return total / max(1, count)


def gauge(y,stacks,shape=()):
    """Select a global sign before imposing any local rigid coordinates."""
    a, b = strain(y,stacks,shape),strain(-y,stacks,shape)
    return (-y if a > b else y), float(abs(a - b) / (a + b + 1.0e-10))


def coarse(graph, reference=None):
    """Use only rigid stem centroids for the far vote. Each free query has unit mass."""
    n = len(graph.body)
    group = graph.body
    w = np.eye(n, dtype="f")
    ids = np.unique(group[group >= 0])
    stars = np.zeros((n, 3), np.int32)
    ok = np.zeros(n, bool)
    if len(ids) < 3:
        if reference is None:
            # Expose the local signed-volume fallback to geometric diagnostics.
            from .observations import star_data
            stars, ok = star_data(n, set(), "R1")
        return w, stars, ok
    leaders = []
    for stem in ids:
        sites = np.flatnonzero(group == stem)
        leaders.append(int(sites[0]))
        w[sites] = 0
        w[np.ix_(sites, sites)] = 1. / len(sites)
    centers = None if reference is None else w @ reference
    for i in range(n):
        choices = [j for j in leaders if group[j] != group[i]]
        choices.sort(key=lambda j: (abs(j-i), j))
        if len(choices) < 3:
            continue
        a, b = choices[:2]
        for c in choices[2:]:
            if centers is not None:
                x, y = centers[b]-centers[a], centers[c]-centers[a]
                if np.linalg.norm(np.cross(x,y)) <= 1.e-5 * max(1.,np.linalg.norm(x)*np.linalg.norm(y)):
                    continue
            stars[i] = a,b,c
            ok[i] = True
            break
    return w, stars, ok


def reference_shape(cfg,n):
    """Continue the pitch and twist from the reference to the fitted screw."""
    from .priors import RADIUS,TWIST,PHASE,HEIGHT,PITCH
    ref = RADIUS,TWIST,PHASE,HEIGHT,PITCH
    shape = cfg.short_shape if n<=85 else cfg.medium_shape
    fraction = cfg.short_mix if n<=85 else cfg.medium_mix
    if not 0.<=fraction<=1.:
        raise ValueError("Screw continuation")
    if fraction==1. or not shape:
        return shape
    if fraction==0.:
        return ref
    return tuple(x+fraction*(y-x) for x,y in zip(ref,shape))


def scaffolds(prior, bond, local, geometry, cfg):
    """Both global alternatives use only positive-determinant stack fits."""
    raw = metric_seed(prior)
    stacks = geometry.cylinders
    shape = reference_shape(cfg,len(raw))
    y, confidence = gauge(raw,stacks,shape) if cfg.orient else (raw, 0.0)

    def fit(z):
        return project_metric(prior, bond, local, stacks, rounds=cfg.anchor_steps,seed=z,shape=shape)

    x = fit(y)
    alt = fit(-y) if cfg.orient else x
    return x, alt, y, confidence


def signed(o, x, info):
    centroid, stars, valid = info
    return o.xp.tanh(volume(o, (centroid @ x) / 11.0, stars)) * o.float(valid)


def cost_difference(first, second, prediction, valid):
    """Factor two squared errors at each site before reducing the signed margin."""
    return ((second - first) * (second + first - 2.0 * prediction) * valid).mean()


def votes(o, b, local, global_value):
    """Compare local stars and centroid tetrahedra on both right-handed fits."""
    xp = o.xp
    coarse = b["coarse"]
    first = b.get("vote_initial",b["initial"])
    second = b.get("vote_other",b["other"])

    def near(x):
        return xp.tanh(volume(o, x / 5.9, b["stars"]))

    near_cost = cost_difference(near(first), near(second), local, o.float(b["star_valid"]))
    far_cost = cost_difference(
        signed(o, first, coarse), signed(o, second, coarse), global_value, o.float(coarse[2])
    )
    # The unprojected scaffold provides an odd signed-volume tie statistic.
    y = b["scaffold"]
    raw = xp.tanh(volume(o, y / 5.9, b["stars"]))
    correlation = (o.float(b["star_valid"]) * raw * local).mean()
    return near_cost, far_cost, correlation


def orient(o, b, local, global_value):
    xp = o.xp
    near, far, correlation = votes(o, b, local, global_value)
    score = (
        near
        + b["angle_weight"] * far
        + b["raw_weight"] * correlation
        + b["hand_weight"] * b["hand_score"]
    )
    first, second = b["initial"], b["other"]
    use_first = o.stop(score >= 0.0)
    return xp.where(use_first, first, second), score
