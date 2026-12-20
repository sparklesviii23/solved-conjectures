# (c) 2026 Vlad-Andrei Pomirleanu
"""Reconstruct seed summaries from the update clocks and the stored coordinates."""

from collections import defaultdict
import math, hashlib
from pathlib import Path
import numpy as np
from omega.scoring import score
from verify_xi import read, require
from trial import diagnostics, data_for, XI
from audit import training, common_calls
from plans import plans
from xi.model import initialize, count

METRICS = {
    "A": ("rmsd", "agreement", "contacts", "overlap", "reflected", "orthogonal_rmsd"),
    "R1": ("rmsd", "agreement", "tm", "overlap", "reflected", "orthogonal_rmsd"),
    "R2": ("rmsd", "mae", "bond", "overlap", "reflected", "orthogonal_rmsd"),
    "D": ("dist", "sq"),
}


def close(a, b):
    if isinstance(a, (int, float)) and isinstance(b, (int, float)):
        return (
            math.isfinite(a)
            and math.isfinite(b)
            and math.isclose(a, b, abs_tol=1.0e-9, rel_tol=1.0e-9)
        )
    return a == b


def avg(v):
    seq = list(v)
    require(seq and np.isfinite(seq).all())
    return float(np.mean(seq))


def stats(v):
    a = [float(x) for x in v if x is not None]
    if not a:
        return dict(n=0, mean=None, sd=None)
    return dict(n=len(a), mean=avg(a), sd=float(np.std(a, ddof=1)) if len(a) > 1 else None)


def aggregate(seeds):
    keys = set.union(*(set(r) for r in seeds.values()))
    return {
        k: stats(row.get(k) for row in seeds.values())
        for k in sorted(keys)
        if all(row.get(k) is None or isinstance(row.get(k), (float, int)) for row in seeds.values())
    }


def census(rows):
    eligible = positive = hits = called = 0
    mean = 0.0
    none = 1.0
    for r in rows:
        L, m, h, c = (int(r[x]) for x in ("eligible", "pairs", "hits", "called"))
        require(0 <= h <= min(m, c) and max(m, c) <= L and L >= m + c - h and L > 0)
        require(c - h == r["false_positive"])
        positive += m
        eligible += L
        hits += h
        called += c
        mean += m * c / L
        none *= math.prod((L - c - i) / (L - i) for i in range(m)) if m + c <= L else 0.0
    return dict(
        inputs=len(rows),
        eligible=eligible,
        pairs=positive,
        calls=called,
        hits=hits,
        fp=called - hits,
        fn=positive - hits,
        precision=hits / called if called else None,
        recall=hits / positive if positive else None,
        prevalence=positive / eligible,
        uniform_hits=mean,
        uniform_none=none,
        uniform_precision=mean / called if called else None,
        uniform_recall=mean / positive if positive else None,
        cases_hit=sum(r["hits"] > 0 for r in rows),
        cases_called=sum(r["called"] > 0 for r in rows),
    )


def verify_rows(task, rows, examples, xi=True):
    require(len(rows) == len(examples) > 0)
    for r, e in zip(rows, examples, strict=True):
        x = np.asarray(r["coordinates"], dtype=float)
        require(
            x.shape == (r["N"], 3)
            and e["X"].shape == (r["N"], 10 if task == "D" else 3)
            and np.isfinite(x).all()
            and r["latency_ns"] > 0
        )
        check = score(task, x, e)
        check.update(diagnostics(task, x, e))
        require(all(close(r[k], v) for k, v in check.items()))
        if task == "R1":
            require(r["called"] - r["hits"] == r["false_positive"])
        if xi:
            E = r["energies"]
            require(len(E) == 4 and np.isfinite(E).all() and int(np.argmin(E)) == r["sheet"])
        else:
            require(not r["energies"] and r["sheet"] is None)
    out = {k: avg(r[k] for r in rows) for k in METRICS[task]}
    out["latency_ms"] = avg(r["latency_ns"] for r in rows) * 1.0e-6
    if task == "R1":
        out.update(census(rows))
    return out


