# (c) 2026 Vlad-Andrei Pomirleanu
"""Seed statistics, conditional controls and scaling estimates."""

import math, json
import numpy as np
from pathlib import Path
from collections import defaultdict, Counter
from verify_omega2 import require, read


def counts(rows):
    hits = calls = pairs = cases = 0
    expected = 0.0
    log_none = 0.0
    for r in rows:
        n = r["N"]
        e = max(n - 12, 0) * max(n - 11, 0) // 2
        h, c, p = r["hits"], r["called"], r["pairs"]
        require(
            e == r["eligible"]
            and 0 <= h <= min(c, p)
            and c + p - h <= e
            and r["false_positive"] == c - h
        )
        hits += h
        calls += c
        pairs += p
        cases += int(h > 0)
        if e:
            expected += p * c / e
        if c + p > e:
            log_none = -math.inf
        else:
            log_none += sum(math.log1p(-p / (e - j)) for j in range(c))
    return dict(
        hits=hits,
        calls=calls,
        pairs=pairs,
        fp=calls - hits,
        cases_hit=cases,
        precision=hits / calls if calls else None,
        recall=hits / pairs if pairs else None,
        uniform_hits=expected,
        uniform_none=math.exp(log_none),
    )


def reduce_run(r):
    task = r["task"]
    rows = r["rows"]
    require(
        r["split"] == "test"
        and r["steps"] > 0
        and rows
        and r["seconds"] >= r["budget"] == read("protocol/design.json")["budgets"][task]
    )
    keys = {
        "A": ["rmsd", "agreement", "contacts", "overlap", "reflected"],
        "D": ["sq", "dist"],
        "R1": ["rmsd", "agreement", "tm", "overlap", "reflected"],
        "R2": ["rmsd", "bond", "mae", "overlap", "reflected"],
    }[task]
    out = {k: float(np.mean([x[k] for x in rows])) for k in keys + ["latency_ms"]}
    out.update(steps=r["steps"], step_mean_ms=r["timings"]["mean_ms"], peak_mib=r["peak_mib"])
    if task == "R1":
        out.update(counts(rows))
    return out


def collect():
    from release_gate import verify

    stamp = verify()
    groups = defaultdict(dict)
    grids = defaultdict(dict)
    gaps = []
    ablations = {}
    distinct = {}
    for path in sorted(Path("protocol").glob("locked-*.json"))+sorted(Path("analysis/retry").glob("locked-*.json"))+sorted(Path("analysis/r2").glob("locked-*.json"))+sorted(Path("analysis/large").glob("locked-*.json")):
        plan = read(path)
        root = Path("results", path.stem)
        hw = plan["gpu"]
        if hw != "M4" and root.exists():
            require(
                read(root / "manifest.json")["lock_sha256"] == stamp
                and read(root / "plan.json") == plan
            )
        for key, args, _ in plan["commands"]:
            file = root / (key + ".json")
            if not file.exists() or read(file)["status"] != "complete":
                gaps.append(str(file))
                continue
            env = read(file)
            require(env["key"] == key and (hw != "M4" or env["stamp"] == stamp))
            r = env["payload"]
            if args[0] == "omega2.profile":
                require(int(args[2]) == r["N"])
                grids[hw][r["N"]] = r
                if r["status"] != "complete":
                    gaps.append(str(file))
                continue
            seed = r["seed"]
            require(
                r["task"] == args[2]
                and seed == int(args[3])
                and r["model"] == (args[-1] if plan["holdout"] else "Omega2-Net")
            )
            task = "Holdout" if plan["holdout"] else r["task"]
            label = hw + "_" + task
            model = r["model"].replace("Omega2-Net", "Ω²-Net").replace("Omega-Net", "Ω-Net")
            row = reduce_run(r)
            groups[label].setdefault(model, {})[seed] = row
            if r["task"] == "R1":
                bins = defaultdict(list)
                for x in r["rows"]:
                    bins[x["input_digest"]].append(x)
                distinct[f"{label}/{model}/{seed}"] = {
                    k: dict(n=len(v), **counts(v)) for k, v in bins.items()
                }
            if "--controls" in args:
                ctrl = r["validation_controls"]
                require(
                    set(ctrl)
                    == {"full", "omit_schur", "omit_sink", "omit_sheets", "omit_chiral", "omit_pad"}
                )
                ablations[label] = {
                    k: dict(
                        rmsd=float(np.mean([x["rmsd"] for x in rows])),
                        sheets=dict(Counter(x["sheet"] for x in rows)),
                    )
                    for k, rows in ctrl.items()
                }
    for file in sorted(Path("results/extended").glob("n*.json")):
        r=read(file)
        n=r["N"]
        if r["status"]=="complete":
            original=grids["M4"][n]
            require(original["status"]=="preflight limit" and "step_ms" not in original)
            original.update({k:v for k,v in r.items() if k.startswith("step_")})
            original["update_source"]=str(file)
    slopes = {}
    for hw, grid in grids.items():
        slopes[hw] = {}
        for field in ("ms", "peak_bytes", "step_ms", "step_peak_bytes"):
            pairs = [(n, r[field]) for n, r in sorted(grid.items()) if n >= 2048 and r.get(field)]
            if len(pairs) >= 2:
                slopes[hw][field] = float(np.polyfit(*np.log(np.array(pairs).T), 1)[0])
    return dict(
        groups=groups, grids=grids, gaps=gaps, ablations=ablations, distinct=distinct, slopes=slopes
    )


