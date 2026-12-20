# (c) 2026 Vlad-Andrei Pomirleanu
"""Replay every synchronized update clock, coordinate score and reference row."""

import math, zipfile
from statistics import median
import numpy as np
from omega import guards
from inputs import AUTHOR, SETS, read, dataset, serialize, signature
from evaluation import score_one, class_summary, contact_table, group_by_input
from evidence import require
from plans import (
    schedule,
    CRITERIA,
    LINEAGE_FILE,
    SEEDS,
    SIGMA,
    OMEGA,
    METHODS,
    PUBLIC,
    ABLATIONS,
    ORDERS,
    PREFIX,
)
from protect import digest
from local_trial import selection
from sigma.conditioning import SIZE

PARAMS = {"Dense": 762049, "Pairmixer": 752779, OMEGA: 756998, SIGMA: 749184}


def positive(i):
    return type(i) is int and i > 0


def receipt(r, job, root, c, lower):
    t = r["receipt"]
    require(r["author"] == AUTHOR and t["job"] == job and r["lock"] == root, "Identity")
    require(
        t["host"] == "local"
        and t["deny_network"] is True
        and t["charge_usd"] == 0
        and t["blocked_events"] == 0,
        "Local policy",
    )
    require(
        positive(t["pid"])
        and positive(t["start_ns"])
        and positive(t["end_ns"])
        and lower <= t["start_ns"] < t["end_ns"],
        "Process order",
    )
    cache = c["scale_cache_bytes" if job.startswith("scale_") else "cache_bytes"]
    require(
        t["memory_limit"] == guards.LIMIT == c["active_bytes"]
        and t["cache_cap"] == cache <= guards.CACHE
        and t["watch_seconds"] == guards.WATCH
        and positive(t["rss_peak"])
        and t["rss_peak"] <= guards.LIMIT,
        "Memory policy",
    )
    info = r["info"]
    require(
        info["backend"] == "mlx"
        and info["device"] == c["device"]
        and info["precision"] == c["precision"]
        and info["host_threads"] == 2,
        "Device",
    )
    extra = SIZE if r["method"] == SIGMA and r.get("task") in ("R1", "Scratch") else 0
    require(
        r["params"] == PARAMS[r["method"]] + extra
        and c["params_range"][0] <= r["params"] <= c["params_range"][1]
    )
    return t["end_ns"]