def distance_certificate(rows, examples):
    floors = []
    margins = []
    ranks = set()
    for r, e in zip(rows, examples, strict=True):
        x = np.asarray(e["X"], dtype=float)
        singular = np.linalg.svd(np.sum((x[:, None] - x[None]) ** 2, axis=2), compute_uv=False)
        ranks.add(int((singular > 1e-9 * singular[0]).sum()))
        bound = float(np.linalg.norm(singular[5:]) / np.linalg.norm(singular))
        floors.append(bound)
        margins.append(r["sq"] - bound)
    spec = read("protocol/design.json")["thresholds"]["floors"]
    require(ranks == {spec["rank_sq"]} and abs(avg(floors) - spec["rigorous_sq_floor"]) < 1.0e-12)
    return dict(
        minimum_margin=min(margins),
        below_floor=sum(x < -1.0e-10 for x in margins),
        rank=next(iter(ranks)),
        floor=avg(floors),
    )


def verify_clock(d, config, train, validation):
    rows = np.asarray(d["timeline"])
    steps = d["steps"]
    require(rows.shape == (steps, 2) and steps > 0 and np.issubdtype(rows.dtype, np.integer))
    elapsed = rows[:, 1]
    require(d["orders"] == [len(e["X"]) for e in train] and np.all(elapsed > 0))
    indices = np.random.default_rng(d["seed"]).integers(len(train), size=steps)
    require(np.array_equal(rows[:, 0], indices))
    cumulative = np.cumsum(elapsed)
    total = int(cumulative[-1])
    key = "Holdout" if d["holdout"] else d["task"]
    budget = config["budgets"][key]
    require(
        budget == d["budget"]
        and total == d["train_ns"]
        and total - elapsed[-1] < budget * 1.0e9 <= total
    )
    require(
        d["wall_seconds"] >= total * 1.0e-9 and d["prep_seconds"] > 0 and d["warmup_seconds"] >= 0
    )
    select = config["selection"][key]
    require(d["selection_metric"] == select)
    last = 0
    points = []
    for i, ns in enumerate(cumulative, 1):
        if ns - last >= min(90.0, budget / 3.0) * 1.0e9 or i == steps:
            points.append((i, int(ns)))
            last = ns
    require(len(points) == len(d["validation"]))
    best = -float("inf")
    for record, (step, ns) in zip(d["validation"], points, strict=True):
        require(
            (step, ns) == (record["step"], record["train_ns"]) and math.isfinite(record["loss"])
        )
        values = record["values"]
        require(len(values) == len(validation))
        obj = avg(values)
        require(close(obj, record["objective"]))
        metric = obj if select == "agreement" else -obj
        if metric > best:
            best = metric
            choice = step
    require(choice == d["best_step"])
    return dict(
        steps=steps,
        step_mean_ms=total / steps / 1.0e6,
        step_p50_ms=float(np.median(elapsed) * 1.0e-6),
        step_p95_ms=float(np.quantile(elapsed, 0.95) * 1.0e-6),
        peak_mib=d["peak_bytes"] / 2**20,
        seconds=total * 1.0e-9,
        selection_step=choice,
        train_prep_s=d["prep_seconds"],
        wall_seconds=d["wall_seconds"],
    )


