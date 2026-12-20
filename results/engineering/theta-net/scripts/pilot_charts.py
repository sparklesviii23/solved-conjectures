# (c) 2026 Vlad-Andrei Pomirleanu
"""Two global charts per observation. Evaluate each once for a fixed fitted state."""

from itertools import product
from pathlib import Path
import numpy as np
from omega.runtime import setup
from theta.model import prepare, forward
from theta.config import Config
from theta.chirality import votes
from pilots import begin, record
from pilot_chains import pooled, model, summarize
from grouping import grouped, split_rows
import sys


def charts(o, w, b, prior, cfg, row, task):
    samples = []
    for sign in (1.0, -1.0):
        x = o.convert(dict(b, hand_score=100.0 * sign, hand_weight=1.0))
        out = forward(o, w, x, prior, cfg=cfg)
        o.finite(out)
        assert sign * float(out["polarity"].item()) > 0.0
        samples.append(summarize(task, row, b, o.numpy(out["X"]), None))
    weights = [float(t.item()) for t in votes(o, x, out["chi"], out["global_chi"])]
    return dict(
        key=row["key"],
        fold=row["fold"],
        n=row["n"],
        signs=samples,
        features=weights + [float(b["hand_score"])],
    )


def summary(samples, c):
    def choose(s):
        return s["signs"][int(np.dot(s["features"], c) < 0.0)]

    groups = {}
    for part in ("short", "medium", "val"):
        selected = [
            choose(s)
            for s in samples
            if part == ("val" if s["fold"] == -1 else "short" if s["n"] <= 85 else "medium")
        ]
        result = pooled(selected)
        groups[part] = {
            k: result[k]
            for k in (
                "hits",
                "calls",
                "rmsd",
                "agreement",
                "reflected",
                "precision",
                "recall",
                "uniform_hits",
                "f1",
            )
        }
    return groups


def evaluate(o, task, source, steps):
    cfg = Config()
    rows = grouped(task) + grouped(task, "val")
    samples = []
    for fold in (0, 1, 2, 3, 4, -1):
        train, val = split_rows(rows, fold)
        w, prior = model(o, task, train, fold, steps, cfg, None, Path(".cache") / source, True)
        for row in val:
            b = prepare(row["entries"][0], task, cfg)
            samples.append(charts(o, w, b, prior, cfg, row, task))
    # Evaluate sign votes in each chart. All positive weights preserve
    # monotonicity of the local, coarse and right-handed fit evidence.
    cells = []
    for angle, raw, hand in product(
        (0.04, 0.10, 0.15, 0.25, 0.4, 0.7), (0.0, 0.18, 0.5), (0.0, 0.03, 0.15, 0.5)
    ):
        c = [1.0, angle, raw, hand]
        cells.append(dict(coefficients=c, metrics=summary(samples, c)))
    return dict(observations=samples, grid=cells)


def main(key):
    o = setup("metal")
    results = {}
    for source, steps in (("chain_cv01", 320), ("chain_cv03", 800)):
        results[source] = {t: evaluate(o, t, source, steps) for t in ("R1", "Scratch")}
        print(source, "complete", flush=True)
    record(key, dict(by_state=results, operator="Two frozen proper fits per input"))


if __name__ == "__main__":
    begin()
    main(sys.argv[1])
