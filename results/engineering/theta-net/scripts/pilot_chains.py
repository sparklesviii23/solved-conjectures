# (c) 2026 Vlad-Andrei Pomirleanu
"""Score paired calibration variants and restore the fixed training state."""

import numpy as np
from scipy.spatial.distance import cdist
from grouping import truth
from theta.loss import calibration
from theta.training import Solver
from evaluation import control,score_one,contact_table
from seal import save_weights


def summarize(task, row, b, points, extra):
    true = truth(row["entries"])
    d = cdist(points, points)
    calls = np.triu(d < 8.0, 12)
    z = [score_one(task, points, e) for e in row["entries"]]
    result = dict(
        key=row["key"],
        fold=row["fold"],
        n=len(points),
        entries=len(z),
        **control(calls, true),
        live=control(np.triu(b["active"], 1), true),
        weld=control(np.triu(b["weld"] > 0, 1), true),
    )
    for k in ("rmsd", "agreement", "mae", "reflected", "bond", "overlap"):
        result[k] = float(np.mean([s[k] for s in z]))
    if extra is not None:
        order, sheet, score = extra
        taken = (order > 0) & (order <= sheet)
        result.update(
            plaque=control(np.triu(order > 0, 1), true),
            imposed=control(np.triu(taken, 1), true),
            reached=control(calls & taken, true),
            sheet=sheet,
            polarity=score,
        )
    return result


def pooled(rows):
    if not rows:
        return None
    r = contact_table(rows)
    for k in ("rmsd", "agreement", "reflected", "overlap", "bond", "mae"):
        r[k] = float(np.average([v[k] for v in rows], weights=[v["entries"] for v in rows]))
    for k in ("live", "weld", "plaque", "imposed", "reached"):
        if k in rows[0]:
            r[k] = contact_table([v[k] for v in rows])
    return r


def model(o, task, train, fold, steps, cfg, cache, folder, use):
    if not steps:
        return None, None
    filename = folder / (task + str(fold) + ".npz")
    samples = [(r["key"], e) for r in train for e in r["entries"]]
    prior = calibration([e for k, e in samples])["logit"]
    if use:
        return o.convert(dict(np.load(filename))), prior
    solver = Solver(o, prior, 0, cfg)
    rng = np.random.default_rng(0)
    for i in range(steps):
        key, e = samples[rng.integers(len(samples))]
        lr = (
            0.001
            * min(1.0, (i + 1) / 100)
            * (0.05 + 0.95 * (0.5 + 0.5 * np.cos(np.pi * i / steps)))
        )
        solver.update(o.convert(cache[key]), o.array(e["X"]), lr)
    w = solver.unravel(solver.ema)
    save_weights(filename, {k: o.numpy(v) for k, v in w.items()})
    return w, prior
