# (c) 2026 Vlad-Andrei Pomirleanu
"""Thresholds are evaluated on unrounded measurements."""

import operator
import math
from verify_xi import read, require


def verdicts(summary):
    cfg = read("protocol/acceptance.json")
    design = read("protocol/design.json")
    out = []

    def test(hw, task, metric, x, sign, y):
        require(math.isfinite(y) and (x is None or math.isfinite(x)))
        passed = x is not None and {
            "<": operator.lt,
            ">": operator.gt,
            "≥": operator.ge,
            "≤": operator.le,
        }[sign](x, y)
        out.append(
            dict(
                hardware=hw,
                task=task,
                criterion=metric,
                value=x,
                comparison=sign,
                limit=y,
                verdict="PASS" if passed else "FAIL",
            )
        )

    for hw in ("M4", "L4"):
        a = summary["statistics"][hw + "_A"]["Xi-Net"]
        d = summary["statistics"][hw + "_D"]
        test(hw, "A", "RMSD at the Ω-Net reference", a["rmsd"]["mean"], "<", cfg["A"]["omega_rmsd"])
        test(
            hw,
            "A",
            "RMSD at the Pairmixer reference",
            a["rmsd"]["mean"],
            "<",
            cfg["A"]["pairmixer_rmsd"],
        )
        test(hw, "A", "Agreement", a["agreement"]["mean"], ">", cfg["A"]["agreement"])
        if hw == "L4":
            peak = max(x["peak_mib"] for x in summary["groups"][hw + "_A"]["Xi-Net"].values())
            test(hw, "A", "Maximum training peak in MiB", peak, "<", cfg["A"]["peak_mib"])
        test(
            hw,
            "D",
            "D1 squared error floor",
            d["Xi-Net"]["sq"]["mean"],
            "≥",
            design["thresholds"]["floors"]["rigorous_sq_floor"],
        )
        test(hw, "D", "D2 distance error", d["Xi-Net"]["dist"]["mean"], "≤", cfg["D"]["near"])
        test(
            hw,
            "D",
            "D3 distance error against Dense",
            d["Xi-Net"]["dist"]["mean"],
            "<",
            d["Dense"]["dist"]["mean"],
        )
        test(hw, "D", "Distance error target", d["Xi-Net"]["dist"]["mean"], "<", cfg["D"]["target"])
    for task in ("R1", "R2"):
        a = summary["statistics"]["L4_" + task]["Xi-Net"]
        for name, label in (
            ("rmsd", "Rigid RMSD (Å)"),
            ("agreement", "Agreement"),
            ("reflected", "Reflection fraction"),
            ("mae", "Pair MAE (Å)"),
            ("bond", "Bond MAE (Å)"),
            ("step_ms", "Mean update time (ms)"),
        ):
            if name in cfg[task]:
                field = "step_mean_ms" if name == "step_ms" else name
                test(
                    "L4",
                    task,
                    label,
                    a[field]["mean"],
                    ">" if name == "agreement" else "<",
                    cfg[task][name],
                )
        steps = min(x["steps"] for x in summary["groups"]["L4_" + task]["Xi-Net"].values())
        test("L4", task, "Minimum updates across seeds", steps, ">", cfg[task]["steps"])
    full = summary["grids"]["A100-80GB"]["Xi-Net"][str(cfg["scaling"]["end"]["A100-80GB"])]
    test(
        "A100-80GB",
        "Scaling",
        "Forward time (ms)",
        full.get("ms"),
        "<",
        cfg["scaling"]["target_ms"],
    )
    return out
