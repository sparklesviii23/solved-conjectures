# (c) 2026 Vlad-Andrei Pomirleanu
"""Stratified assignment by observed digest. A distinct input is the sampling unit."""

from collections import defaultdict
from inputs import dataset, signature
import numpy as np
from scipy.spatial.distance import cdist


def grouped(task, split="train"):
    if split not in ("train", "val"):
        raise ValueError("Development split")
    group = defaultdict(list)
    for e in dataset(task)[split]:
        group[signature(e, task)].append(e)
    assigned = {}
    for small in (True, False):
        keys = sorted(k for k, items in group.items() if (len(items[0]["X"]) <= 85) == small)
        rng = np.random.default_rng(413 if small else 421)
        for i, k in enumerate(rng.permutation(keys)):
            assigned[str(k)] = i % 5 if split == "train" else -1
    return [
        dict(
            key=k,
            fold=assigned[k],
            entries=items,
            n=len(items[0]["X"]),
            side="short" if len(items[0]["X"]) <= 85 else "medium",
        )
        for k, items in sorted(group.items())
    ]


def truth(items):
    return np.logical_or.reduce([np.triu(cdist(e["X"], e["X"]) < 8.0, 12) for e in items])


def split_rows(rows, test):
    train = [r for r in rows if r["fold"] not in (test, -1)]
    check = [r for r in rows if r["fold"] == test]
    if set(r["key"] for r in train) & set(r["key"] for r in check):
        raise ValueError("Overlapping folds")
    return train, check