def check_trace(r, key, c, ntrain, nval):
    task, name, seed = key.split("_")
    require((r["task"], r["seed"], r["method"]) == (task, int(seed), name), "Trainer")
    target = c["budgets"][task] * 10**9
    require(r["budget_ns"] == target and r["criterion"] == c["selection"][task], "Budget")
    steps = r["steps"]
    require(len(steps) == r["updates"] and len(steps) > 0 and positive(r["prep_ns"]), "Step count")
    require(all(type(idx) is int and positive(ns) for idx, ns in steps), "Invalid sample")
    index, elapsed = zip(*steps)
    require(
        np.array_equal(np.random.default_rng(int(seed)).integers(ntrain, size=len(steps)), index),
        "Sampler sequence",
    )
    total = sum(elapsed)
    require(
        total == r["training_ns"]
        and total - elapsed[-1] < target <= total
        and total + r["prep_ns"] <= r["receipt"]["end_ns"] - r["receipt"]["start_ns"],
        "Synchronized time",
    )
    require(
        r["step_mean_ms"] == total / len(steps) / 1.0e6 and 0 < r["peak_bytes"] <= guards.LIMIT,
        "Resources",
    )
    mark = min(c["max_interval"] * 10**9, target // c["minimum_marks"])
    elapsed_ns = last = 0
    expected = []
    for i, ns in enumerate(elapsed, 1):
        elapsed_ns += ns
        if elapsed_ns - last >= mark or elapsed_ns >= target:
            last = elapsed_ns
            expected.append((i, elapsed_ns))
    for (i, t), row in zip(expected, r["trace"], strict=True):
        require(
            (row["step"], row["train_ns"]) == (i, t) and len(row["values"]) == nval,
            "Validation cadence",
        )
        require(
            math.isfinite(row["loss"])
            and np.isfinite(row["values"]).all()
            and row["metric"] == float(np.mean(row["values"])),
            "Validation metric",
        )
    idx = selection(r["trace"], r["criterion"])
    require(r["best"] == idx and r["best_step"] == r["trace"][idx]["step"], "Checkpoint selection")


def check_weights(r, path):
    require(digest(path) == r["weights"], "Weights digest")
    with zipfile.ZipFile(path) as z:
        require(z.comment == AUTHOR.encode() and len(set(z.namelist())) == len(z.namelist()))
    with np.load(path, allow_pickle=False) as arrays:
        count = 0
        for a in arrays.values():
            require(a.dtype == np.float32 and np.isfinite(a).all(), "Parameter type")
            count += a.size
        require(count == r["params"], "Parameter count")


def auxiliary(aux, task, method, n, variant):
    sheet = method == SIGMA and task in ("D", "R1", "Scratch")
    if not sheet:
        require(aux == {})
        return
    energy = np.asarray(aux["energy"])
    require(
        energy.shape == (4,) and np.isfinite(energy).all() and aux["sheet"] == int(energy.argmin()),
        "Energy",
    )
    if task == "D":
        return
    pairs = aux["choices"]
    require(0 <= len(pairs) <= min(3, aux["shortlisted"]), "Contact count")
    require(
        len({i for pair in pairs for i in pair}) == 2 * len(pairs)
        and all(0 <= i < j < n and j - i >= 12 for i, j in pairs),
        "Contact support",
    )
    if variant in ("sheet_zero", "no_faces"):
        require(not pairs and aux["sheet"] == 0, "Inactive contact")
    if variant == "no_faces":
        require(aux["shortlisted"] == 0)


def verify_row(row, ex, task, method, variant):
    require(
        row["n"] == len(ex["feats"])
        and row["source"] == signature(ex, task)
        and positive(row["ns"]),
        "Input order",
    )
    scores = score_one(task, row["coordinates"], ex)
    require(row["scores"] == scores, "Coordinate score")
    auxiliary(row["aux"], task, method, row["n"], variant)
    return scores


def verify_table(view, examples, task, method, variant="full", group_count=None):
    rows = view["rows"]
    for row, e in zip(rows, examples, strict=True):
        verify_row(row, e, task, method, variant)
    require(view["mean"] == class_summary(rows), "Entry mean")
    if task in PUBLIC:
        require(view["contacts"] == contact_table([r["scores"] for r in rows]), "Contact table")
    if task in ("R1", "Scratch"):
        groups = group_by_input(task, rows, examples)
        require(
            groups == view["groups"] and contact_table(groups) == view["grouped"], "Grouped table"
        )
        if group_count is not None:
            require(len(groups) == group_count, "Unique inputs")


def certificate(rows, examples, locked):
    ranks = set()
    bounds = []
    margins = []
    for row, e in zip(rows, examples, strict=True):
        y = e["X"].astype(float)
        d = ((y[:, None] - y[None, :]) ** 2).sum(-1)
        s = np.linalg.svd(d, compute_uv=False)
        ranks.add(int((s > s[0] * 1.0e-9).sum()))
        floor = float(np.linalg.norm(s[5:]) / np.linalg.norm(s))
        bounds.append(floor)
        margins.append(row["scores"]["sq"] - floor)
    required = read("protocol/design.json")["thresholds"]["floors"]
    require(
        ranks == {required["rank_sq"]} and min(margins) >= -1.0e-10, "Squared-distance certificate"
    )
    if locked:
        require(abs(np.mean(bounds) - required["rigorous_sq_floor"]) < 1.0e-12)
    return dict(
        rank=next(iter(ranks)),
        floor=float(np.mean(bounds)),
        below_floor=sum(m < -1.0e-10 for m in margins),
        minimum_margin=min(margins),
    )


def geometry(view):
    stats = dict(view["mean"], latency_ms=float(np.mean([r["ns"] for r in view["rows"]])) * 1.0e-6)
    if "contacts" in view:
        stats["pairs_table"] = view["contacts"]
    if "grouped" in view:
        stats["distinct_table"] = view["grouped"]
    if "choices" in view["rows"][0]["aux"]:
        aux = [r["aux"] for r in view["rows"]]
        stats["sheets"] = [sum(a["sheet"] == i for a in aux) for i in range(4)]
        stats["eligible_choices"] = sum(len(a["choices"]) for a in aux)
        stats["activated"] = sum(min(len(a["choices"]), a["sheet"]) for a in aux)
    return stats


def summarize_trial(r, final):
    v = r["evaluation"]
    ns = np.array(r["steps"])[:, 1]
    result = dict(
        geometry(v),
        params=r["params"],
        steps=r["updates"],
        seconds=r["training_ns"] / 1.0e9,
        step_mean_ms=r["step_mean_ms"],
        step_p50_ms=float(np.median(ns)) / 1.0e6,
        step_p95_ms=float(np.percentile(ns, 95)) / 1.0e6,
        selection_step=r["best_step"],
        train_prep_s=r["prep_ns"] / 1.0e9,
        peak_mib=r["peak_bytes"] / 2**20,
        weights=r["weights"],
        selection_value=r["trace"][r["best"]]["metric"],
    )
    if r["task"] == "D":
        result.update(certificate(v["rows"], final, r["split"] == "test"))
    if "ablations" in r:
        result["ablations"] = {k: geometry(z) for k, z in r["ablations"].items()}
    return result


def verify_trial(r, key, c, data, folder, split="test"):
    task = r["task"]
    method = r["method"]
    require(r["split"] == split, "Evaluation split")
    check_trace(r, key, c, len(data["train"]), len(data["val"]))
    check_weights(r, folder / "weights.npz")
    needs = task in ("R1", "Scratch") and method == SIGMA
    require(
        set(r.get("ablations", {})) == (set(ABLATIONS) if needs else set()), "Ablation schedule"
    )
    if needs:
        for mode, view in r["ablations"].items():
            verify_table(view, data["val"], task, method, mode)
        vals = [row["scores"][r["criterion"]] for row in r["ablations"]["full"]["rows"]]
        require(vals == r["trace"][r["best"]]["values"], "Ablation checkpoint")
    count = c["contacts"]["grouped_distinct"] if task == "R1" and split == "test" else None
    verify_table(r["evaluation"], data[split], task, method, group_count=count)
    return summarize_trial(r, data[split])


def scale_row(r, job, c):
    require(
        r["method"] == SIGMA
        and r["n"] in ORDERS
        and job == "scale_" + str(r["n"])
        and r["seed"] == 0
        and r["status"] == "complete"
        and r["mode"] == "eager",
        "Scale identity",
    )
    require(
        r["repeats"] == c["checks_per_point"] and r["warmup"] == c["warmup"] and r["slots"] == 32,
        "Scale protocol",
    )
    out = {"status": r["status"], "slots": r["slots"]}
    total = 0
    for p in ("prep", "forward", "step"):
        times = r[p + "_ns"]
        warm = r[p + "_warm_ns"]
        require(
            len(times) == r["repeats"] and all(map(positive, times)) and positive(warm),
            "Repetition",
        )
        total += warm + sum(times)
        out[{"prep": "prep_ms", "forward": "ms", "step": "step_ms"}[p]] = median(times) / 1.0e6
        if p == "prep":
            continue
        samples = r[p + "_values"]
        peak = r[p + "_peak_bytes"]
        require(
            len(samples) == len(times) and all(math.isfinite(x) and x > 0 for x in samples),
            "Scale values",
        )
        if p == "forward":
            require(len(set(samples)) == 1, "Forward repeat")
        require(positive(peak) and peak <= guards.LIMIT, "Peak")
        out["peak_bytes" if p == "forward" else "step_peak_bytes"] = peak
    require(total <= r["receipt"]["end_ns"] - r["receipt"]["start_ns"], "Scale clock")
    return out


def log_text(r):
    lines = ["# " + AUTHOR]
    if "steps" in r:
        for mark in r["trace"]:
            lines.append(
                " ".join(
                    map(
                        str,
                        (
                            r["task"],
                            r["method"],
                            r["seed"],
                            mark["step"],
                            round(mark["train_ns"] / 1.0e9, 3),
                            round(mark["metric"], 7),
                        ),
                    )
                )
            )
    else:
        for name in ("forward", "step"):
            lines.append(
                " ".join(
                    map(
                        str,
                        (
                            r["n"],
                            name,
                            round(median(r[name + "_ns"]) / 1.0e6, 3),
                            r[name + "_peak_bytes"],
                        ),
                    )
                )
            )
    return "\n".join(lines) + "\n"


def slopes(grid, start):
    result = {}
    for model, series in grid.items():
        stats = {}
        for key in ("prep_ms", "ms", "peak_bytes", "step_ms", "step_peak_bytes"):
            points = sorted(
                (int(n), p[key]) for n, p in series.items() if int(n) >= start and p.get(key)
            )
            if len(points) < 3:
                continue
            u, v = np.log(np.asarray(points, dtype=float)).T
            slope = ((u - u.mean()) @ (v - v.mean())) / ((u - u.mean()) @ (u - u.mean()))
            stats[key] = {
                "slope": float(slope),
                "n": len(u),
                "min": points[0][0],
                "max": points[-1][0],
            }
        result[model] = stats
    return result


def pooled(entries, key):
    # Compute micro rates across the Cartesian product of seeds and entries.
    rows = [v[key] for v in entries.values()]
    counts = {
        k: sum(r[k] for r in rows)
        for k in ("hits", "pairs", "calls", "fp", "eligible", "cases", "with_hits")
    }
    counts.update({k: math.fsum(r[k] for r in rows) for k in ("uniform_hits", "uniform_any")})
    h, p, q, u = map(counts.get, ("hits", "pairs", "calls", "uniform_hits"))
    for name, num, denom, base in (
        ("precision", h, q, u),
        ("recall", h, p, u),
        ("f1", 2 * h, p + q, 2 * u),
    ):
        counts[name] = num / denom if denom else None
        counts["uniform_" + name] = base / denom if denom else None
    return counts


def pack(groups, grid):
    tables = {}
    for task in PUBLIC:
        g = groups["M4_" + task]
        tables[task] = {m: pooled(v, "pairs_table") for m, v in g.items()}
        if task != "R2":
            tables[task + "_grouped"] = {m: pooled(v, "distinct_table") for m, v in g.items()}
    abl = {}
    for task in ("R1", "Scratch"):
        seeds = groups["M4_" + task][SIGMA]
        abl[task] = {}
        for mode in ABLATIONS:
            vals = {k: v["ablations"][mode] for k, v in seeds.items()}
            abl[task][mode] = dict(
                seeds=vals,
                pooled=pooled(vals, "pairs_table"),
                sheets=np.sum([v["sheets"] for v in vals.values()], axis=0).tolist(),
            )
    return dict(
        groups=groups,
        grid=grid,
        slopes=slopes(grid, read(CRITERIA)["slope_min"]),
        contacts=tables,
        ablations=abl,
    )


def inspect_runs(root, splits):
    c = read(CRITERIA)
    progress = read(PREFIX / "progress.json")
    require(
        c["schedule"] == schedule()
        and progress["author"] == AUTHOR
        and progress["inventory"] == root
        and progress["charge_usd"] == 0
        and len(progress["jobs"]) == len(schedule()),
        "Schedule",
    )
    expect = set(schedule()) | {"progress.json"}
    require({p.name for p in PREFIX.iterdir() if p.name != ".DS_Store"} == expect, "Unexpected run")
    lineage = read(LINEAGE_FILE)
    groups = lineage["groups"] | {"M4_" + key: {m: {} for m in METHODS} for key in PUBLIC}
    grid = lineage["grid"] | {SIGMA: {}}
    lower = read("results/phase/run.json")["runs"][-1]["end_ns"]
    data = None
    current = None
    models = []
    versions = set()
    for key, entry in zip(schedule(), progress["jobs"], strict=True):
        folder = PREFIX / key
        f = folder / "result.json"
        log = folder / "timing.log"
        r = read(f)
        require(f.read_text() == serialize(r), "Noncanonical result")
        lower = receipt(r, key, root, c, lower)
        versions.add(r["info"]["version"])
        require(entry == dict(r["receipt"], sha256=digest(f), log_sha256=digest(log)), "Receipt")
        require(log_text(r) == log.read_text(), "Timing log")
        if key.startswith("scale_"):
            grid[SIGMA][str(r["n"])] = scale_row(r, key, c)
        else:
            task = r["task"]
            if current != task:
                data = dataset(task, include_test=True)
                current = task
            result = verify_trial(r, key, c, data, folder)
            models.append(r["weights"])
            g = groups["M4_" + task].setdefault(r["method"], {})
            require(str(r["seed"]) not in g, "Duplicate model")
            g[str(r["seed"])] = result
    require(
        len(versions) == 1 and len(models) == len(set(models)) and len(grid[SIGMA]) == len(ORDERS)
    )
    require(len(models) == len(SEEDS) * sum(len(METHODS) if t in PUBLIC else 1 for t in SETS))
    for k, counts in lineage["samples"].items():
        require(
            counts == {s: v["count"] for s, v in splits["parts"][k[3:]].items()}, "Sample count"
        )
    ledger = progress["jobs"]
    totals = dict(
        processes=len(ledger),
        trials=len(models),
        scaling=len(grid[SIGMA]),
        mlx=versions.pop(),
        charge_usd=sum(e["charge_usd"] for e in ledger),
        blocked=sum(e["blocked_events"] for e in ledger),
        peak_rss=max(e["rss_peak"] for e in ledger),
        process_seconds=sum(e["end_ns"] - e["start_ns"] for e in ledger) / 1.0e9,
        training_seconds=sum(
            groups["M4_" + t][m][str(s)]["seconds"]
            for t in SETS
            for s in SEEDS
            for m in (METHODS if t in PUBLIC else [SIGMA])
        ),
    )
    return dict(pack(groups, grid), execution=totals, source_sha256=lineage["sha256"])
