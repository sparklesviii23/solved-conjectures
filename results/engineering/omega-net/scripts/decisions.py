"""Compute directional comparisons and numerical verdicts before formatting."""

import math
import operator
import re

from collect import PLAN, TRAINING, read, require, summary

OPERATORS = {
    "<": operator.lt,
    ">": operator.gt,
    "≤": operator.le,
    "≥": operator.ge,
    "=": operator.eq,
}
LOWER = {"rmsd", "dist", "sq", "mae", "overlap", "bond", "peak_mib", "latency_ms", "step_mean_ms"}
FIELDS = {
    "A": ["rmsd", "agreement", "contacts", "overlap"],
    "D": ["dist", "sq"],
    "R1": ["rmsd", "agreement", "tm", "contacts", "overlap"],
    "R2": ["rmsd", "mae", "bond", "overlap"],
}


def archived():
    spec = read(PLAN / "acceptance.json")
    data = read(PLAN / "benchmarks.json")
    for group in TRAINING:
        for model in spec["publication"]["controls"]:
            b = data[group][model]
            require(b["seeds"] == spec["training"]["seeds"], group + " " + model + " seeds")
            for key, stat in b.items():
                if not isinstance(stat, dict):
                    continue
                require(len(stat["values"]) == len(b["seeds"]), group + " " + key)
                computed = summary(stat["values"])
                for name in ("mean", "sd"):
                    require(
                        math.isclose(computed[name], stat[name], abs_tol=1e-10),
                        group + " " + model + " " + key + " " + name,
                    )
            b["step_mean_ms"] = summary(
                1000 * t / n
                for t, n in zip(b["seconds"]["values"], b["steps"]["values"], strict=True)
            )
    return data


def comparison(omega, reference, field):
    result = omega["mean"] - reference["mean"]
    sign = -1 if field in LOWER else 1
    diffs = [v - r for v, r in zip(omega["values"], reference["values"], strict=True)]
    return dict(
        delta=result,
        better=sign * result > 0,
        tied=result == 0,
        seed_deltas=diffs,
        seed_wins=sum(sign * v > 0 for v in diffs),
    )


def history():
    data = read(PLAN / "kbc_parity.json")
    protocol = read(PLAN / "design.json")["acceptance"]
    original = data["protocol"]["threshold"]
    invariants = int(re.search(r"(\d+) passed", data["audit"]["output"])[1])
    require(
        data["audit"]["exit_code"] == 0 and invariants == protocol["invariants"],
        "archived CUDA invariant count",
    )
    rows = {}
    for n, r in data["parity_cuda"].items():
        out = r["outputs"]
        sens = data["sensitivity"][n]
        repeat = [sens[tag]["gradient"] for tag in ("repeat", "repeat_b", "repeat_c")]
        floor = [
            sens[tag]["witness"]["minimum_common_error"]
            for tag in ("repeat", "repeat_b", "repeat_c")
        ]
        pair = max(out["dP"], out["dE"])
        forward = max(out["X"], out["distances"])
        gradient = max(r["gradients"].values())
        strict = max(pair, forward, gradient) < original
        require(r["passed"] == strict, "archived parity decision " + n)
        rows[n] = dict(
            pair=pair,
            forward=forward,
            gradient=gradient,
            repeats=repeat,
            floor=floor,
            pivot=data["solver_control"][n]["pivot_inverse"],
            original=strict,
            revised=pair < protocol["pair"] and forward < protocol["forward"],
        )
    verdicts = read(PLAN / "kbc_summary.json")["decisions"]
    require(len({row["key"] for row in verdicts}) == len(verdicts), "archived criteria")
    return dict(
        original=original,
        revised=protocol,
        invariants=invariants,
        parity=rows,
        verdicts=verdicts,
        passed=sum(v["passed"] for v in verdicts),
    )


