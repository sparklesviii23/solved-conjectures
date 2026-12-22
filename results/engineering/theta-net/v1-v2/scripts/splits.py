# (c) 2026 Vlad-Andrei Pomirleanu
"""Reproduce the historic grouping, identity bound and label-free field construction."""

from itertools import combinations, product
from functools import lru_cache
import hashlib, pickle
from pathlib import Path
import numpy as np
from Bio.Align import PairwiseAligner
from protect import digest, XI, AUTHOR
from inputs import dataset, read, SETS, signature
from registered import derive
from register import CRITERIA

PARTS = ("train", "val", "test")
aligner = PairwiseAligner(
    mode="global", match_score=2, mismatch_score=-1, open_gap_score=-8, extend_gap_score=-1
)


def require(value):
    if not value:
        raise ValueError("Split certificate mismatch")


@lru_cache(maxsize=25000)
def alignment(s, t):
    row = aligner.align(s, t)[0]
    return int(row.counts().identities), int(row.length)


def identity(left, right, original=False):
    largest = (0.0, 0, 1)
    if original:
        pairs = [
            tuple(e["seq"] for e in sorted((a, b), key=lambda r: r["id"], reverse=True))
            for a, b in product(left, right)
        ]
    else:
        pairs = [tuple(sorted((a, b))) for a, b in product(set(left.values()), set(right.values()))]
    for s, t in sorted(set(pairs)):
        m, n = alignment(s, t)
        require(5 * m <= 2 * n)
        largest = max(largest, (m / n, m, n))
    return dict(maximum=largest[0], identical=largest[1], aligned=largest[2])


def archived(task):
    from seal import verify
    verify()
    p = Path("core/protocol") / ("pdb_rna_splits.json" if task == "R1" else "mol3d_splits.json")
    reg = read("protocol/public.json")["splits"][task]
    require(digest(p) == reg["sha256"])
    return read(p)


def crosscheck():
    src = XI / "results"
    old = archived("R1")
    spec = read("protocol/scratch.json")
    pool = read(src / "pool.json")
    cert = read(src / "partition.json")
    require(spec["survey"] == digest(src / "pool.json") and spec["mode"] == "scratch")
    previous = {str(e["id"]).upper(): e["seq"] for entries in old.values() for e in entries}
    require(previous == pool["old"])
    complete = {k: e["seq"] for k, e in pool["entries"].items() if e["complete"]}
    sequences = sorted(set(previous.values()) | set(complete.values()))
    require(sequences == pool["sequences"])
    all_missing = {i for i, s in enumerate(sequences) if s not in set(previous.values())}
    witnesses = {int(k): v for k, v in cert["conflict_witnesses"].items()}
    require(set(witnesses) == all_missing and not pool["eligible"] and spec["novel_count"] == 0)
    for i, j in witnesses.items():
        a, b = sorted((sequences[i], sequences[j]))
        m, n = alignment(a, b)
        require(sequences[j] in set(previous.values()) and 5 * m > 2 * n)
    counts = {}
    edges = spec["edges"]
    groups = spec["groups"]
    for name in PARTS:
        entries = groups[name]
        seq = set(entries.values())
        require(entries == {k: s for k, s in complete.items() if s in seq})
        hist = [sum(a <= len(s) < b for s in seq) for a, b in zip(edges, edges[1:])]
        require(min(hist) > 0)
        row = dict(
            entries=len(entries),
            sequences=len(seq),
            histogram=hist,
            old_sequences=len(seq & set(previous.values())),
        )
        require(row == cert["groups"][name])
        counts[name] = dict(
            row,
            overlap_by_partition={
                k: dict(
                    sequences=len(seq & {r["seq"] for r in old[k]}),
                    entries=len(set(entries) & {r["id"].upper() for r in old[k]}),
                )
                for k in PARTS
            },
        )
    for a, b in combinations(PARTS, 2):
        value = identity(groups[a], groups[b])
        name = a + "_" + b
        require(value["maximum"] == cert["groups"][name])
        counts[name] = value
    proof = dict(
        query_entries=len(pool["entries"]),
        complete=len(complete),
        historical_sequences=len(set(previous.values())),
        historical_entries=len(previous),
        union=len(sequences),
        conflicts=len(witnesses),
        unblocked=len(pool["eligible"]),
    )
    return dict(
        counts=counts, edges=edges, proof=proof, sha256=digest(Path("protocol/scratch.json"))
    )


def metadata():
    out = {"Scratch": crosscheck()}
    for task in ("R1", "R2"):
        data = archived(task)
        result = {}
        for a, b in combinations(PARTS, 2):
            keys = ("id", "seq") if task == "R1" else ("id", "scaffold", "smiles")
            for key in keys:
                require({e[key] for e in data[a]}.isdisjoint(e[key] for e in data[b]))
            row = dict(keys=list(keys), overlap=0)
            if task == "R1":
                row.update(identity(data[a], data[b], True))
            result[a + "_" + b] = row
        out[task] = result
    return dict(author=AUTHOR, archives=out)


def replay():
    from seal import verify
    verify()
    out = metadata()
    out["parts"] = {}
    for task in SETS:
        parts = dataset(task, include_test=True)
        detail = {}
        for name, rows in parts.items():
            n = [len(e["feats"]) for e in rows]
            entry = dict(
                count=len(rows),
                min=min(n),
                max=max(n),
                distinct=len({signature(e, task) for e in rows}),
            )
            if task in ("A", "D"):
                v = hashlib.sha256(pickle.dumps(rows, protocol=4)).hexdigest()
                require(
                    dict(count=len(rows), sha256=v)
                    == read("protocol/design.json")["splits"][task][name]
                )
                entry.update(sha256=v)
            else:
                if task == "Scratch":
                    ids = sorted(read("protocol/scratch.json")["groups"][name])
                else:
                    reg = read("protocol/public.json")["splits"][task]
                    require(
                        reg["counts"][name] == len(rows) and reg["sizes"][name] == [min(n), max(n)]
                    )
                    ids = [e["id"] for e in archived(task)[name]]
                require([e["id"] for e in rows] == ids)
                if task in ("R1", "Scratch"):
                    for e in rows:
                        alt = derive(e["feats"][:, :4])
                        require(all(np.array_equal(alt[k], e[k]) for k in alt))
                    entry["field_mismatch"] = 0
            detail[name] = entry
        out["parts"][task] = detail
    require(
        out["parts"]["R1"]["test"]["distinct"] == read(CRITERIA)["contacts"]["grouped_distinct"]
    )
    require(
        out["parts"]["Scratch"]["test"]["distinct"]
        == read(CRITERIA)["contacts"]["scratch_distinct"]
    )
    return out
