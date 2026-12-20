# (c) 2026 Vlad-Andrei Pomirleanu
"""Use unrounded sample statistics for every inequality and rank."""

from statistics import mean, stdev
from register import THETA, LINEAGE, PUBLIC, METHODS, ORDERS
from evidence import require

LABELS = {k: k for k in LINEAGE} | {
    "Omega-Net": "Ω-Net",
    "Omega2-Net": "Ω²-Net",
    "Xi-Net": "Ξ-Net",
    "Sigma-Net": "Σ-Net",
    "Theta-Net": "Θ-Net",
    "Scratch": "R1-Scratch",
}
VARIANTS = dict(
    full="Full",
    no_weld="No coaxial holonomy",
    no_shift="No chiral screw shift",
    old_modes="No thermodynamic ensemble",
    disjoint="Disjoint selection",
    sheet_zero="Sheet zero",
)
ENGINES = dict(metal="M4 Pro Metal", mlx="MLX CPU", cpu="PyTorch CPU")


def series(group, model, key):
    return [v[key] for v in group[model].values()]


def estimates(group, metric, reverse=False):
    rows = {}
    for model in group:
        values = series(group, model, metric)
        rows[model] = dict(
            n=len(values), mean=mean(values), sd=stdev(values) if len(values) > 1 else None
        )
    for row in rows.values():
        row["rank"] = 1 + sum(
            (x["mean"] > row["mean"] if reverse else x["mean"] < row["mean"]) for x in rows.values()
        )
    return rows


def rankings(groups):
    ranks = {}
    for task, metrics in {
        "A": ("rmsd", "agreement", "overlap"),
        "D": ("dist", "sq"),
        **{t: ("rmsd", "mae", "agreement", "bond", "reflected", "overlap") for t in PUBLIC},
    }.items():
        group = groups["M4_" + task]
        ranks[task] = {m: estimates(group, m, m == "agreement") for m in metrics}
    return ranks


def parity_rows(phase):
    rows = []
    from compare import CASES

    for mode in ("initial", "fitted"):
        for case in CASES:
            cell = [q for q in phase["parity"][mode].values() if q["case"] == case]
            require(len(cell) == 3)
            rows.append(
                dict(
                    mode=mode,
                    case=case,
                    output=max(a["max_output"] for a in cell),
                    gradient=max(a["max_gradient"] for a in cell),
                )
            )
    return rows


