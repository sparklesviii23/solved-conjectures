# (c) 2026 Vlad-Andrei Pomirleanu
"""Replay every synchronized update clock, coordinate score and reference row."""

import math, zipfile
from statistics import median
import numpy as np
from omega import guards
from inputs import AUTHOR, SETS, read, dataset, serialize, signature
from evaluation import score_one, class_summary, contact_table, group_by_input
from evidence import require
from register import (
    schedule, cadence, RIBBONS, V1,
    CRITERIA,
    LINEAGE_FILE,
    SEEDS,
    SIGMA,
    THETA,
    LINEAGE,
    METHODS,
    PUBLIC,
    ABLATIONS,
    ORDERS,
    PREFIX,
)
from protect import digest
from local_trial import selection, score_selection
from protect import base
from uncertainty import bootstrap
from funnel import inventory, ALL, unpack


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
    cache = c["scale_cache_bytes" if job.startswith(("scale_","ribbon_")) else "cache_bytes"]
    require(
        t["memory_limit"] == guards.LIMIT == c["active_bytes"]
        and t["cache_cap"] == cache <= guards.CACHE
        and t["watch_seconds"] == guards.WATCH
        and positive(t["rss_peak"])
        and t["rss_peak"] <= guards.LIMIT
        and 0 < t["combined_peak"] <= guards.LIMIT,
        "Memory policy",
    )
    if root is not None or "stop_bytes" in t:
        require(t["stop_bytes"]==guards.STOP==c["stop_bytes"]<guards.LIMIT
                and t["combined_peak"]<=guards.STOP and t["rss_peak"]<=guards.STOP,"Memory reserve")
    info = r["info"]
    require(
        info["backend"] == "mlx"
        and info["device"] == c["device"]
        and info["precision"] == c["precision"]
        and info["host_threads"] == 2,
        "Device",
    )
    require(
        r["method"] == THETA
        and r["params"] == c["params"]
        and c["params_range"][0] <= r["params"] <= c["total"] <= c["params_range"][1]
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
    mark = cadence(task,0,target)
    elapsed_ns = last = 0
    expected = []
    for i, ns in enumerate(elapsed, 1):
        elapsed_ns += ns
        if elapsed_ns >= mark:
            mark = cadence(task,elapsed_ns,target)
            expected.append((i, elapsed_ns))
    for (i, t), row in zip(expected, r["trace"], strict=True):
        require(
            (row["step"], row["train_ns"]) == (i, t) and len(row["values"]) == nval,
            "Validation cadence",
        )
        require(
            (
                row["validation_rmsd"] is None
                if task == "D"
                else math.isfinite(row["validation_rmsd"]) and row["validation_rmsd"] >= 0
            ),
            "RMSD diagnostic",
        )
        require(
            math.isfinite(row["loss"])
            and [score_selection(q,r["criterion"]) for q in row["validation"]]==row["values"]
            and (task=="D" or float(np.mean([q["rmsd"] for q in row["validation"]]))==row["validation_rmsd"])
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
    if method != THETA:
        return
    if task not in ("D", "R1", "Scratch"):
        require(aux == {}, "Unexpected sheet")
        return
    energy = np.asarray(aux["energy"])
    require(
        energy.shape == (4,) and np.isfinite(energy).all() and aux["sheet"] == int(energy.argmin()),
        "Energy",
    )
    if task == "D":
        return
    require(math.isfinite(aux["hand_score"]), "Orientation")
    active = unpack(n, aux["live"])
    mask = unpack(n, aux["proposals"])
    require(np.all(~active | mask), "Support")
    require(len(aux["patches"]) == 3, "Patch count")
    for k in aux["patches"]:
        v = unpack(n, k)
        require(not (v & ~active).any() and v.sum() <= 9, "Recruitment")
        if variant == "sheet_zero":
            require(not v.any(), "Disabled patch")
        if variant == "disjoint":
            require(v.sum() <= 1, "Disjoint control")
    if variant == "sheet_zero":
        require(aux["sheet"] == 0, "Inactive constraints")
    if variant == "no_weld":
        require(not unpack(n, aux["coaxial"]).any(), "Disabled weld")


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
        if method == THETA:
            require(view["funnel"] == inventory(rows, examples), "Independent contact count")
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
    if "funnel" in view:
        stats["funnel"] = view["funnel"]
        stats["sheets"] = [sum(row["aux"]["sheet"] == i for row in view["rows"]) for i in range(4)]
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
        validation_rmsd=r["trace"][r["best"]].get("validation_rmsd"),
    )
    if r["task"] == "A" and r["method"] == THETA:
        result["verification_trace"] = [
            {k: z[k] for k in ("train_ns", "step", "metric", "validation_rmsd")} for z in r["trace"]
        ]
    if r["task"] == "D":
        result.update(certificate(v["rows"], final, r["split"] == "test"))
    if "ablations" in r:
        result["ablations"] = {k: geometry(z) for k, z in r["ablations"].items()}
    return result


def check_intervals(r,c,data):
    if r["task"]!="R1" or r["method"]!=THETA or not c["config"]["window_period"]:
        require("intervals" not in r,"Unregistered training intervals")
        return None
    from inputs import signature
    from segments import intervals
    cfg=c["config"]
    samples=data["train"]
    plan=intervals("R1",samples,cfg["window_sizes"],cfg["window_rule"])
    keys=[signature(e,"R1") for e in samples]
    counts={str(k):0 for k in (0,*cfg["window_sizes"])}
    used=set()
    period=cfg["window_period"]
    for step,(index,ns) in enumerate(r["steps"]):
        catalog=plan[keys[index]]
        span=None
        if catalog and step%period==period-1:
            span=catalog[(index+step//period)%len(catalog)]
            begin,n=span
            data_=samples[index]["feats"][begin:begin+n]
            used.add(signature(dict(feats=data_),"R1"))
        counts[str(span[1] if span else 0)]+=1
    require(r.get("intervals")==dict(plan={k:list(map(list,v)) for k,v in plan.items()},counts=counts),
            "Training intervals")
    common={s:len(used.intersection(signature(e,"R1") for e in data[s]))
            for s in ("val","test") if s in data}
    return dict(counts=counts,segments=len(used),matches=common)


def verify_trial(r, key, c, data, folder, split="test"):
    task = r["task"]
    method = r["method"]
    require(r["split"] == split, "Evaluation split")
    check_trace(r, key, c, len(data["train"]), len(data["val"]))
    check_weights(r, folder / "weights.npz")
    intervals=check_intervals(r,c,data)
    needs = task in ("R1", "Scratch") and method == THETA
    require(
        set(r.get("ablations", {})) == (set(ABLATIONS) if needs else set()), "Ablation schedule"
    )
    require(set(r.get("validation_ablations",{}))==(set(ABLATIONS) if needs else set()),"Validation controls")
    if needs:
        for mode,view in r["validation_ablations"].items():
            verify_table(view,data["val"],task,method,mode)
        for mode,view in r["ablations"].items():
            verify_table(view,data[split],task,method,mode)
        require(r["ablations"]["full"]==r["evaluation"],"Fixed full state")
        restored = [row["scores"] for row in r["validation_ablations"]["full"]["rows"]]
        require(restored==r["trace"][r["best"]]["validation"],"Independent checkpoint")
    count = None
    if split == "test" and task in ("R1", "Scratch"):
        count = c["contacts"]["grouped_distinct" if task == "R1" else "scratch_distinct"]
        if task == "R1":
            require(r["evaluation"]["contacts"]["pairs"] == c["contacts"]["truth"], "Pooled truth")
            require(
                r["evaluation"]["grouped"]["pairs"] == c["contacts"]["unique_truth"],
                "Grouped truth",
            )
    verify_table(r["evaluation"], data[split], task, method, group_count=count)
    result=summarize_trial(r,data[split])
    if intervals is not None:
        result["intervals"]=intervals
    return result


def scale_row(r, job, c):
    require(
        r["method"] in (THETA, SIGMA)
        and r["n"] in ORDERS
        and job == "scale_" + str(r["n"])
        and r["seed"] == 0
        and r["status"] == "complete"
        and r["mode"] == ("stream" if r["method"]==THETA else "eager"),
        "Scale identity",
    )
    require(
        r["repeats"] == c["checks_per_point"] and r["warmup"] == c["warmup"] and r["slots"] == ((36 if r["n"]<=512 else 16) if r["method"]==THETA else 32),
        "Scale protocol",
    )
    out = {"status": r["status"], "slots": r["slots"]}
    total = 0
    phases = ("prep","forward") if r["n"]==262144 else ("prep","forward","step")
    if r["method"]==THETA:
        require(r["updates"]==(0 if len(phases)==2 else r["warmup"]+r["repeats"]),"Optimizer count")
    for p in phases:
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
        for name in (("forward","step") if "step_ns" in r else ("forward",)):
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
    for name, num, denom, baseline in (
        ("precision", h, q, u),
        ("recall", h, p, u),
        ("f1", 2 * h, p + q, 2 * u),
    ):
        counts[name] = num / denom if denom else None
        counts["uniform_" + name] = baseline / denom if denom else None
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
        seeds = groups["M4_" + task][THETA]
        abl[task] = {}
        for mode in ABLATIONS:
            vals = {k: v["ablations"][mode] for k, v in seeds.items()}
            abl[task][mode] = dict(
                seeds=vals,
                pooled=pooled(vals, "pairs_table"),
                grouped=pooled(vals, "distinct_table"),
                sheets=np.sum([v["sheets"] for v in vals.values()], axis=0).tolist(),
            )
    funnels = {}
    for task in ("R1", "Scratch"):
        seeds = groups["M4_" + task][THETA]
        funnels[task] = {
            a: {k: pooled({s: v["funnel"][a] for s, v in seeds.items()}, k) for k in ALL}
            for a in ("entry", "group")
        }
    return dict(
        groups=groups,
        funnels=funnels,
        grid=grid,
        slopes=slopes(grid, read(CRITERIA)["slope_min"]),
        contacts=tables,
        ablations=abl,
    )


def historical(c, root):
    from seal import verify

    require(root == verify(), "Unenrolled history")
    manifest = read(LINEAGE_FILE)["archives"]

    def open_checked(name, entry):
        p = base / name / entry
        require(digest(p) == manifest[name]["rows"][entry], "Source checksum")
        return read(p)

    xi = open_checked("xi-net", "results/measurements.json")
    require(xi["author"] == AUTHOR)
    groups = {k: xi["groups"][k] for k in ("M4_A", "M4_D")}
    grid = xi["grids"]["M4"]
    require(set(grid) == set(LINEAGE[:-3]))
    for model in LINEAGE[:-3]:
        require(set(grid[model]) == set(map(str, ORDERS[:8])), "Historical scaling orders")
    for key, methods in groups.items():
        require(set(methods) == set(LINEAGE[:-3]))
        for model, entries in methods.items():
            n = 1 if key == "M4_D" and model in ("GMT-v1", "BMH-Net") else 3
            require(len(entries) == n, "Reference seeds")
    for task in PUBLIC:
        groups["M4_" + task] = {m: {} for m in METHODS}
    grid[SIGMA] = {}
    grid[V1] = {}
    views = {t:{m:[] for m in (METHODS if t in PUBLIC else (SIGMA,V1,THETA))} for t in SETS}
    for t in ("R1","Scratch"):
        views[t].update({k:[] for k in ABLATIONS if k!="full"})
    for task in SETS:
        final = dataset(task, include_test=True)["test"]
        group = groups["M4_" + task]
        for name in METHODS[:-1] if task in PUBLIC else (SIGMA,V1):
            for seed in SEEDS:
                key = f"{task}_{name}_{seed}"
                r = open_checked("theta-net" if name==V1 else "sigma-net", f"results/locked/{key}/result.json")
                require(
                    (r["method"], r["seed"], r["task"], r["split"]) == (name, seed, task, "test")
                )
                require(
                    r["info"]["device"] == c["device"] and r["info"]["precision"] == c["precision"]
                )
                require(
                    r["budget_ns"] == c["budgets"][task] * 10**9
                    and r["criterion"] == dict(A="agreement",D="dist",R1="agreement",Scratch="agreement",R2="mae")[task]
                )
                require(r["training_ns"] >= r["budget_ns"] and r["receipt"]["charge_usd"] == 0)
                view = r["evaluation"]
                verify_table(view, final, task, name)
                if task in views:
                    views[task][name].append(view)
                group.setdefault(name, {})[str(seed)] = summarize_trial(r, final)
    for n in ORDERS[:8]:
        k = f"scale_{n}"
        r = open_checked("sigma-net", f"results/locked/{k}/result.json")
        grid[SIGMA][str(n)] = scale_row(r, k, c)
        r = open_checked("theta-net",f"results/locked/{k}/result.json")
        require(r["method"]==V1 and r["n"]==n and r["status"]=="complete")
        grid[V1][str(n)] = dict(status="complete",slots=r["slots"],
                      prep_ms=median(r["prep_ns"])/1.e6,ms=median(r["forward_ns"])/1.e6,
                      step_ms=median(r["step_ns"])/1.e6,peak_bytes=r["forward_peak_bytes"],
                      step_peak_bytes=r["step_peak_bytes"])
    grid[THETA] = {}
    return groups, grid, views, {key: xi["samples"][key] for key in ("M4_A", "M4_D")}


def inspect_runs(root, splits):
    c = read(CRITERIA)
    progress = read(PREFIX / "progress.json")
    require(
        c["jobs"] == schedule()
        and progress["author"] == AUTHOR
        and progress["inventory"] == root
        and progress["charge_usd"] == 0
        and len(progress["jobs"]) == len(schedule()),
        "Schedule",
    )
    expect = set(schedule()) | {"progress.json"}
    require({p.name for p in PREFIX.iterdir() if p.name != ".DS_Store"} == expect, "Unexpected run")
    lineage = read(LINEAGE_FILE)
    groups, grid, views, counts_by_task = historical(c, root)
    lower = read("results/phase/run.json")["runs"][-1]["end_ns"]
    data = None
    current = None
    models = []
    ribbons = {}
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
        if key.startswith(("scale_","ribbon_")):
            pred = check_prediction(r,folder)
            if key.startswith("ribbon_"):
                ribbons[str(r["n"])] = ribbon_row(r,key,c,pred)
            else:
                grid[THETA][str(r["n"])] = scale_row(r,key,c)
            del pred
        else:
            task = r["task"]
            if current != task:
                data = dataset(task, include_test=True)
                current = task
            result = verify_trial(r, key, c, data, folder)
            if task in views:
                views[task][THETA].append(r["evaluation"])
                for mode,view in r.get("ablations",{}).items():
                    if mode!="full":
                        views[task][mode].append(view)
            models.append(r["weights"])
            g = groups["M4_" + task].setdefault(r["method"], {})
            require(str(r["seed"]) not in g, "Duplicate model")
            g[str(r["seed"])] = result
    require(
        len(versions) == 1 and len(models) == len(set(models)) and len(grid[THETA]) == len(ORDERS)
    )
    require(len(models) == len(SEEDS) * len(SETS))
    require(tuple(map(int,ribbons))==RIBBONS,"Ribbon orders")
    for k, counts in counts_by_task.items():
        require(
            counts == {s: v["count"] for s, v in splits["parts"][k[3:]].items()}, "Sample count"
        )
    ledger = progress["jobs"]
    totals = dict(
        processes=len(ledger),
        trials=len(models),
        scaling=len(grid[THETA]),
        ribbons=len(ribbons),
        mlx=versions.pop(),
        charge_usd=sum(e["charge_usd"] for e in ledger),
        blocked=sum(e["blocked_events"] for e in ledger),
        combined_peak=max(e["combined_peak"] for e in ledger),
        peak_rss=max(e["rss_peak"] for e in ledger),
        process_seconds=sum(e["end_ns"] - e["start_ns"] for e in ledger) / 1.0e9,
        training_seconds=sum(
            groups["M4_" + t][m][str(s)]["seconds"] for t in SETS for s in SEEDS for m in [THETA]
        ),
    )
    uncertainty = {
        task: bootstrap(records,c["bootstrap"],THETA,V1) for task, records in views.items()
    }
    for task in SETS:
        keys = METHODS if task in PUBLIC else LINEAGE
        require(set(groups["M4_" + task]) == set(keys), "Comparison inventory")
    return dict(
        pack(groups, grid),
        execution=totals,
        ribbons=ribbons,
        uncertainty=uncertainty,
        source_sha256={k: v["release"] for k, v in lineage["archives"].items()},
    )

def check_prediction(r,folder):
    from compare import signature as tensor_signature
    from evidence import archive
    p = folder/"prediction.npz"
    require(digest(p)==r["prediction"],"Scale archive")
    data = archive(p)
    table=r["output_digests"]
    names={"X","P","d0","d1","elastic","confidence","chi"}
    if r["mode"]=="ribbon":
        names.update({"order","sheets","E","global_chi","log_ratio"})
        names.add("clashes" if r["n"]>512 else "polarity")
    require(set(table)==names and all(len(x)==64 and int(x,16)>=0 for x in table.values()),
            "Output field inventory")
    require(r["matching_outputs"]==1+r["repeats"],"Warm and measured output repeats")
    require(all(tensor_signature({name:a})==table[name] for name,a in data.items()),"Archived field bytes")
    keys = {"X","sheets","E"} if r["mode"]=="ribbon" else {"X"}
    require(set(data)==keys and data["X"].shape==(r["n"],3),"Scale coordinates")
    require(all(v.dtype==np.float32 and np.isfinite(v).all() for v in data.values()),"Scale precision")
    require(tensor_signature(data)==r["coordinates"],"Coordinate digest")
    if len(keys)>1:
        require(data["E"].shape==(4,) and data["sheets"].shape==(4,r["n"],3),"Sheet extent")
    return data


def ribbon_row(r,job,c,arrays):
    from words import planted
    from compare import signature as tensor_signature
    from local_scale import sheet_record
    from theta.partition import inside
    from theta.ribbon import decompose
    n = r["n"]
    require(job==f"ribbon_{n}" and n in RIBBONS and r["method"]==THETA and r["seed"]==0)
    require(r["mode"]=="ribbon" and r["status"]=="complete" and r["slots"]==(36 if n<=512 else 16))
    require(r["warmup"]==1 and r["repeats"]==c["checks_per_point"])
    w = planted(n)
    require(r["word"]==tensor_signature({"feats":w["feats"]}),"Synthetic word")
    p = inside(w["feats"].argmax(1))
    require(r["topology"]==dict(genus=int(decompose(p.mates).genus),span=int(p.mates[0]),
                                statistics=list(p.statistics),duplex=int((p.mates[:18]==n-55-np.arange(18)).sum())))
    details = sheet_record(arrays)
    require(r["details"]==[details]*r["repeats"],"Ribbon geometry")
    require(r["forward_values"]==[float((arrays["X"]**2).mean())]*r["repeats"],"Ribbon statistic")
    require(len(r["forward_ns"])==r["repeats"] and positive(r["forward_warm_ns"]))
    for a,b in zip(r["preparation_ns"],r["forward_ns"],strict=True):
        require(positive(a) and positive(b) and a<b,"End-to-end time")
    require(sum(r["forward_ns"])+r["forward_warm_ns"]<=r["receipt"]["end_ns"]-r["receipt"]["start_ns"])
    require(0<r["forward_peak_bytes"]<=guards.LIMIT,"Ribbon peak")
    return dict(details,topology=r["topology"],slots=r["slots"],ms=median(r["forward_ns"])/1.e6,
                prep_ms=median(r["preparation_ns"])/1.e6,peak_bytes=r["forward_peak_bytes"])

