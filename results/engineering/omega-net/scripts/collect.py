"""Validate the locked evidence and derive all numerical tables."""

import argparse
import json
import math
import re
import statistics
from decimal import Decimal
from pathlib import Path

from lock import digest, verify

ROOT = Path("results")
PLAN = Path("protocol")
MACHINES = {"M4": "locked-m4", "L4": "locked-l4", "A100": "locked-a100"}
TRAINING = {
    "M4_A": "locked-m4",
    "M4_D": "locked-m4",
    "L4_A": "locked-ad-l4",
    "L4_D": "locked-ad-l4",
    "L4_R1": "locked-public-l4",
    "L4_R2": "locked-public-l4",
}
MEASURES = {
    "A": ["rmsd", "agreement", "contacts", "overlap"],
    "D": ["dist", "sq"],
    "R1": ["rmsd", "agreement", "tm", "overlap"],
    "R2": ["rmsd", "mae", "bond", "overlap"],
}


def require(ok, where):
    if not ok:
        raise ValueError(f"Evidence check failed for {where}")


def read(path):
    def invalid(x):
        raise ValueError(f"Invalid number {x} in {path}")

    def finite(x):
        val = float(x)
        return val if math.isfinite(val) else invalid(x)

    def unique(entries):
        result = dict(entries)
        require(len(result) == len(entries), str(path) + " duplicate key")
        return result

    return json.loads(
        Path(path).read_text(), parse_constant=invalid, parse_float=finite, object_pairs_hook=unique
    )


def write(path, record):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(record, indent=2, ensure_ascii=False, allow_nan=False) + "\n")


def avg(seq):
    seq = list(seq)
    require(
        seq and all(isinstance(v, (int, float)) and math.isfinite(v) for v in seq),
        "finite nonempty mean",
    )
    return statistics.fmean(seq)


def summary(seq):
    a = list(seq)
    if any(v is None for v in a):
        return dict(values=a, mean=None, sd=None)
    return dict(values=a, mean=avg(a), sd=statistics.stdev(a) if len(a) > 1 else None)


def fit(rows, field, lo):
    xy = [(r["N"], r[field]) for r in rows if r["N"] >= lo and r.get(field, 0) > 0]
    if len(xy) < 2:
        return None
    x = [math.log(k) for k, _ in xy]
    y = [math.log(v) for _, v in xy]
    a, b = avg(x), avg(y)
    ssx = sum((v - a) ** 2 for v in x)
    ssy = sum((v - b) ** 2 for v in y)
    slope = sum((u - a) * (v - b) for u, v in zip(x, y, strict=True)) / ssx
    rss = sum((v - b - slope * (u - a)) ** 2 for u, v in zip(x, y, strict=True))
    return dict(
        slope=slope,
        intercept=b - slope * a,
        r2=1 - rss / ssy if ssy else None,
        orders=[n for n, _ in xy],
    )


def check_application(name, stamp, partial):
    p = read(PLAN / (name + ".json"))
    path = ROOT / name
    if partial and not (path / "manifest.json").exists():
        return {}
    require(p == read(path / "plan.json"), name + " plan")
    expected = {str(f): digest(f) for f in Path("src/omega").glob("*.py")}
    require(expected == read(path / "source.json"), name + " code")
    manifest = read(path / "manifest.json")
    require(manifest["lock_sha256"] == stamp, name + " lock ID")
    if name != "locked-m4" and p.get("references"):
        require(
            manifest["references"] == read(ROOT / "locked-m4/manifest.json")["references"],
            name + " reference identity",
        )
    if name == "locked-m4":
        refs = manifest["references"]
        want = {
            f"{kind}{n}.npz"
            for kind in ("val", "challenge")
            for n in read(PLAN / "acceptance.json")["parity"]["order"]
        }
        require(set(refs) == want, "validation references")
        for file, sha in refs.items():
            require(digest(Path("references") / file) == sha, file + " checksum")
    results = {}
    for key, args, seconds in p["commands"]:
        file = path / (key + ".json")
        if partial and not file.exists():
            continue
        row = read(file)
        require(
            key == row["key"]
            and 0 < row["duration_ns"] < seconds * 1e9
            and row["status"] == "complete",
            file,
        )
        if args[0] == "pytest":
            txt = row["output"].strip()
            count = re.search(r"(\d+) passed in", txt)
            require(count and not re.search(r"\d+ (?:failed|skipped|xfailed|errors?)", txt), file)
            results[key] = int(count[1])
            continue
        d = row["payload"]
        require(d["info"]["precision"] == "FP32", file)
        device = (
            "CPU"
            if key == "cpu"
            else "Apple M4 Pro"
            if name == "locked-m4"
            else "NVIDIA A100"
            if p["gpu"].startswith("A100")
            else "NVIDIA L4"
        )
        require(d["info"]["device"].startswith(device), str(file) + " device")
        for tag in ("peak_bytes", "peak_mib", "step_peak_bytes", "ms", "step_ms", "prep_ms"):
            if tag in d:
                require(
                    isinstance(d[tag], (float, int)) and math.isfinite(d[tag]) and d[tag] > 0,
                    f"{file} {tag}",
                )
        results[key] = d
    return results


