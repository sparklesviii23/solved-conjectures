# (c) 2026 Vlad-Andrei Pomirleanu
"""Use unrounded sample statistics for every inequality and rank."""

from statistics import mean, stdev
from plans import SIGMA, LINEAGE, PUBLIC, METHODS, ORDERS
from evidence import require

LABELS = {k: k for k in LINEAGE} | {
    "Omega-Net": "Ω-Net",
    "Omega2-Net": "Ω²-Net",
    "Xi-Net": "Ξ-Net",
    "Sigma-Net": "Σ-Net",
    "Scratch": "R1-Scratch",
}
VARIANTS = dict(
    full="Full",
    raw="Raw matching",
    no_faces="No proposals",
    sheet_zero="Sheet zero",
    no_screw="No screw or torque",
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
    for mode in ("initial", "fitted"):
        for key in ("val", "challenge"):
            for n in (64, 128, 256):
                cell = [q for q in phase["parity"][mode].values() if q["case"] == key + str(n)]
                require(len(cell) == 3)
                rows.append(
                    dict(
                        mode=mode,
                        split=key,
                        n=n,
                        output=max(a["max_output"] for a in cell),
                        gradient=max(a["max_gradient"] for a in cell),
                    )
                )
    return rows


def verdicts(d):
    phase = d["phase"]
    gates = d["criteria"]["gates"]
    last = d["grid"][SIGMA][str(max(ORDERS))]
    a = d["rankings"]["A"]
    r = a["rmsd"][SIGMA]
    q = a["agreement"][SIGMA]
    b = d["rankings"]["D"]["dist"][SIGMA]
    p = phase["summary"]
    rows = d["groups"]["M4_D"][SIGMA]
    ok1 = (r["rank"] == 1 or r["mean"] < gates["rmsd"]) and q["mean"] > gates["agreement"]
    ok2 = b["mean"] < gates["distance"]
    ref = d["contacts"]["R1_grouped"][SIGMA]
    verdict = dict(
        parameters=all(
            d["criteria"]["params_range"][0] <= v["params"] <= d["criteria"]["params_range"][1]
            for t in PUBLIC
            for m in METHODS
            for v in d["groups"]["M4_" + t][m].values()
        ),
        parity=max(p["max_output"], p["max_gradient"]) < gates["phase_relative"]
        and p["mismatches"] == 0,
        capacity=max(v["cap_error"] for v in phase["local"].values()) < gates["capacity"],
        partition=max(v["maximum_ms"] for v in phase["enrichment"].values())
        < gates["partition_ms"],
        a_rmsd=r["mean"] < gates["rmsd"],
        a_design=r["mean"] < gates["rmsd_design"],
        a_rank=r["rank"] == 1,
        a_agreement=q["mean"] > gates["agreement"],
        a_combined=ok1,
        d_floor=all(v["below_floor"] == 0 for v in rows.values()),
        d_distance=ok2,
        d_design=b["mean"] < gates["distance_design"],
        d_rank=b["rank"] == 1,
        joint=ok1 and ok2,
        first_both=r["rank"] == b["rank"] == 1,
        forward=last["ms"] < gates["forward_ms"],
        step=last["step_peak_bytes"] < gates["step_bytes"],
        r1_hit=ref["hits"] > 0,
        r1_above=ref["hits"] > ref["uniform_hits"],
    )
    return {k: "PASS" if v else "FAIL" for k, v in verdict.items()}


def finish(d):
    d.update(rankings=rankings(d["groups"]), parity_rows=parity_rows(d["phase"]))
    d["verdicts"] = verdicts(d)
    return d
