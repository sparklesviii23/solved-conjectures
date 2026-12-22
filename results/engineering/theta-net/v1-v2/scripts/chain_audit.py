# (c) 2026 Vlad-Andrei Pomirleanu
"""Contact geometry, route modes and grouped offset calibration without fitting a trunk."""

import sys, gc, time
import numpy as np
from pilots import begin, record
from grouping import grouped, truth, split_rows
from theta.holonomy import propose, OFFSETS, shift2
from theta.config import Config
from theta.teichmuller import junctions, weld
from theta.ensemble import modes
from theta.partition import inside


def information(values, hit):
    # The statistic uses equiprobable bins of an unlabeled product norm.
    edges = np.unique(np.quantile(values, np.arange(1, 10) / 10.0))
    bins = np.searchsorted(edges, values)
    table = np.bincount(2 * bins + hit.astype(int), minlength=2 * (len(edges) + 1)).reshape(-1, 2)
    p = table / table.sum()
    q = p.sum(0, keepdims=True) * p.sum(1, keepdims=True)
    mask = p > 0
    return float((p[mask] * np.log2(p[mask] / q[mask])).sum())


def describe(r, cfg):
    items = r["entries"]
    e = items[0]
    x = e["feats"][:, :4].argmax(1)
    v = propose(x, cfg)
    n = len(x)
    i, j = np.triu_indices(n, 12)
    hit = truth(items)
    actual = hit[i, j]
    if len(i) == 0:
        raise ValueError("No pairs")
    factors = modes(v)
    m = factors.transpose(0, 2, 1).reshape(4 * n, 64)
    gram = (m @ m.T).reshape(n, 4, n, 4).transpose(0, 2, 1, 3)
    feature = np.linalg.norm(gram[i, j], axis=(1, 2))
    rank = int(np.linalg.matrix_rank(m))
    base = np.array([(np.linalg.matrix_rank(factors.reshape(n, -1)))])
    diff = abs(gram[:, :, 0, 0] - gram[:, :, 1, 1] - v.mass).max()
    bond = np.concatenate(
        [np.linalg.norm(np.diff(a["X"].astype(float), axis=0), axis=1) for a in items]
    )
    rung = v.part.pairs
    d = np.concatenate(
        [np.linalg.norm(a["X"][rung[:, 0]] - a["X"][rung[:, 1]], axis=1) for a in items]
    )
    repeated = hit | hit.T
    shared = repeated.sum(1) >= 2
    g = v.graph
    free = g.body < 0
    same = g.face[:, None] == g.face[None, :]
    core = (
        same
        & free[:, None]
        & free[None, :]
        & g.branch[g.face][:, None]
        & (g.arc[:, None] != g.arc[None, :])
    )
    parent = g.parent[g.face]
    sibling = (
        (~same)
        & free[:, None]
        & free[None, :]
        & (parent[:, None] == parent[None, :])
        & (parent[:, None] >= 0)
    )
    groove = (~same) & (free[:, None] ^ free[None, :])
    banned = ~(core | sibling | groove)
    z = dict(
        key=r["key"],
        fold=r["fold"],
        n=n,
        side=r["side"],
        entries=len(items),
        pairs=len(i),
        hits=int(actual.sum()),
        rank=rank,
        row_rank=int(base[0]),
        mass_error=float(diff),
        old_ban=int((hit & banned).sum()),
        shared=int((hit & (shared[:, None] | shared[None, :])).sum()),
        sectors=np.bincount(v.kind[hit], minlength=5).tolist(),
        lam=len(v.geometry.edges),
        rung_hits=int((d < 8.0).sum()),
        rungs=len(d),
        duplex_hits=int((v.duplex & hit).sum()),
        duplex_pairs=int(np.triu(v.duplex, 12).sum()),
    )
    seam = {}
    for minimum in (2, 3, 4):
        for gap in (1, 2, 3):
            edges, _ = weld(g.stacks, junctions(g, gap, minimum, minimum))
            seam[str(minimum) + "/" + str(gap)] = [
                len(edges),
                sum(int(hit[a.opposite]) for a in edges),
            ]
    z["seams"] = seam
    shifts = []
    for a, b in OFFSETS:
        s = shift2(v.raw, a, b)
        shifts.append((0.5 * (s + s.T))[i, j])
    return dict(
        **r,
        z=z,
        hit=actual,
        features=feature,
        raw=v.raw[i, j],
        X=np.stack(shifts, 1),
        bond=bond,
        rung=d,
        symbols=x,
        v=v,
    )