def check_parity(d, accept, ref=None):
    spec = accept["parity"]
    require(float(d["threshold"]) == spec["relative_error_strict"], "parity threshold")
    require(set(map(int, d["rows"])) == set(spec["order"]), "parity coverage")
    if ref:
        for field in ("weights_sha256", "params", "config", "seed", "validation_index"):
            require(d[field] == ref[field], "parity " + field)
    out = {}
    for n, r in d["rows"].items():
        require(math.isfinite(r["loss"]), "finite objective")
        require(len(r["repeats"]) == spec["repeats"] - 1, "repeat count")
        checks = [*r["repeats"]]
        if ref:
            checks.append(r["cross"])
        for v in checks:
            for field in ("outputs", "gradients"):
                failed = [
                    k
                    for k, x in v[field].items()
                    if x is None or x >= spec["relative_error_strict"]
                ]
                require(failed == v["failed_" + field], "strict " + field)
                require(
                    v[field] and all(x is None or x >= 0 for x in v[field].values()),
                    "nonnegative " + field,
                )
            require(
                v["max_gradient"]
                == max((x for x in v["gradients"].values() if x is not None), default=None),
                "gradient maximum",
            )
            require(v["identical"] == (not v["different"]), "bit comparison")
            errors = {**v["outputs"], **{"g_" + k: x for k, x in v["gradients"].items()}}
            positive = {k for k, error in errors.items() if error != 0}
            different = set(v["different"])
            require(
                positive <= different <= set(errors) and len(different) == len(v["different"]),
                "reported differences and errors",
            )
            for field in ("outputs", "gradients"):
                require(v[field].keys() == checks[0][field].keys(), "consistent tensor keys")
            for label in ("edge_index", "edge_mask", "candidate_index", "candidate_mask"):
                require(v["outputs"][label] in (0.0, 1.0), "discrete output comparison")
            require(
                v["pass_strict"] == (not (v["failed_gradients"] or v["failed_outputs"])),
                "parity verdict",
            )
        row = dict(
            gradient_count=len(checks[0]["gradients"]),
            output_count=len(checks[0]["outputs"]),
            repeat_pairs=len(r["repeats"]),
            identical=all(v["identical"] for v in r["repeats"]),
            max_repeat=max(v["max_gradient"] for v in r["repeats"]),
            max_repeat_output=max(
                x for v in r["repeats"] for x in v["outputs"].values() if x is not None
            ),
            peak_bytes=r["peak_bytes"],
        )
        if ref:
            cross = r["cross"]
            baseline = ref["rows"][n]["loss"]
            err = abs(r["loss"] - baseline)
            expected = err / abs(baseline) if baseline else (0 if err == 0 else None)
            require(cross["outputs"]["loss"] == expected, "loss comparison")
            for field in ("outputs", "gradients"):
                require(
                    cross[field].keys() == ref["rows"][n]["repeats"][0][field].keys(),
                    "cross keys " + field,
                )
            row.update(
                max_gradient=cross["max_gradient"],
                max_output=max(val for val in cross["outputs"].values() if val is not None),
                failed_outputs=cross["failed_outputs"],
                failed_gradients=cross["failed_gradients"],
                strict=cross["pass_strict"],
                cross_identical=cross["identical"],
                index_equal=all(
                    cross["outputs"][k] == 0
                    for k in ("edge_index", "edge_mask", "candidate_index", "candidate_mask")
                ),
                worst_gradient=max(
                    cross["gradients"],
                    key=lambda k: (
                        float("inf") if cross["gradients"][k] is None else cross["gradients"][k]
                    ),
                ),
                worst_output=max(
                    cross["outputs"],
                    key=lambda k: (
                        float("inf") if cross["outputs"][k] is None else cross["outputs"][k]
                    ),
                ),
            )
        out[n] = row
    return dict(info=d["info"], seed=d["seed"], weights=d["weights_sha256"], rows=out)