def decisions(d):
    import operator
    import math

    ops = {"<": operator.lt, ">": operator.gt, "≤": operator.le, "≥": operator.ge, "=": operator.eq}
    phase = d["phase"]
    p = phase["summary"]
    cfg = d["criteria"]
    g = cfg["gates"]
    last = d["grid"][THETA][str(max(ORDERS))]
    rows = {}

    def add(key, text, number, op, limit):
        require(math.isfinite(number) and math.isfinite(limit), "Nonfinite verdict")
        rows[key] = dict(
            condition=text,
            observed=number,
            operator=op,
            limit=limit,
            verdict="PASS" if ops[op](number, limit) else "FAIL",
        )

    def joint(key, text, keys):
        passed = sum(rows[m]["verdict"] == "PASS" for m in keys)
        add(key, text, passed, "=", len(keys))
        rows[key]["depends"] = list(keys)

    add("parameters_low", "Neural parameter count", cfg["params"], "≥", cfg["params_range"][0])
    add(
        "parameters_high",
        "Count with calibration scalars",
        cfg["total"],
        "≤",
        cfg["params_range"][1],
    )
    add("tests", "Complete test suite", p["tests"], "≥", len(ENGINES) * sum(g["tests"]))
    add("output", "Maximum relative output error", p["max_output"], "<", g["phase_relative"])
    add("gradient", "Maximum relative gradient error", p["max_gradient"], "<", g["phase_relative"])
    add("repeat", "Nonidentical repeats", p["mismatches"], "=", 0)
    local = list(phase["local"].values())
    add("updates", "Multitask fitted updates", p["updates"], "≥", g["train_updates"])
    add("cross", "Backend pairs", p["comparisons"], "≥", g["parity_count"])
    add(
        "patterns",
        "Subnormal words per backend",
        min(r["subnormals"]["count"] for r in local),
        "=",
        g["patterns"],
    )
    add(
        "subnormal",
        "Subnormal bit errors",
        sum(r["subnormals"]["bit_errors"] for r in local),
        "=",
        0,
    )
    add(
        "targets",
        "Target perturbations per backend",
        min(r["scramble_cases"] for r in local),
        "=",
        g["target_cases"],
    )
    add(
        "changes",
        "Changed preprocessing and prediction bits",
        sum(r["changed_bits"] for r in local),
        "=",
        0,
    )
    add("rank", "Minimum mode rank", d["folds"]["fields"]["rank"], "≥", g["rank_min"])
    add("patch", "Planted patch size", min(r["patch"]["plaques"] for r in local), "=", 4)
    add(
        "patch_max",
        "Planted maximum distance (Å)",
        max(max(r["patch"]["distances"]) for r in local),
        "<",
        7.5,
    )
    add(
        "capacity",
        "Capped dense-reference error",
        max(t["cap_error"] for t in local),
        "<",
        g["capacity"],
    )
    for k in ("partition", "modes"):
        add(
            k,
            ("Partition" if k == "partition" else "Mode field") + " worst per-input median (ms)",
            max(r["timing"][k]["worst_median_ms"] for r in local),
            "<",
            g[k + "_ms"],
        )

    def metric(task, key):
        return d["rankings"][task][key][THETA]["mean"]

    def rank(task, key):
        return d["rankings"][task][key][THETA]["rank"]

    add("a_rmsd", "A RMSD, previous threshold", metric("A", "rmsd"), "<", g["rmsd"])
    add("a_vs", "A RMSD, reference threshold", metric("A", "rmsd"), "<", g["rmsd_vs"])
    add("a_design", "A RMSD, design target", metric("A", "rmsd"), "<", g["rmsd_design"])
    add("a_rank", "A RMSD rank", rank("A", "rmsd"), "=", 1)
    add("a_agree", "A agreement", metric("A", "agreement"), ">", g["agreement"])
    add(
        "a_prior",
        "A agreement, earlier target",
        metric("A", "agreement"),
        "≥",
        g["agreement_early"],
    )
    joint("a_joint", "A joint target", ["a_design", "a_rank", "a_agree"])
    add(
        "d_violations",
        "D squared-distance floor violations",
        sum(z["below_floor"] for z in d["groups"]["M4_D"][THETA].values()),
        "=",
        0,
    )
    for k, op, field, title in (
        ("lower", ">", "rank_lower", "lower reference"),
        ("distance", "<", "distance", "ceiling"),
        ("design", "<", "distance_design", "design"),
        ("early", "≤", "distance_early", "earlier target"),
        ("best", "<", "distance_previous", "preceding threshold"),
    ):
        add("d_" + k, "D distance error, " + title, metric("D", "dist"), op, g[field])
    add("d_rank", "D distance rank", rank("D", "dist"), "=", 1)
    add("d_top", "D top two", rank("D", "dist"), "≤", 2)
    joint("joint", "Unified accuracy", ["a_joint", "d_design", "d_violations"])
    joint("first", "Both leading mean errors", ["a_rank", "d_rank"])
    for t, name in (("R1", "Entry"), ("R1_grouped", "Grouped")):
        r = d["contacts"][t][THETA]
        add(t + "_hits", name + " R1 hits", r["hits"], "≥", 1)
        add(t + "_excess", name + " R1 hits above uniform", r["hits"], ">", r["uniform_hits"])
    for key, op, label in (("rmsd", "≤", "RMSD (Å)"), ("agreement", "≥", "agreement")):
        add("R1_" + key, "R1 " + label, metric("R1", key), op, g["R1_" + key])
        add("R1_" + key + "_rank", "R1 " + label + " rank", rank("R1", key), "=", 1)
    add("R1_mirror", "R1 reflection fraction", metric("R1", "reflected"), "≤", g["R1_mirror"])
    add(
        "Scratch_mirror",
        "Scratch reflection fraction",
        metric("Scratch", "reflected"),
        "<",
        g["Scratch_mirror"],
    )
    table = d["contacts"]["Scratch_grouped"]
    for k, title in (("hits", "hits"), ("f1", "F1")):
        row = table[THETA]
        add(
            "scratch_" + k,
            "Grouped Scratch " + title + " against uniform",
            row[k],
            ">",
            row["uniform_" + k],
        )
        add(
            "scratch_best_" + k,
            "Grouped Scratch " + title + " against best reference",
            row[k],
            ">",
            max(table[q][k] for q in METHODS[:-1]),
        )
    for k, label in (("rmsd", "RMSD"), ("bond", "bond MAE")):
        add("R2_" + k, "R2 " + label + " (Å)", metric("R2", k), "≤", g["R2_" + k])
        add("R2_" + k + "_rank", "R2 " + label + " rank", rank("R2", k), "=", 1)
    for k, label in (
        ("forward_ms", "Forward (ms)"),
        ("forward_early", "Forward, earlier target (ms)"),
        ("forward_goal", "Forward, design goal (ms)"),
    ):
        add(k, label, last["ms"], "<", g[k])
    add("step", "Optimizer step (ms)", last["step_ms"], "<", g["step_ms"])
    add(
        "peak",
        "Peak optimizer memory (GB)",
        last["step_peak_bytes"] / 1.0e9,
        "<",
        g["step_bytes"] / 1.0e9,
    )
    add(
        "peak_early",
        "Peak optimizer memory, earlier target (GB)",
        last["step_peak_bytes"] / 1.0e9,
        "<",
        g["step_early"] / 1.0e9,
    )
    for key, name in (("ms", "Forward"), ("step_ms", "Optimizer")):
        add(
            "slope_" + key,
            name + " time exponent",
            d["slopes"][THETA][key]["slope"],
            "≤",
            g["alpha"],
        )
    add("jobs", "Isolated measured jobs", d["execution"]["processes"], "=", len(cfg["schedule"]))
    add("negative", "In-memory corruption rejections", len(d["negative"]), "≥", g["negative_min"])
    add(
        "restore",
        "Restored model states",
        d["restore"]["checkpoints"],
        "=",
        len(cfg["seeds"]) * len(cfg["budgets"]),
    )
    add("delta", "Changed restored coordinate arrays", d["restore"]["changed"], "=", 0)
    add("charge", "Remote charges (USD)", d["execution"]["charge_usd"], "=", cfg["charge_usd"])
    add("blocked", "Attempts to use external services", d["execution"]["blocked"], "=", 0)
    add(
        "watchdog",
        "Combined high water (GB)",
        d["execution"]["combined_peak"] / 1.0e9,
        "≤",
        cfg["active_bytes"] / 1.0e9,
    )
    return rows


def finish(d):
    d.update(rankings=rankings(d["groups"]), parity_rows=parity_rows(d["phase"]))
    d["verdicts"] = decisions(d)
    d["counts"] = {
        k: sum(z["verdict"] == k for z in d["verdicts"].values()) for k in ("PASS", "FAIL")
    }
    return d
