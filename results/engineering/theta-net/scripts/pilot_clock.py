# (c) 2026 Vlad-Andrei Pomirleanu
"""Synchronized validation pilot under the same training clock as A."""

from pilots import begin, record, fingerprint
from pilot_a import evaluate
from inputs import dataset
from omega.runtime import setup, info, memory
from theta.model import prepare
from theta.training import Solver
from theta.config import Config
from theta.loss import calibration
from dataclasses import asdict, replace
import numpy as np
from pathlib import Path
from seal import save_weights
from protect import digest
import sys, time


def run(name, seconds, seed=0):
    cfg = Config()
    source = fingerprint()
    o = setup("metal")
    tr, va = (lambda d: (d["train"], d["val"]))(dataset("A"))
    blocks = [prepare(e, cfg=cfg) for e in tr]
    val = [o.convert(prepare(e, cfg=cfg)) for e in va]
    bias = calibration(tr)["logit"]
    solver = Solver(o, bias, seed, cfg)
    rng = np.random.default_rng(seed)
    budget = int(seconds * 1.0e9)
    total = last = 0
    trace = []
    steps = []
    scores = []
    best_value = -1.0
    while total < budget:
        i = int(rng.integers(len(tr)))
        lr = (
            0.001
            * min(1, (len(steps) + 1) / 100)
            * (0.05 + 0.95 * (0.5 + 0.5 * np.cos(np.pi * total / budget)))
        )
        t = time.perf_counter_ns()
        value = solver.update(o.convert(blocks[i]), o.array(tr[i]["X"]), lr)
        o.sync(value)
        dt = time.perf_counter_ns() - t
        total += dt
        steps.append([i, dt])
        if total - last >= min(budget // 3, 90 * 10**9) or total >= budget:
            last = total
            w = solver.unravel(solver.ema)
            row = evaluate(o, cfg, va, val, w, bias)
            trace.append(
                dict(step=len(steps), seconds=total * 1.0e-9, loss=float(value.item()), **row)
            )
            if row["agreement"] > best_value:
                best_value = row["agreement"]
                at = len(steps)
                best = w
            print(name, trace[-1], flush=True)
    file = Path(".cache") / (name + ".npz")
    save_weights(file, {k: o.numpy(v) for k, v in best.items()})
    for t in (0.0, 0.16, cfg.tether, 0.33):
        for a in (0.0, 0.015, cfg.alpha, 0.12):
            alt = replace(cfg, alpha=a, tether=t)
            row = evaluate(o, alt, va, val, best, bias)
            scores.append(dict(tether=t, alpha=a, **row))
    record(
        name,
        dict(
            steps=steps,
            config=asdict(cfg),
            trace=trace,
            selected=at,
            budget_ns=budget,
            training_ns=total,
            seed=seed,
            peak_bytes=int(memory(o)),
            control=digest(file),
            device=info(o),
            start_source=source,
            grid=scores,
        ),
    )
    print("Selected", next(r for r in trace if r["step"] == at))


if __name__ == "__main__":
    begin()
    run(sys.argv[1], int(sys.argv[2]))