def metrics(task, rows):
    values = {
        f: avg(row[f] for row in rows) * (100 if f == "overlap" else 1) for f in MEASURES[task]
    }
    sizes = [row["N"] for row in rows]
    for row in rows:
        require(row["latency_ms"] > 0 and row["prep_ms"] > 0, "positive evaluation times")
        for f in MEASURES[task]:
            require(0 <= row[f] and math.isfinite(row[f]), "finite nonnegative " + f)
            if f in ("agreement", "tm", "contacts", "overlap"):
                require(row[f] <= 1, "fraction " + f)
    values["latency_ms"] = avg(
        row["latency_ms"] for row in rows if task != "A" or row["N"] == max(sizes)
    )
    values["prep_ms"] = avg(row["prep_ms"] for row in rows)
    if task != "D":
        values["orthogonal_rmsd"] = avg(row["orthogonal_rmsd"] for row in rows)
        values["reflected"] = avg(int(row["reflected"]) for row in rows)
        for row in rows:
            require(row["orthogonal_rmsd"] <= row["rmsd"] + 1e-6, "orthogonal lower bound")
    if task == "R1":
        count = sum(max(0, (n - 12) * (n - 11) // 2) for n in sizes)
        for row in rows:
            require(0 <= row["hits"] <= min(row["pairs"], row["called"]), "contact counts")
        for field in ("hits", "pairs", "called"):
            values[field] = sum(row[field] for row in rows)
        hits, called, pairs = (values[f] for f in ("hits", "called", "pairs"))
        values.update(
            eligible=count,
            false_positive=called - hits,
            false_negative=pairs - hits,
            base_rate=pairs / count,
            contacts=hits / pairs if pairs else None,
            precision=hits / called if called else None,
        )
    return values


def collect_seeds(key, runs, accept, design, public):
    device, task = key.split("_")
    locked = accept["training"]
    if task.startswith("R"):
        counts = public["splits"][task]["counts"]
    else:
        counts = {k: v["count"] for k, v in design["splits"][task].items()}
    certificate = read(ROOT / "certificate.json")["tasks"][task]
    require(all(v["count"] == counts[k] for k, v in certificate["splits"].items()), key + " counts")
    test = []
    controls = {}
    seeds = []
    params = set()
    sample_sizes = None
    for seed, run in enumerate(runs):
        require(run["seed"] == seed and run["task"] == task and run["split"] == "test", key)
        require(locked["parameter_min"] <= run["params"] <= locked["parameter_max"], key + " size")
        params.add(run["params"])
        require(run["budget"] == locked["budgets_s"][task], "training budget")
        require(
            run["budget"] <= run["seconds"] <= run["budget"] + run["worst_step_s"] + 1e-6,
            "training duration",
        )
        require(run["wall_seconds"] >= run["seconds"] and run["steps"] > 0, key + " timing")
        require(
            sum(x["count"] for x in run["timings"]["by_order"].values()) == run["steps"],
            key + " count",
        )
        require(
            math.isclose(
                run["timings"]["mean_ms"], 1e3 * run["seconds"] / run["steps"], rel_tol=1e-8
            ),
            key + " mean timing",
        )
        field = dict(D="dist", R2="mae").get(task, "agreement")
        require(run["selection_metric"] == field, key + " selection")
        trace = run["validation"]
        require(
            trace
            and all(
                u["step"] < v["step"] and u["train_s"] < v["train_s"]
                for u, v in zip(trace, trace[1:])
            ),
            key + " increasing validation steps",
        )
        require(trace[-1]["train_s"] == run["seconds"], key + " final clock")
        duration = math.fsum(
            item["count"] * item["mean_ms"] for item in run["timings"]["by_order"].values()
        )
        require(
            math.isclose(duration, 1000 * run["seconds"], rel_tol=1e-8), key + " group averages"
        )
        require(
            trace[-1]["step"] == run["steps"]
            and all(math.isfinite(pt["loss"]) and math.isfinite(pt["objective"]) for pt in trace),
            key + " validation",
        )
        choose = max if field == "agreement" else min
        best = choose(trace, key=lambda row: row["objective"])
        require(best["step"] == run["best_step"], key + " selection step")
        sizes = [r["N"] for r in run["rows"]]
        require(len(sizes) == counts["test"], key + " sample count")
        if sample_sizes is not None:
            require(sizes == sample_sizes, key + " ordered sizes")
        sample_sizes = sizes
        result = metrics(task, run["rows"])
        require(
            [min(sizes), max(sizes)] == certificate["splits"]["test"]["orders"],
            key + " order range",
        )
        if task == "D":
            margins = [
                r["sq"] - f for r, f in zip(run["rows"], certificate["per_case"], strict=True)
            ]
            result["minimum_margin"] = min(margins)
            result["below_floor"] = sum(v < -1e-10 for v in margins)
        if task == "R1":
            witness = certificate["contacts"]
            expected_calls = []
            for record, reference in zip(run["rows"], witness["rows"], strict=True):
                require(
                    record["N"] == reference["order"] and record["pairs"] == reference["positives"],
                    key + " target counts",
                )
                require(
                    record["called"] <= reference["eligible"]
                    and record["called"] - record["hits"]
                    <= reference["eligible"] - record["pairs"],
                    key + " predicted counts",
                )
                expected_calls.append(record["called"] * record["pairs"] / reference["eligible"])
            require(witness["eligible"] == result["eligible"], key + " eligible pairs")
            result["uniform_hits"] = math.fsum(expected_calls)
            result["uniform_none"] = math.prod(
                math.comb(info["eligible"] - info["positives"], r["called"])
                / math.comb(info["eligible"], r["called"])
                for r, info in zip(run["rows"], witness["rows"], strict=True)
            )
            result["cases_hit"] = sum(r["hits"] > 0 for r in run["rows"])
            result["cases_called"] = sum(r["called"] > 0 for r in run["rows"])

        for name in (
            "peak_mib",
            "seconds",
            "prep_seconds",
            "steps",
            "wall_seconds",
            "best_step",
            "worst_step_s",
            "graph_count",
            "graph_replays",
        ):
            result[name] = run[name]
        if run["reserved_mib"] is not None:
            result["reserved_mib"] = run["reserved_mib"]
        for q in ("mean_ms", "p50_ms", "p95_ms"):
            result["step_" + q] = run["timings"][q]
        val = run["validation_controls"]
        expected = accept["validation_controls"]["tasks"].get(task, [])
        if expected:
            require(set(val) == {"full", *("omit_" + k for k in expected)}, key + " switches")
            for switch, rows in val.items():
                require(len(rows) == counts["val"], key + " validation samples")
                current = metrics(task, rows)
                controls.setdefault(switch, []).append(current)
                if switch == "full":
                    require(
                        math.isclose(current[field], best["objective"], abs_tol=1e-6),
                        key + " validation replay",
                    )
        else:
            require(not val, key + " no controls")
        seeds.append(dict(seed=seed, validation=best, timings=run["timings"]))
        test.append(result)
    require(
        len(params) == 1 and sorted(locked["seeds"]) == [r["seed"] for r in seeds],
        key + " identical configurations",
    )
    if task == "R1":
        require(len(set(row["pairs"] for row in test)) == 1, "positive pairs")

    def reduce(seq):
        return {name: summary(row[name] for row in seq) for name in seq[0]}

    return dict(
        model="Omega-Net",
        device=device,
        task=task,
        params=params.pop(),
        seeds=seeds,
        sample_count=counts,
        minimum_order=min(sample_sizes),
        maximum_order=max(sample_sizes),
        metrics=reduce(test),
        validation_controls={k: reduce(v) for k, v in controls.items()},
        files=[TRAINING[key] + "/" + task + "_" + str(s) + ".json" for s in locked["seeds"]],
    )


def collect_systems(device, d, spec):
    sizes = spec["scale_N"]
    if device != "A100":
        sizes = sizes[:-1]
    profiles = []
    for n in sizes:
        row = d["n" + str(n)]
        require(row["N"] == n and row["dense"] is False and row["slots"] <= n, device + " shape")
        require("ms" in row and "peak_bytes" in row, device + " forward " + str(n))
        require(
            row["status"] in ("complete", "preflight limit", "OOM", "limit"), device + " status"
        )
        require((row["status"] == "complete") == ("step_ms" in row), device + " step")
        if device == "M4":
            require(
                max(row["peak_bytes"], row.get("step_peak_bytes", 0)) < spec["max_apple_bytes"],
                "Apple allocation limit",
            )
        if n == spec["scale_N"][-1]:
            require(
                max(row["peak_bytes"], row.get("step_peak_bytes", 0), row.get("stop_peak_bytes", 0))
                < spec["ceiling_GB"] * 1e9,
                "last order limit",
            )
        profiles.append(row)
    fits = {
        k: fit(profiles, k, spec["fit_min"])
        for k in ("ms", "prep_ms", "peak_bytes", "step_ms", "step_peak_bytes")
    }
    small = {}
    for n in spec["small_N"]:
        row = d["step" + str(n)]
        require(
            row["N"] == n and row["dense"] and row["slots"] == n and row["status"] == "complete",
            "small shape",
        )
        small[n] = dict(live=row)
        if device != "M4":
            replay = d["graph" + str(n)]
            require(replay["N"] == n, "replay order")
            for part in ("forward", "step"):
                group = replay[part]
                require(
                    statistics.median(group["times_ms"]) == group["median_ms"]
                    and min(group["times_ms"]) > 0,
                    "replay timing",
                )
            small[n]["replay"] = replay
    tape = d["tape256"]
    first = profiles[0]
    require(
        tape["full_tape"] and tape["N"] == first["N"] and tape["status"] == "complete",
        "matched full tape",
    )
    return dict(
        info=profiles[0]["info"],
        rows=profiles,
        fits=fits,
        small=small,
        tape=tape,
        tape_ratio=tape["step_peak_bytes"] / first["step_peak_bytes"],
    )


def ledger(accept, partial):
    data = read(ROOT / "modal_ledger.json")
    prior = read(PLAN / "modal_ledger.json")
    prev = {r["app_id"]: r for r in prior["jobs"]}
    seen = set()
    total = public = historical = reserved = public_reserved = Decimal(0)
    pending = []
    for r in data["jobs"]:
        app = r["app_id"]
        require(
            app not in seen and r["workers"] == 1 and r["retries"] == 0 and r["timeout_s"] > 0, app
        )
        seen.add(app)
        if not partial or r.get("status") not in ("running", "pending"):
            require(r["containers_after"] == 0, app + " containers")
        public_group = r.get("public") or r.get("phase") in ("sample", "public")
        if r["billed_usd"] is None:
            pending.append(r["phase"])
            amount = Decimal(str(r["reserve"]))
            require(amount.is_finite() and amount > 0, "positive reservation")
            reserved += amount
            if public_group:
                public_reserved += amount
            continue
        billed = Decimal(str(r["billed_usd"]))
        require(
            billed.is_finite() and billed >= 0 and bool(r["resources"]), "billed resource lines"
        )
        verified = sum(Decimal(str(v["cost"])) for v in r["resources"])
        require(
            billed == verified and all(v["object_id"] == app for v in r["resources"]),
            app + " billing",
        )
        total += billed
        if app in prev:
            require(billed == Decimal(str(prev[app]["billed_usd"])), app + " baseline")
            historical += billed
        if public_group:
            public += billed
    require(set(prev) <= seen, "historical coverage")
    from datetime import datetime

    epoch = datetime.fromisoformat(read(ROOT / "lock/before.json")["utc"]).timestamp()
    recent = [job for job in data["jobs"] if job["app_id"] not in prev]
    require(len({j["phase"] for j in recent}) == len(recent), "distinct application labels")
    expected = set(MACHINES.values()) | set(TRAINING.values())
    expected.discard("locked-m4")
    from range_study import LABEL
    from range_study import PLAN as range_plan

    expected.add(LABEL)
    from fitted import JOBS
    from fitted import ROOT as FIT

    expected.update(JOBS)
    from revision import JOBS as GRID_JOBS
    from revision import ROOT as GRID

    expected.update(GRID_JOBS)
    actual = set()
    for i, job in enumerate(recent):
        name = job["phase"]
        if i:
            require(recent[i - 1]["end_ns"] <= job["start_ns"], "sequential applications")
        if job.get("status") in ("running", "pending") and partial:
            continue
        require(0 < job["runtime_ns"] <= job["timeout_s"] * 1e9, "application clock " + name)
        require(job["start_ns"] < job["end_ns"], "application interval " + name)
        if name.startswith("locked-"):
            actual.add(name)
            folder = FIT if name in JOBS else GRID if name in GRID_JOBS else PLAN
            locked = read(range_plan if name == LABEL else folder / (name + ".json"))
            require(
                job["start_ns"] * 1e-9 > epoch
                and job["status"] == "completed"
                and job["gpu"] == locked["gpu"]
                and job["timeout_s"] == locked["timeout"],
                "locked worker " + name,
            )
            require(
                bool(set(locked.get("tasks", [])) & {"R1", "R2"}) == job["public"],
                "public allocation " + name,
            )
            runtime = sum(
                read(ROOT / name / (k + ".json"))["duration_ns"] for k, _, _ in locked["commands"]
            )
            require(runtime <= job["runtime_ns"], "sum of subprocess durations " + name)
    if not partial:
        require(actual == expected, "all required cloud applications")
    spec = accept["systems"]
    require(total + reserved <= Decimal(spec["modal_total_usd"]), "overall reservation")
    require(public + public_reserved <= Decimal(spec["modal_public_usd"]), "public reservation")
    require(data["cap_usd"] == spec["modal_total_usd"], "ledger ceiling")
    if not partial:
        require(not pending and total == Decimal(str(data["total_usd"])), "fully posted ledger")
        require(data["running_containers"] == 0, "final container count")
        latest = recent[-1]["end_ns"] * 1e-9
        require(
            datetime.fromisoformat(data["checked_utc"]).timestamp() >= latest,
            "post-run verification",
        )
    return dict(
        billed=str(total),
        baseline=str(historical),
        increment=str(total - historical),
        public=str(public),
        pending=pending,
        upper=str(total + reserved),
        count=len(seen),
        previous=len(prev),
        containers=data["running_containers"],
        checked=data["checked_utc"],
    )


def collect(partial=False):
    stamp = verify()
    accept = read(PLAN / "acceptance.json")
    public = read(PLAN / "public.json")
    design = read(PLAN / "design.json")
    sources = {
        name: check_application(name, stamp, partial)
        for name in sorted(set(MACHINES.values()) | set(TRAINING.values()))
    }
    lock = read(ROOT / "lock/before.json")
    if not partial:
        after = read(ROOT / "lock/after.json")
        require(
            after["protected"] == lock["protected"] and after["lock_sha256"] == stamp,
            "protection after evaluation",
        )
        require(
            (ROOT / "lock/before.sha256").read_bytes() == (ROOT / "lock/after.sha256").read_bytes(),
            "identical lock files",
        )
    certificate = read(ROOT / "certificate.json")
    require(certificate["lock"] == stamp, "data certificate lock")
    examples = certificate["observations"]
    require(
        examples["name"] == "observations.npz"
        and examples["source"] == design["A"]
        and digest(Path("references") / examples["name"]) == examples["sha256"],
        "portable validation examples",
    )
    require(
        {k: v["sha256"] for k, v in certificate["references"].items()}
        == read(ROOT / "locked-m4/manifest.json")["references"],
        "data certificate references",
    )
    legacy = read(ROOT / "legacy/tests.json")
    require(
        legacy["before"] == legacy["after"] == lock["protected"], "protection before evaluation"
    )
    res = dict(
        certificate=certificate,
        lock=lock,
        ledger=ledger(accept, partial),
        tests={},
        primary={},
        challenge={},
        systems={},
        runs={},
        legacy=legacy["output"].splitlines()[-1],
        partial=partial,
    )
    local = sources["locked-m4"]
    for hw, app in MACHINES.items():
        rows = sources[app]
        for k, result in rows.items():
            if k.startswith("tests_"):
                res["tests"][hw + "/" + k[6:]] = result
        for key, dest in (("parity", "primary"), ("challenge", "challenge")):
            if key in rows:
                require(
                    rows[key]["seed"] == rows[key]["validation_index"] == int(dest == "challenge"),
                    "fixed reference indices",
                )
                res[dest][hw] = check_parity(rows[key], accept, local[key] if hw != "M4" else None)
        if hw == "M4" and "cpu" in rows:
            res["primary"]["CPU"] = check_parity(rows["cpu"], accept, rows["parity"])
        end = accept["systems"]["scale_N"][-1 if hw == "A100" else -2]
        if "n" + str(end) in rows:
            res["systems"][hw] = collect_systems(hw, rows, accept["systems"])
    for key, app in TRAINING.items():
        task = key.split("_")[1]
        keys = [task + "_" + str(i) for i in accept["training"]["seeds"]]
        if all(k in sources[app] for k in keys):
            res["runs"][key] = collect_seeds(
                key, [sources[app][k] for k in keys], accept, design, public
            )
    from range_results import supplementary

    res["range_study"] = supplementary(res, partial)
    from fit_results import replay_record

    res["fitted"] = replay_record(accept, partial)
    from precision_results import revision

    res["precision"] = revision(accept, partial)
    from check_example import installed_records

    res["installed"] = None
    if not partial or all(
        (ROOT / "installed" / (e + ".json")).is_file() for e in ("cpu", "mlx", "metal")
    ):
        res["installed"] = installed_records()
    from input_counts import RECORD
    from input_counts import derive as repeated_inputs

    res["repeated_inputs"] = None
    if not partial or (RECORD.exists() and res["range_study"]):
        res["repeated_inputs"] = repeated_inputs(read(RECORD), certificate["tasks"]["R1"])
    if not partial:
        for hw, dev in res["systems"].items():
            for record in [*dev["rows"], dev["tape"]]:
                require(
                    record["params"] == res["runs"]["L4_A"]["params"], hw + " profile parameters"
                )
        require(
            len(res["tests"]) == 5 and len(set(res["tests"].values())) == 1, "five test engines"
        )
        require(
            len(res["systems"]) == len(MACHINES) and len(res["runs"]) == len(TRAINING),
            "complete hardware and training records",
        )
        require(len(res["primary"]) == 4 and len(res["challenge"]) == 3, "parity coverage")
        require(len({v["params"] for v in res["runs"].values()}) == 1, "parameter count")
    return res


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--partial", action="store_true")
    args = p.parse_args()
    result = collect(args.partial)
    path = Path(".cache/aggregate.json") if args.partial else ROOT / "omega_summary.json"
    write(path, result)
    print(path, sorted(result["systems"]), sorted(result["runs"]), result["ledger"]["upper"])