def verify_run(d, args, scratch, dataset, config):
    task = args[2]
    method = args[args.index("--method") + 1] if "--method" in args else XI
    require(d["seed"] == int(args[3]) and d["task"] == task and d["model"] == method)
    require(
        d["info"]["precision"] == "FP32"
        and d["params"] > 0
        and d["split"] == "test"
        and d["holdout"] == scratch
    )
    if method == XI:
        require(d["params"] == count(initialize()))
        if args[1] == "cuda":
            require(
                d["graph_replays"] >= d["steps"] and d["graph_count"] > 0 and d["input_bytes"] > 0
            )
    require(d["peak_bytes"] > 0)
    if args[1] == "metal":
        require(d["peak_bytes"] < config["apple"]["max_bytes"])
    v = verify_clock(d, config, dataset["train"], dataset["val"])
    v.update(
        params=d["params"],
        graph_count=d["graph_count"],
        graph_replays=d["graph_replays"],
        input_bytes=d["input_bytes"],
        warmup_seconds=d["warmup_seconds"],
    )
    v.update(verify_rows(task, d["rows"], dataset["test"], method == XI))
    if task == "D":
        v.update(distance_certificate(d["rows"], dataset["test"]))
    bins = {}
    if task == "R1":
        by_input = defaultdict(list)
        examples = defaultdict(list)
        for r, e in zip(d["rows"], dataset["test"], strict=True):
            by_input[r["input_digest"]].append(r)
            examples[r["input_digest"]].append(e)
        for code, rows in by_input.items():
            bins[code] = census(rows)
            if method == XI:
                bins[code].update(common_calls(rows, examples[code]))
        if method == XI:
            v["shared_none"] = math.prod(b["shared_none"] for b in bins.values())
            for k in (
                "unique_eligible",
                "unique_calls",
                "unique_hits",
                "unique_pairs",
                "uniform_unique_hits",
            ):
                v[k] = sum(b[k] for b in bins.values())
        if not scratch:
            require(v["pairs"] == config["R1"]["pairs"] and len(bins) == config["R1"]["groups"])
    ablation = {}
    trials = d["validation_controls"]
    if "--ablate" in args:
        require(not scratch and method == XI and d["seed"] == config["ablations"]["seed"])
        require(set(trials) == set(config["ablations"]["labels"]))
        for k, r in trials.items():
            ablation[k] = verify_rows(task, r, dataset["val"])
            a = [
                np.max(np.abs(np.asarray(x["coordinates"]) - np.asarray(y["coordinates"])))
                for x, y in zip(r, trials["full"], strict=True)
            ]
            ablation[k]["max_change"] = float(max(a))
            ablation[k]["changed"] = int(np.count_nonzero(a))
            ablation[k]["orders"] = sorted(set(row["N"] for row in r))
    else:
        require(trials == {})
    return v, bins, ablation


def verify_grid(q, config):
    require(
        q["params"] == count(initialize())
        and q["info"]["precision"] == "FP32"
        and q["mode"] == "eager"
    )
    require(q["status"] in ("complete", "OOM") and q["prep_ns"] > 0 and q["support"] == 32)
    result = dict(status=q["status"], prep_ms=q["prep_ns"] * 1.0e-6)
    if q["status"] == "OOM":
        result["stage"] = q["stage"]
    repeats = config["scaling"]["repeats"]
    require(q["repeats"] == repeats)
    for k, out, peak in (
        ("forward_ns", "ms", "peak_bytes"),
        ("step_ns", "step_ms", "step_peak_bytes"),
    ):
        if k not in q:
            require(q["status"] == "OOM")
            continue
        times = q[k]
        require(len(times) == repeats and all(t > 0 and isinstance(t, int) for t in times))
        require(q[peak] > 0)
        if q["N"] == 65536:
            require(q[peak] < 65.0e9)
        if hardware("M4", q["info"]):
            require(q[peak] < config["apple"]["max_bytes"])
        result[out] = float(np.median(times) * 1.0e-6)
        result[peak] = q[peak]
    if q["status"] == "complete":
        require(
            np.isfinite(q["losses"]).all()
            and len(q["losses"]) == repeats
            and math.isfinite(q["checksum"])
        )
    return result


