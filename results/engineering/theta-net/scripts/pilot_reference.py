# (c) 2026 Vlad-Andrei Pomirleanu
"""Restore the preceding chain states on permitted records. No reference fit is performed."""

from pilots import begin, record
from grouping import grouped, truth
from inputs import dataset
from protect import base, digest
from omega.runtime import setup
from evaluation import control, score_one
from pilot_chains import pooled
from sigma.model import prepare, forward
from sigma.loss import calibration
from scipy.spatial.distance import cdist
import numpy as np


def run():
    o = setup("metal")
    prior = base / "sigma-net"
    table = dict(
        line.split("  ", 1)[::-1] for line in (prior / "RELEASE.sha256").read_text().splitlines()
    )
    tasks = {}
    for task in ("R1", "Scratch"):
        groups = grouped(task) + grouped(task, "val")
        b = {r["key"]: o.convert(prepare(r["entries"][0], task)) for r in groups}
        bias = calibration(dataset(task)["train"])["logit"]
        out = []
        for seed in range(3):
            key = f"results/locked/{task}_Sigma-Net_{seed}/weights.npz"
            if digest(prior / key) != table[key]:
                raise ValueError("Reference")
            w = o.convert(dict(np.load(prior / key)))
            for r in groups:
                x = o.numpy(forward(o, w, b[r["key"]], bias)["X"])
                pairs = control(np.triu(cdist(x, x) < 8.0, 12), truth(r["entries"]))
                vals = [score_one(task, x, e) for e in r["entries"]]
                metrics = {
                    k: float(np.mean([v[k] for v in vals]))
                    for k in ("rmsd", "agreement", "reflected", "bond", "overlap", "mae")
                }
                out.append(
                    dict(
                        seed=seed,
                        key=r["key"],
                        fold=r["fold"],
                        n=r["n"],
                        entries=len(vals),
                        **metrics,
                        **pairs,
                    )
                )
        summaries = {
            k: pooled(
                [
                    q
                    for q in out
                    if k == ("val" if q["fold"] == -1 else "short" if q["n"] <= 85 else "medium")
                ]
            )
            for k in ("short", "medium", "val")
        }
        print(
            task,
            [
                (k, m["hits"], m["calls"], m["rmsd"], m["reflected"])
                for k, m in summaries.items()
                if m
            ],
            flush=True,
        )
        tasks[task] = dict(rows=out, summary=summaries)
    record(
        "chain_reference",
        dict(
            method="Sigma-Net",
            tasks=tasks,
            interpretation="Training values are in sample. Validation entries also determined checkpoint selection.",
        ),
    )


if __name__ == "__main__":
    begin()
    run()
