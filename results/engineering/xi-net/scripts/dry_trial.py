# (c) 2026 Vlad-Andrei Pomirleanu
"""Exercise the clock and validation on generated inputs only."""

import sys, json
import numpy as np
from omega.data import fixture
from trial import run


def synthetic(task, n, k):
    e = fixture(n, seed=k, task=task)
    e["N"] = n
    e["X"] = np.random.default_rng(k).normal(size=(n, 10 if task == "D" else 3)).astype("f")
    if task == "A":
        e.update(segs=[(2, 7), (14, 18)], contacts=[(0, 1)])
    return e


def dry_trial(engine, task, method):
    sizes = {"D": (64, 128), "A": (64, 128, 256), "R1": (48, 85, 160, 265), "R2": (20, 21, 24)}[
        task
    ]
    ex = [synthetic(task, n, i) for i, n in enumerate(sizes)]
    cut = len(ex) - 1 if task == "R1" else len(ex)
    data = {"train": ex[:cut], "val": ex[-3:]}
    v = run(
        engine,
        task,
        0,
        method=method,
        ablate=method == "Xi-Net" and task != "D",
        development=0.18,
        synthetic=data,
    )
    return {
        k: v[k]
        for k in (
            "params",
            "task",
            "steps",
            "wall_seconds",
            "peak_bytes",
            "model",
            "graph_count",
            "graph_replays",
            "validation",
        )
    }


if __name__ == "__main__":
    print(json.dumps(dry_trial(*sys.argv[1:]), allow_nan=False))
