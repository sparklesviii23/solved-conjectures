# (c) 2026 Vlad-Andrei Pomirleanu
"""Proper fits of both global gauges and signed tetrahedra at two resolutions."""

import numpy as np
from omega.geometry import volume
from .priors import proper, screw, metric_seed, project_metric


def strain(y, stacks):
    total = 0.0
    count = 0
    for row in stacks:
        ids = row.ravel()
        ideal = screw(len(row)).reshape(-1, 3)
        fit = proper(ideal, y[ids])
        total += np.sum((fit - y[ids]) ** 2)
        count += len(ids)
    return total / max(1, count)


def gauge(y, stacks):
    """Select a global sign before imposing any local rigid coordinates."""
    a, b = strain(y, stacks), strain(-y, stacks)
    return (-y if a > b else y), float(abs(a - b) / (a + b + 1.0e-10))


def coarse(graph):
    """Rows average one entire stem or one free arc, with one query per vertex."""
    n = len(graph.face)
    group = np.where(graph.body >= 0, graph.body, -2 - graph.arc)
    w = (group[:, None] == group[None, :]).astype(float)
    w /= w.sum(1, keepdims=True)
    stars = np.zeros((n, 3), np.int32)
    ok = np.zeros(n, bool)
    if len(set(group)) >= 4:
        for i in range(n):
            seen = {int(group[i])}
            neighbors = []
            for d in range(1, n):
                for j in (i - d, i + d):
                    if 0 <= j < n and group[j] not in seen:
                        seen.add(int(group[j]))
                        neighbors.append(j)
                if len(neighbors) >= 3:
                    break
            if len(neighbors) >= 3:
                stars[i] = neighbors[:3]
                ok[i] = True
    return w.astype("f"), stars, ok


def scaffolds(prior, bond, local, geometry, cfg):
    """Both global alternatives use only positive-determinant stack fits."""
    raw = metric_seed(prior)
    stacks = geometry.cylinders
    y, confidence = gauge(raw, stacks) if cfg.orient else (raw, 0.0)

    def fit(z):
        return project_metric(prior, bond, local, stacks, seed=z)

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
    local = o.stop(local)
    global_value = o.stop(global_value)
    coarse = b["coarse"]
    first = b["initial"]
    second = b["other"]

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
