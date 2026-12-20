# (c) 2026 Vlad-Andrei Pomirleanu
"""Pre-lock, zero-weight counts on the two development partitions."""

import math, time, gc
import numpy as np
from pathlib import Path
from inputs import dataset, serialize, signature, AUTHOR
from sigma.ribbon import propose, genus_with_incidence, raw_matching
from sigma.partition import inside
from omega.scoring import dmat


def inspect(timing=True):
    out = {}
    for split, data in dataset("R1").items():
        rows = []
        for e in data:
            x = e["feats"][:, :4].argmax(1)
            n = len(x)
            v = propose(x)
            a, b = e["chords"].T
            raw = raw_matching(x)
            if not np.all(raw[a] == b) or int((raw >= 0).sum()) != 2 * len(a):
                raise ValueError("Control correspondence")
            if v.graph.genus:
                raise ValueError("Unexpected crossing")
            for i, j in v.selected:
                if genus_with_incidence(v.part.mates, i, j) != int(v.kind[i, j] != 1):
                    raise ValueError("Boundary mismatch")
            if timing:
                costs = []
                cpu_time = []
                for _ in range(13):
                    ct = time.thread_time_ns()
                    t = time.perf_counter_ns()
                    val = inside(e["feats"][:, :4].argmax(1))
                    pairs = val.pairs
                    costs.append(time.perf_counter_ns() - t)
                    cpu_time.append(time.thread_time_ns() - ct)
                    if not np.array_equal(pairs, v.part.pairs):
                        raise ValueError("Traceback")
            # Only the following scoring pass reads the training or validation labels.
            d = dmat(e["X"])
            y = np.triu(d < 8, 12)
            total = (n - 11) * (n - 12) // 2

            def table(ix):
                size = len(ix)
                h = int(y[tuple(ix.T)].sum())
                return dict(calls=size, hits=h, fp=size - h, uniform=size * int(y.sum()) / total)

            strata = {
                key: table(np.argwhere(np.triu(v.kind == k, 12)))
                for k, key in enumerate(["core", "sibling", "groove"], 1)
            }
            strata.update(
                union=table(v.active), top20=table(v.active[:20]), disjoint=table(v.selected)
            )

            def metric(i, j):
                return dict(
                    count=len(i),
                    distant=int((d[i, j] > 20.0).sum()),
                    near=int((d[i, j] < 8.0).sum()),
                )

            row = dict(
                key=signature(e, "R1"),
                n=n,
                true=int(y.sum()),
                eligible=total,
                faces=len(v.graph.boundary),
                stacks=len(v.graph.stacks),
                raw=metric(a, b),
                cooperative=metric(*v.part.pairs.T),
                strata=strata,
            )
            if timing:
                row.update(samples_ns=costs, thread_ns=cpu_time)
            rows.append(row)
        out[split] = rows
    return dict(author=AUTHOR, rows=out)


def aggregate(rows):
    v = {}
    for split, data in rows["rows"].items():
        positive = sum(r["true"] for r in data)
        eligible = sum(r["eligible"] for r in data)
        s = dict(
            n=len(data),
            distinct=len({r["key"] for r in data}),
            eligible=eligible,
            positives=positive,
            prevalence=positive / eligible,
        )
        for key in ("raw", "cooperative"):
            s[key] = {k: sum(r[key][k] for r in data) for k in ("count", "distant", "near")}
        for key in data[0]["strata"]:
            arr = [r["strata"][key] for r in data]
            c = sum(r["calls"] for r in arr)
            h = sum(r["hits"] for r in arr)
            u = math.fsum(r["uniform"] for r in arr)
            s[key] = dict(
                calls=c,
                hits=h,
                fp=c - h,
                precision=h / c if c else None,
                recall=h / positive,
                f1=2 * h / (c + positive),
                uniform=u,
                ratio=h / u if u else None,
                cases=sum(r["hits"] > 0 for r in arr),
            )
        if "samples_ns" in data[0]:
            a = np.array([r["samples_ns"] for r in data])
            if a.shape != (len(data), 13) or np.any(a <= 0):
                raise ValueError("Timing record")
            if "thread_ns" in data[0]:
                cpu = np.array([r["thread_ns"] for r in data])
                if cpu.shape != a.shape or np.min(cpu) < 0:
                    raise ValueError("Thread times")
                s["maximum_thread_ms"] = float(cpu.max() * 1.0e-6)
                s["thread_at_maximum_ms"] = float(cpu.reshape(-1)[a.argmax()] * 1.0e-6)
            med = np.median(a, 1) * 1.0e-6
            s.update(
                median_ms=float(np.median(med)),
                slowest_median_ms=float(np.max(med)),
                maximum_ms=float(np.max(a) * 1.0e-6),
            )
        v[split] = s
    return v


if __name__ == "__main__":
    gc.collect()
    gc.disable()
    try:
        row = inspect()
    finally:
        gc.enable()
    with Path("results/enrichment.json").open("x") as f:
        f.write(serialize(row))
    for key, v in aggregate(row).items():
        print(key, v["slowest_median_ms"], v["core"], v["raw"], v["cooperative"])
