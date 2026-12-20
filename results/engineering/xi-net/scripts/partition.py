# (c) 2026 Vlad-Andrei Pomirleanu
"""Stratified assignment with exact conflict constraints."""

import json
import numpy as np
from itertools import combinations
from pool import read, ratio
from protect import digest
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import coo_matrix
from itertools import product
from pathlib import Path


def split(d):
    S = d["sequences"]
    ids = [
        i
        for i, s in enumerate(S)
        if set(s) <= set("ACGU")
        and any(x["complete"] and x["seq"] == s for x in d["entries"].values())
    ]
    assert len(d["eligible"]) < 20
    b = [40, *map(int, np.quantile([len(S[i]) for i in ids], [0.25, 0.5, 0.75])), 301]
    edges = [(ids.index(i), ids.index(j)) for i, j, *_ in d["conflicts"] if i in ids and j in ids]
    n = len(ids)
    rows = []

    def add(cols, lo, hi):
        rows.append((cols, lo, hi))

    for i in range(n):
        add([3 * i + k for k in range(3)], 0, 1)
    for i, j in edges:
        for k in range(3):
            add([3 * i + k] + [3 * j + h for h in range(3) if h != k], 0, 1)
            add([3 * j + k] + [3 * i + h for h in range(3) if h != k], 0, 1)
    for k, target in enumerate((24, 6, 20)):
        add([3 * i + k for i in range(n)], target, [n, 16, 24][k])
    for lo, hi in zip(b, b[1:]):
        for k in range(3):
            add(
                [3 * i + k for i, j in enumerate(ids) if lo <= len(S[j]) < hi],
                [2, 1, 3][k],
                [n, 6, 9][k],
            )
    old = set(d["old"].values())
    costs = np.tile([-1.0, -0.8, -1.05], n)
    for i, j in enumerate(ids):
        if S[j] not in old:
            costs[3 * i + 2] -= 4
    ix, jx = zip(*[(i, j) for i, (cols, _, _) in enumerate(rows) for j in cols])
    mat = coo_matrix((np.ones(len(ix)), (ix, jx)), shape=(len(rows), 3 * n))
    con = LinearConstraint(mat, [r[1] for r in rows], [r[2] for r in rows])
    sol = milp(
        costs, integrality=1, bounds=Bounds(0, 1), constraints=con, options=dict(time_limit=380)
    )
    print(sol.message, flush=True)
    if sol.x is None:
        raise ValueError("No assignment")
    groups = {
        k: {
            i: v["seq"]
            for i, v in sorted(d["entries"].items())
            if v["complete"] and v["seq"] in {S[ids[t]] for t in range(n) if sol.x[3 * t + h] > 0.5}
        }
        for h, k in enumerate(("train", "val", "test"))
    }
    return dict(
        groups=groups,
        edges=b,
        novel_count=len(d["eligible"]),
        mode="scratch",
        survey=digest(Path("results/pool.json")),
    )


def check(doc, d, deep=False):
    assert doc["survey"] == digest(Path("results/pool.json"))
    S = d["sequences"]
    assert doc["mode"] == "scratch" and doc["novel_count"] == len(d["eligible"]) < 20
    prev = set(d["old"].values())
    resolved = [
        len(s)
        for s in S
        if set(s) <= set("ACGU")
        and any(v["complete"] and v["seq"] == s for v in d["entries"].values())
    ]
    assert doc["edges"] == [40, *map(int, np.quantile(resolved, [0.25, 0.5, 0.75])), 301]
    census = {}
    conflicts = {(i, j) for i, j, m, n in d["conflicts"] if 5 * m > 2 * n}
    for i, s in enumerate(S):
        if s in prev:
            continue
        w = next(
            (k for k, t in enumerate(S) if t in prev and (max(i, k), min(i, k)) in conflicts), None
        )
        if w is not None:
            census[i] = w
    assert {i for i, s in enumerate(S) if s not in prev and i not in census} == set(d["eligible"])
    groups = doc["groups"]
    assert set(groups) == {"train", "val", "test"}
    result = {}
    for k, rows in groups.items():
        seq = set(rows.values())
        assert rows == {
            key: r["seq"] for key, r in d["entries"].items() if r["complete"] and r["seq"] in seq
        }
        hist = [sum(a <= len(s) < b for s in seq) for a, b in zip(doc["edges"], doc["edges"][1:])]
        assert min(hist) > 0
        result[k] = dict(
            entries=len(rows), sequences=len(seq), histogram=hist, old_sequences=len(seq & prev)
        )
    assert result["test"]["sequences"] >= 20
    for a, b in combinations(("train", "val", "test"), 2):
        pairs = list(product(set(groups[a].values()), set(groups[b].values())))
        assert not set(groups[a].values()) & set(groups[b].values())
        for s, t in pairs:
            i, j = sorted((S.index(s), S.index(t)))
            assert (j, i) not in conflicts
        if deep:
            result[a + "_" + b] = max(m / n for m, n in (ratio(s, t) for s, t in pairs))
            assert result[a + "_" + b] <= 0.4
    return dict(groups=result, conflict_witnesses=census)


if __name__ == "__main__":
    d = read("results/pool.json")
    doc = split(d)
    checked = check(doc, d, True)
    print(checked["groups"])
    Path("protocol/scratch.json").write_text(json.dumps(doc, indent=2, sort_keys=True))
    Path("results/partition.json").write_text(json.dumps(checked, indent=2))
