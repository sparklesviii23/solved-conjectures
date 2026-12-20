# (c) 2026 Vlad-Andrei Pomirleanu
"""Matched development control. These fits have no role in the historical ranking."""

import sys, gc
from pilots import begin, record
from grouping import grouped, split_rows
from pilot_chains import pooled, summarize
from sigma.model import prepare, forward
from sigma.loss import calibration
from sigma.training import Solver
from sigma.conditioning import sufficient, estimate
from omega.runtime import setup
import numpy as np


def matched(o, task, steps):
    rows = grouped(task) + grouped(task, "val")
    cache = {r["key"]: prepare(r["entries"][0], task) for r in rows}
    answers = []
    for fold in (0, 1, 2, 3, 4, -1):
        train, validation = split_rows(rows, fold)
        samples = [(r["key"], e) for r in train for e in r["entries"]]
        prior = calibration([e for k, e in samples])["logit"]
        solver = Solver(o, prior, 0)
        solver.offset = o.array(
            estimate([(k, *sufficient(cache[k], e["X"])) for k, e in samples], prior)
        )
        rng = np.random.default_rng(0)
        for i in range(steps):
            key, e = samples[rng.integers(len(samples))]
            lr = (
                0.001
                * min(1.0, (i + 1) / 100)
                * (0.05 + 0.95 * (0.5 + 0.5 * np.cos(np.pi * i / steps)))
            )
            solver.update(o.convert(cache[key]), o.array(e["X"]), lr)
        w = dict(solver.unravel(solver.ema), offset=solver.offset)
        for r in validation:
            b = cache[r["key"]]
            out = forward(o, w, o.convert(b), prior)
            o.finite(out)
            x = o.numpy(out["X"])
            answers.append(summarize(task, r, dict(b, weld=np.zeros_like(b["active"])), x, None))
        print(task, fold, "complete", flush=True)
    for row in answers:
        row.pop("weld")
    summary = {
        k: pooled(
            [
                q
                for q in answers
                if k == ("val" if q["fold"] == -1 else "short" if q["n"] <= 85 else "medium")
            ]
        )
        for k in ("short", "medium", "val")
    }
    return dict(full=dict(rows=answers, summary=summary))


def run(name, steps):
    o = setup("metal")
    results = {}
    for task in ("R1", "Scratch"):
        results[task] = matched(o, task, steps)
        gc.collect()
        o.xp.clear_cache()
    record(name, dict(steps=steps, tasks=results, method="Sigma-Net", grid="matched control"))


if __name__ == "__main__":
    begin()
    run(sys.argv[1], int(sys.argv[2]))