def slopes(grids, minimum):
    out = {}
    for hw, methods in grids.items():
        out[hw] = {}
        for name, rows in methods.items():
            f = {}
            for key in ("ms", "peak_bytes", "step_ms", "step_peak_bytes", "prep_ms"):
                xy = sorted(
                    (int(n), r[key])
                    for n, r in rows.items()
                    if int(n) >= minimum and r.get(key) and r[key] > 0
                )
                if len(xy) >= 2:
                    x, y = np.log(np.asarray(xy, dtype=float)).T
                    a, b = np.polyfit(x, y, 1)
                    total = ((y - y.mean()) ** 2).sum()
                    f[key] = dict(
                        slope=float(a),
                        n=len(xy),
                        first=xy[0][0],
                        last=xy[-1][0],
                        r2=float(1.0 - ((y - (a * x + b)) ** 2).sum() / total) if total else None,
                    )
            out[hw][name] = f
    return out


def hardware(hw, info):
    return {"M4": "Apple M4 Pro", "L4": "L4", "A100-80GB": "A100"}[hw] in info["device"]


def collect(lock):
    data = read("protocol/lineage.json")
    groups = data["groups"]
    grids = data["grids"]
    ablations = {}
    census_by_input = {}
    samples = {}
    config = read("protocol/acceptance.json")
    jobs = {j["phase"]: j for j in read("results/modal_ledger.json")["jobs"]}
    files = {}
    for plan in plans():
        hw = plan["gpu"]
        root = Path("results") / plan["name"]
        require(read(Path("protocol") / (plan["name"] + ".json")) == plan)
        if hw != "M4":
            from phase import sources

            require(read(root / "source.json") == sources())
            require(
                jobs[plan["name"]]["containers_after"] == 0
                and jobs[plan["name"]]["status"] == "completed"
            )
            require(
                plan == read(root / "plan.json")
                and read(root / "manifest.json")["lock_sha256"] == lock
            )
        examples = {}
        for key, args, timeout in plan["commands"]:
            path = root / (key + ".json")
            record = read(path)
            require(
                record["status"] == "complete"
                and record["key"] == key
                and 0 < record["duration_ns"] < timeout * 1.0e9
            )
            if hw == "M4":
                require(record["stamp"] == lock and record["args"] == args)
            p = record["payload"]
            require(p["lock_sha256"] == lock and hardware(hw, p["info"]))
            files[str(path)] = hashlib.sha256(path.read_bytes()).hexdigest()
            if args[0] == "scaling":
                require(int(args[2]) == p["N"])
                grids[hw].setdefault(XI, {})[args[2]] = verify_grid(p, config)
                continue
            task = args[2]
            scratch = plan["holdout"]
            if task not in examples:
                examples[task] = data_for(task, scratch)
            row, bins, abl = verify_run(p, args, scratch, examples[task], config)
            name = p["model"]
            label = hw + "_" + ("Holdout" if scratch else task)
            samples[label] = {k: len(examples[task][k]) for k in ("train", "val", "test")}
            seed = str(p["seed"])
            group = groups.setdefault(label, {}).setdefault(name, {})
            require(seed not in group)
            group[seed] = row
            if bins:
                census_by_input[f"{label}/{name}/{seed}"] = bins
            if abl:
                require(task not in ablations)
                ablations[task] = abl
    require(set(ablations) == set(config["ablations"]["tasks"]))
    for label, methods in groups.items():
        require(set(methods[XI]) == {"0", "1", "2"})
        if label == "L4_Holdout":
            require(set(methods) == set(config["Holdout"]["models"]))
            require(all(set(v) == {"0", "1", "2"} for v in methods.values()))
    for hw, grid in grids.items():
        required = {str(2**j) for j in range(8, 17) if 2**j <= config["scaling"]["end"][hw]}
        require(set(grid[XI]) == required)
    return dict(
        author=data["author"],
        training=training(),
        files=files,
        groups=groups,
        samples=samples,
        statistics={
            k: {m: aggregate(seeds) for m, seeds in models.items()} for k, models in groups.items()
        },
        ablations=ablations,
        distinct=census_by_input,
        grids=grids,
        slopes=slopes(grids, config["scaling"]["fit_start"]),
    )
