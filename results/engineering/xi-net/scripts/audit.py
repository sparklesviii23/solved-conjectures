# (c) 2026 Vlad-Andrei Pomirleanu
"""Stratified training diagnostics and repeated-input null controls."""

import math
from collections import Counter
import numpy as np
from omega.runtime import load
from omega.scoring import dmat
from xi.observations import reliability
from verify_xi import require


def training():
    data = load("R1")["train"]
    c = Counter()
    for e in data:
        d = dmat(e["X"])
        links = e["chords"]
        deg = np.bincount(links.ravel(), minlength=len(d))
        a, b = np.where(np.triu(d < 8, 12))
        c["positive"] += len(a)
        c["touch"] += int((deg[a] + deg[b] >= 1).sum())
        weights = reliability(e["feats"], links)
        require(len(weights) == len(links))
        for (i, j), w in weights.items():
            neighbor = any(
                (k, l) in weights and k < l and len({i, j, k, l}) == 4
                for k in (i - 1, i + 1)
                for l in (j - 1, j + 1)
            )
            require((w > 0.5) == (neighbor or j - i == 1))
            c["chords"] += 1
            c["distant"] += int(d[i, j] > 20)
            c["isolated"] += int(not neighbor)
            c["both"] += int(d[i, j] > 20 and not neighbor)
            c["trusted"] += int(w > 0.5)
            c["trusted_distant"] += int(w > 0.5 and d[i, j] > 20)
    return dict(c, entries=len(data))


def common_calls(rows, samples):
    # All references with one observed input share the same predicted set.
    z = dmat(np.asarray(rows[0]["coordinates"]))
    calls = np.triu(z < 8, 12)
    truth = np.logical_or.reduce([np.triu(dmat(e["X"]) < 8, 12) for e in samples])
    c = int(calls.sum())
    m = int(truth.sum())
    L = rows[0]["eligible"]
    h = int((calls & truth).sum())
    require(
        all(
            r["coordinates"] == rows[0]["coordinates"] and r["called"] == c and r["eligible"] == L
            for r in rows
        )
    )
    return dict(
        unique_eligible=L,
        unique_calls=c,
        unique_hits=h,
        unique_pairs=m,
        shared_none=math.prod((L - c - i) / (L - i) for i in range(m)) if m + c <= L else 0.0,
        uniform_unique_hits=m * c / L,
    )


def diagnostics():
    from pathlib import Path
    from measurements import verify_rows
    from verify_xi import read

    preflight = []
    for p in sorted(Path("results").glob("preflight-*/*.json")):
        q = read(p)
        if "status" not in q:
            continue
        row = dict(phase=p.parent.name, part=q["key"], status=q["status"])
        if p.stem == "capture" and q["status"] == "complete":
            row["clocks"] = [
                dict(
                    n=r["n"],
                    eager=float(np.median(r["eager_ns"]) * 1.0e-6),
                    replay=float(np.median(r["graph_ns"]) * 1.0e-6),
                )
                for r in q["payload"]["rows"]
            ]
        preflight.append(row)
    variants = {}
    for root in sorted(Path("results/dev").iterdir()):
        if not root.is_dir():
            continue
        trials = []
        high = []
        for path in sorted(root.glob("*.json")):
            if path.name.startswith(("initial_", "fitted_")):
                trials.extend(read(path).values())
            elif path.name.startswith("duality_"):
                for entry in read(path).values():
                    for arm in ("padding", "duality"):
                        if arm in entry:
                            high.append(max(entry[arm].values()))
        if trials:
            variants[root.name] = dict(
                cases=len(trials),
                failed=sum(not q["pass_strict"] for q in trials),
                mismatch=sum(1 for q in trials if not all(q["repeat"])),
                output=max(max(q["outputs"].values()) for q in trials),
                gradient=max(max(q["gradients"].values()) for q in trials),
                absolute=max(high, default=None),
            )
    val = []
    for p in sorted(Path("results/dev").glob("val*/*.json")):
        q = read(p)
        require(q["split"] == "val" and q["lock_sha256"] is None)
        v = verify_rows(q["task"], q["rows"], load(q["task"])["val"])
        val.append(
            dict(
                version=p.parent.name, task=q["task"], updates=q["steps"], seconds=q["budget"], **v
            )
        )
    return dict(preflight=preflight, variants=variants, validation=val)


def frozen_splits():
    import pickle, hashlib
    from pathlib import Path
    from itertools import combinations
    from protect import digest
    from verify_xi import read
    from pool import aligner

    out = {}
    for task in ("A", "D", "R1", "R2"):
        data = load(task)
        require(set(data) == {"train", "val", "test"})
        if task in ("A", "D"):
            result = {}
            for part in ("train", "val", "test"):
                rows = data[part]
                result[part] = dict(
                    count=len(rows),
                    sha256=hashlib.sha256(pickle.dumps(rows, protocol=4)).hexdigest(),
                )
            require(result == read("protocol/design.json")["splits"][task])
        else:
            cfg = read("protocol/public.json")
            prefix = "pdb_rna" if task == "R1" else "mol3d"
            src = Path("base/protocol") / (prefix + "_splits.json")
            entry = cfg["splits"][task]
            require(digest(src) == entry["sha256"])
            meta = read(src)
            for name, pool in data.items():
                require([e["id"] for e in pool] == [v["id"] for v in meta[name]])
                orders = [len(v["X"]) for v in pool]
                require(
                    len(pool) == entry["counts"][name]
                    and [min(orders), max(orders)] == entry["sizes"][name]
                )
            result = {}
            for a, b in combinations(("train", "val", "test"), 2):
                fields = ("id", "seq") if task == "R1" else ("id", "scaffold", "smiles")
                for k in fields:
                    require({r[k] for r in meta[a]}.isdisjoint(r[k] for r in meta[b]))
                row = dict(overlap=0, keys=list(fields))
                if task == "R1":
                    top = (-1.0,)
                    for left in meta[a]:
                        for right in meta[b]:
                            first, last = sorted((left, right), key=lambda q: q["id"], reverse=True)
                            alignment = aligner.align(first["seq"], last["seq"])[0]
                            m, N = int(alignment.counts().identities), int(alignment.length)
                            require(5 * m <= 2 * N)
                            top = max(top, (m / N, first["id"], last["id"], m, N))
                    row.update(maximum=top[0], witness=list(top[1:]))
                result[a + "_" + b] = row
            if task == "R1":
                require(max(v["maximum"] for v in result.values()) == cfg["identity_max"])
        out[task] = result
    return out