def select_weights(train):
    # Shrink per-input enrichment contrasts towards the uniform six-point kernel.
    a = []
    for z in train:
        y = z["hit"]
        if y.any():
            u = z["X"]
            a.append((u[y].mean(0) - u.mean(0)) / (0.05 + u.std(0)))
    z = np.mean(a, 0) if a else np.zeros(6)
    return (np.exp(np.clip(1.5 * z, -1.2, 1.2))).tolist()


def fit(rows):
    out = []
    for fold in range(-1, 5):
        tr, t = split_rows(rows, fold)
        weights = select_weights(tr)
        groups = []
        for row in t:
            y = row["hit"]
            design = row["X"]

            def hits(q):
                pick = np.argsort(-q, kind="stable")[: min(12, len(q))]
                return int(y[pick].sum())

            groups.append(
                dict(
                    key=row["key"],
                    side=row["side"],
                    n=row["n"],
                    positives=int(y.sum()),
                    uniform=float(12 * y.mean()),
                    center=hits(row["raw"]),
                    flat=hits(design.mean(1)),
                    shifted=hits(design @ weights),
                )
            )
        out.append(dict(fold=fold, train=len(tr), weights=weights, rows=groups))
    return out


def statistics(data):
    v = [z["z"] for z in data]
    if not v:
        return {}
    combine = lambda k: np.concatenate([e[k] for e in data])
    u = combine("features")
    hit = combine("hit")
    bond = combine("bond")
    rung = combine("rung")
    rng = np.random.default_rng(114)
    mi = information(u, hit)
    null = [
        information(u, np.concatenate([rng.permutation(z["hit"]) for z in data])) for _ in range(32)
    ]
    ans = dict(
        inputs=len(v),
        entries=sum(k["entries"] for k in v),
        sizes=[min(k["n"] for k in v), max(k["n"] for k in v)],
        mi=mi,
        permuted_mi=np.mean(null).item(),
        min_rank=min((z["rank"] for z in v if z["n"] >= 64), default=None),
        min_row_rank=min((z["row_rank"] for z in v if z["n"] >= 64), default=None),
        bond_median=float(np.median(bond)),
        rung_median=float(np.median(rung)) if len(rung) else None,
    )
    for k in (
        "pairs",
        "hits",
        "shared",
        "old_ban",
        "rungs",
        "rung_hits",
        "duplex_pairs",
        "duplex_hits",
        "lam",
    ):
        ans[k] = sum(z[k] for z in v)
    ans["sectors"] = np.sum([z["sectors"] for z in v], 0).tolist()
    ans["seams"] = {k: np.sum([z["seams"][k] for z in v], 0).tolist() for k in v[0]["seams"]}
    return ans


def latency(rows, reps=9):
    items = []
    was = gc.isenabled()
    gc.disable()
    try:
        for r in rows:
            x = r["symbols"]
            v = r["v"]
            row = dict(key=r["key"], n=len(x))
            for k, call in [("partition", lambda: inside(x)), ("modes", lambda: modes(v))]:
                call()
                values = []
                for _ in range(reps):
                    t = time.perf_counter_ns()
                    call()
                    values.append(time.perf_counter_ns() - t)
                row[k] = values
            items.append(row)
    finally:
        if was:
            gc.enable()
    return items


def run(key):
    cfg = Config()
    full = {}
    for task in ("R1", "Scratch"):
        rows = [describe(r, cfg) for part in ("train", "val") for r in grouped(task, part)]
        report = {"groups": [r["z"] for r in rows], "folds": fit(rows), "latency": latency(rows)}
        for part in ("short", "medium", "val"):
            take = [
                r
                for r in rows
                if (r["fold"] == -1 if part == "val" else r["fold"] >= 0 and r["side"] == part)
            ]
            a = statistics(take)
            report[part] = a
            print(
                task,
                part,
                {
                    k: a.get(k)
                    for k in (
                        "inputs",
                        "hits",
                        "sectors",
                        "min_rank",
                        "min_row_rank",
                        "mi",
                        "seams",
                    )
                },
                flush=True,
            )
        full[task] = report
    record(key, dict(tables=full))


if __name__ == "__main__":
    begin()
    run(sys.argv[1])