def derive(s):
    spec = read(PLAN / "acceptance.json")
    base = archived()
    design = read(PLAN / "design.json")
    systems = spec["systems"]
    trials = []
    pairs = {}

    def test(group, name, value, relation, limit, unit=""):
        require(math.isfinite(value) and math.isfinite(limit), "finite verdict inputs")
        trials.append(
            dict(
                group=group,
                name=name,
                value=value,
                relation=relation,
                limit=limit,
                unit=unit,
                passed=OPERATORS[relation](value, limit),
            )
        )

    for cohort in ("primary", "challenge"):
        for device, entry in s[cohort].items():
            items = list(entry["rows"].values())
            test(
                cohort,
                device + " repeat mismatches",
                sum(not v["identical"] for v in items),
                "=",
                0,
            )
            if device == "M4":
                continue
            gate = spec["parity"]["relative_error_strict"]
            test(cohort, device + " output", max(v["max_output"] for v in items), "<", gate)
            test(cohort, device + " gradient", max(v["max_gradient"] for v in items), "<", gate)
            test(
                cohort,
                device + " discrete mismatches",
                sum(not v["index_equal"] for v in items),
                "=",
                0,
            )
            require(
                all(
                    v["strict"]
                    == (max(v["max_output"], v["max_gradient"]) < gate and v["index_equal"])
                    for v in items
                ),
                device + " " + cohort + " observed parity consistency",
            )
    if "L4" in s["systems"]:
        for n, b in s["systems"]["L4"]["small"].items():
            order = str(n)
            for tag, z in (("live", b["live"]), ("replay", b["replay"])):
                forward = z["ms"] if tag == "live" else z["forward"]["median_ms"]
                step = z["step_ms"] if tag == "live" else z["step"]["median_ms"]
                group = "L4 " + tag
                test(
                    group,
                    "N = " + order + " forward",
                    forward,
                    "<",
                    systems["forward_ms_strict"],
                    "ms",
                )
                test(group, "N = " + order + " step", step, "<", systems["step_ms_strict"], "ms")
                if int(n) == min(systems["small_N"]):
                    test(
                        group,
                        "N = " + order + " tighter step",
                        step,
                        "<",
                        systems["step20_ms_strict"],
                        "ms",
                    )
    for key, run in s["runs"].items():
        task = run["task"]
        metrics = run["metrics"]
        reference = base[key]["KBC-Net"]
        comparisons = {}
        for model in spec["publication"]["controls"]:
            comparisons[model] = {
                f: comparison(metrics[f], base[key][model][f], f) for f in FIELDS[task]
            }
        pairs[key] = comparisons
        if task == "D":
            t = design["thresholds"]
            test(
                key,
                "D1 squared error",
                metrics["sq"]["mean"],
                "≥",
                t["floors"]["rigorous_sq_floor"],
            )
            test(
                key,
                "D2 distance error",
                metrics["dist"]["mean"],
                "≤",
                t["near"] * t["floors"]["smacof_dist"],
            )
            test(
                key,
                "D3 distance vs Dense",
                metrics["dist"]["mean"],
                "<",
                base[key]["Dense"]["dist"]["mean"],
            )
        else:
            for model in ("KBC-Net", "Dense", "Pairmixer"):
                test(
                    key,
                    "RMSD vs " + model,
                    metrics["rmsd"]["mean"],
                    "<",
                    base[key][model]["rmsd"]["mean"],
                    "Å" if task.startswith("R") else "",
                )
        if key == "L4_A":
            peak = metrics["peak_mib"]["mean"]
            test(key, "training peak", peak, "≤", systems["memory_MiB_max"], "MiB")
            test(
                key,
                "peak reduction",
                reference["peak_mib"]["mean"] / peak,
                ">",
                systems["memory_factor_min"],
                "×",
            )
        if key == "L4_R1":
            test(
                key,
                "recall vs KBC-Net",
                metrics["contacts"]["mean"],
                ">",
                reference["contacts"]["mean"],
            )
        if key in ("L4_R1", "L4_R2"):
            cost = metrics["step_mean_ms"]["mean"]
            test(key, "actual training step", cost, "<", systems["step_ms_strict"], "ms")
            test(
                key,
                "step speed ratio",
                reference["step_mean_ms"]["mean"] / cost,
                ">",
                systems["relative_step_factor_min"],
                "×",
            )
    return dict(checks=trials, comparisons=pairs, history=history())
