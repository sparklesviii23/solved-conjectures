# (c) 2026 Vlad-Andrei Pomirleanu
"""Validation of the spectral blend and screened elastic tether on A."""

from pilots import begin, record
from inputs import dataset
from dataclasses import replace, asdict
from pathlib import Path
import numpy as np
from omega.runtime import setup
from theta.model import prepare, forward
from theta.config import Config
from theta.training import Solver
from theta.loss import calibration
from omega.scoring import score
from seal import save_weights
import time, sys


def evaluate(o, cfg, examples, blocks, w, bias):
    vals = []
    for e, b in zip(examples, blocks, strict=True):
        x = o.numpy(forward(o, w, b, bias, cfg=cfg)["X"])
        vals.append(score("A", x, e))
    return {k: float(np.mean([v[k] for v in vals])) for k in ("rmsd", "agreement")}


def run(name, alpha, tether, steps, seed=0):
    cfg = replace(Config(), alpha=alpha, tether=tether)
    o = setup("metal")
    data = dataset("A")
    tr = data["train"]
    val = data["val"]
    bias = calibration(tr)["logit"]
    solver = Solver(o, bias, seed, cfg)
    blocks = [prepare(e, cfg=cfg) for e in tr]
    test = [o.convert(prepare(e, cfg=cfg)) for e in val]
    rng = np.random.default_rng(seed)
    trace = []
    high = -1.0
    begin_ns = time.perf_counter_ns()
    for i in range(steps + 1):
        if i and i % max(1, steps // 4) and i != steps:
            pass
        else:
            w = solver.unravel(solver.ema)
            rec = evaluate(o, cfg, val, test, w, bias)
            trace.append(dict(step=i, **rec))
            if rec["agreement"] > high:
                high = rec["agreement"]
                best = w
                at = i
            print(name, trace[-1], flush=True)
        if i == steps:
            break
        j = int(rng.integers(len(tr)))
        lr = 0.001 * min(1, (i + 1) / 100) * (0.05 + 0.95 * (0.5 + 0.5 * np.cos(np.pi * i / steps)))
        solver.update(o.convert(blocks[j]), o.array(tr[j]["X"]), lr)
    file = Path(".cache") / (name + ".npz")
    save_weights(file, {k: o.numpy(v) for k, v in best.items()})
    elapsed = (time.perf_counter_ns() - begin_ns) * 1.0e-9
    table = []
    for t in (0.12, 0.24, 0.33, 0.5):
        for a in (0.0, 0.015, 0.045, 0.075, 0.15, 0.3):
            alt = replace(cfg, alpha=a, tether=t)
            rec = evaluate(o, alt, val, test, best, bias)
            table.append(dict(tether=t, alpha=a, **rec))
    record(
        name,
        dict(
            steps=steps,
            config=asdict(cfg),
            trace=trace,
            selected=at,
            seed=seed,
            seconds=elapsed,
            grid=table,
        ),
    )
    print("best agreement", max(table, key=lambda z: z["agreement"]))
    print("best RMSD", min(table, key=lambda z: z["rmsd"]))


if __name__ == "__main__":
    begin()
    run(sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]))
