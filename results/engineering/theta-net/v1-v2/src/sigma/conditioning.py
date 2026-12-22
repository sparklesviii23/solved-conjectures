# (c) 2026 Vlad-Andrei Pomirleanu
"""Conditional prior odds on the live ribbon support. Labels enter the fit only."""

import numpy as np
from scipy.special import expit
from scipy.optimize import minimize

SIZE = 23
RIDGE = 16.0
MIX = 0.85


def descriptors(v, active, initial, prior):
    i, j = np.where(np.triu(active, 1))
    n = len(active)
    q = v.graph
    a = v.part.open
    paired = v.part.mates
    near = np.minimum(
        np.where(paired[i] >= 0, np.abs(paired[i] - j), n),
        np.where(paired[j] >= 0, np.abs(paired[j] - i), n),
    )
    term = np.zeros(n)
    outer = np.zeros(n)
    for ladder in q.stacks:
        term[ladder[0]] = 1
        term[ladder[-1]] = 1
        outer[ladder[0]] = 1
    # Manhattan distance to a matched pair on the diagram.
    adjacent = np.zeros(len(i), bool)
    for r in range(-5, 6):
        u = i + r
        ok = (u >= 0) & (u < n)
        opposite = paired[np.clip(u, 0, n - 1)]
        adjacent |= ok & (opposite >= 0) & (abs(opposite - j) <= 5 - abs(r))
    face = q.face
    kind = v.kind[i, j]
    degree = q.degree[face[i]] + q.degree[face[j]]
    path = v.separation[i, j]
    d0 = prior[i, j]
    d = np.linalg.norm(initial[i] - initial[j], axis=1)
    cols = np.column_stack(
        (
            (i <= 3) | (j >= n - 4),
            adjacent,
            term[i] + term[j],
            outer[i] + outer[j],
            q.branch[face[i]].astype(int) + q.branch[face[j]],
            q.corner[i] + q.corner[j],
            (q.body[i] >= 0) | (q.body[j] >= 0),
            a[i] * a[j],
            np.maximum(a[i], a[j]),
            degree,
            d,
            v.score[i, j],
            v.mass[i, j] * n,
            d - d0,
            (i < 5) | (j >= n - 5),
            np.log1p(j - i),
            np.log1p(near),
            np.log1p(path),
            np.log1p(d0),
            kind == 1,
            kind == 2,
            kind == 3,
            np.ones(len(i)),
        )
    )
    if cols.shape != (len(i), SIZE) or not np.isfinite(cols).all():
        raise ValueError("Invalid ribbon covariates")
    ids = np.zeros((n, n), np.int32)
    ids[i, j] = ids[j, i] = np.arange(1, len(i) + 1)
    feature = np.vstack((np.zeros((1, SIZE)), cols))
    return feature.astype("f"), ids


def sufficient(b, y):
    i, j = np.where(np.triu(b["active"], 1))
    features = b["conditional"][0][1:]
    targets = np.asarray(y, dtype=np.float64)
    labels = np.sum((targets[i] - targets[j]) ** 2, axis=1) < 64.0
    if len(labels) != len(features):
        raise ValueError("Support mismatch")
    return features, labels


def estimate(samples, prior):
    # A repeated observation has unit mass across all its reference realizations.
    from collections import Counter

    freq = Counter(key for key, _, _ in samples)
    x = np.concatenate([f for _, f, _ in samples]).astype(np.float64)
    y = np.concatenate([a for _, _, a in samples]).astype(np.float64)
    obs = np.concatenate([np.full(len(a), 1.0 / freq[key]) for key, _, a in samples])
    beta = np.zeros(SIZE, np.float64)
    if not len(y) or y.min() == y.max():
        return beta.astype("f")
    cov = x[:, :-1]
    center = cov.mean(0)
    scale = np.maximum(cov.std(0), 0.1)
    design = (cov - center) / scale
    offset = np.log((obs @ y) / (obs @ (1.0 - y)))

    def objective(t):
        logit = design @ t + offset
        loss = obs @ (np.logaddexp(0.0, logit) - y * logit) + 0.5 * RIDGE * (t @ t)
        grad = (obs * (expit(logit) - y)) @ design + RIDGE * t
        return float(loss), grad

    fit = minimize(objective, np.zeros(SIZE - 1), method="L-BFGS-B", jac=True)
    if not fit.success or not np.isfinite(fit.x).all():
        raise ArithmeticError("Conditional calibration")
    beta[:-1] = fit.x / scale
    beta[-1] = offset - prior - center @ beta[:-1]
    return beta.astype("f")


def posterior(o, b, w, odds, prior):
    if "offset" not in w:
        return odds
    x, rows = b["conditional"]
    delta = o.clip((x * w["offset"]).sum(-1), -4.0, 4.0)[rows]
    return o.xp.where(b["active"], (1.0 - MIX) * odds + MIX * (prior + delta), odds)