def report(write=False):
    s = collect()
    dest = Path("results/combined.json")
    text = json.dumps(s, indent=2, allow_nan=False, ensure_ascii=False)
    if write:
        dest.write_text(text)
    require(dest.read_text() == text)
    base = read("protocol/controls.json")
    t = read("protocol/design.json")["thresholds"]
    lines = [
        "",
        "## Locked evaluations and separately recorded retries",
        "",
        "[Per-input groups, validation controls, individual seeds and timing records](results/combined.json). Each ratio uses the calls within one seed. The uniform control samples without replacement at the observed call count for each case. The probability of zero hits assumes independent samples across cases.",
        "",
    ]

    def fmt(x):
        return "—" if x is None else f"{x:.6g}"

    def table(headers, rows):
        lines.extend(["| " + " | ".join(headers) + " |", "|" + "---|" * len(headers)])
        for row in rows:
            lines.append("| " + " | ".join(map(str, row)) + " |")
        lines.append("")

    for label, models in s["groups"].items():
        lines.append("### " + label.replace("_", " · ") + "\n")
        rows = []
        for model, seeds in models.items():
            for seed, r in seeds.items():
                rows.append([model, seed, *map(fmt, r.values())])
        table(["Method", "Seed", *r], rows)
        if label not in base:
            continue
        means = {
            k: float(np.mean([x[k] for x in seeds.values()]))
            for k in r
            if all(x[k] != None for x in seeds.values())
        }
        fields = [
            k
            for k in means
            if any(isinstance(v.get(k), dict) and "mean" in v[k] for v in base[label].values())
        ]
        table(
            ["Method", *fields],
            [
                [m, *[fmt(v[k].get("mean")) if isinstance(v.get(k), dict) else "—" for k in fields]]
                for m, v in base[label].items()
            ]
            + [["Ω²-Net", *[fmt(means[k]) for k in fields]]],
        )
        if len(seeds) != 3:
            continue
        tests = {}
        if label.endswith("_D"):
            tests = {
                "D1": means["sq"] >= t["floors"]["rigorous_sq_floor"],
                "D2": means["dist"] <= t["near"] * t["floors"]["smacof_dist"],
                "D3": means["dist"] < base[label]["Dense"]["dist"]["mean"],
                "Distance below KBC-Net": means["dist"] < base[label]["KBC-Net"]["dist"]["mean"],
            }
        if label == "L4_A":
            tests = {
                "All peaks below 350 MiB": max(x["peak_mib"] for x in seeds.values()) < 350,
                "RMSD below Pairmixer": means["rmsd"] < base[label]["Pairmixer"]["rmsd"]["mean"],
            }
        if tests:
            table(
                ["Criterion", "Verdict"], [[k, "PASS" if v else "FAIL"] for k, v in tests.items()]
            )
    lines += [
        "### Scaling",
        "",
        "The fit uses log time or log bytes against log order from 2,048 onward. Each fit uses available positive observations.",
        "",
    ]
    table(
        ["Path", "Forward α", "Forward β", "Update α", "Update β"],
        [
            [k, *[fmt(v.get(f)) for f in ("ms", "peak_bytes", "step_ms", "step_peak_bytes")]]
            for k, v in s["slopes"].items()
        ],
    )
    table(
        ["Validation", "Variant", "RMSD", "Sheet counts"],
        [
            [k, name, fmt(v["rmsd"]), str(v["sheets"])]
            for k, variants in s["ablations"].items()
            for name, v in variants.items()
        ],
    )
    if Path("results/holdout.json").exists():
        h = read("results/holdout.json")
        require(
            __import__("hashlib").sha256(Path(".cache/holdout.pkl").read_bytes()).hexdigest()
            == h["sha256"]
        )
        split = read("protocol/holdout_draft.json")
        require(
            all(split[g][key] == seq for g, v in h["included"].items() for key, seq in v.items())
        )
        lines += [
            "The fresh split passed the overlap check."
            if h["overlap"]
            else "The fresh split failed the overlap check. No replacement was made.",
            str({g: len(v) for g, v in h["included"].items()}),
            "",
        ]
    lines+=["### Scope and failed runs","",
        "The original L4 clocks exclude preprocessing. The retry stores copies of prepared training observations in host memory. No training example remains in a device cache between calls except the active graph buffers. The loss, model, scoring, update clocks and seeds are unchanged. The supplementary plans have a separate digest in results/retry.sha256.",
        "",
        "The original Apple profile stops optimizer measurements above order 512. The supplemental profile removes that order cutoff. The same memory guard stopped execution at order 8,192. The Apple update slopes use two points. They do not establish an asymptotic law.",
        "",
        "The following list retains the original absent or truncated records even when a separate run supplies a measurement. The holdout has no qualifying split. The test case cannot support a four-method comparison.",""]
    if s["gaps"]:
        lines += ["### Missing or incomplete records", "", *["- " + v for v in s["gaps"]], ""]
    return "\n".join(lines)
