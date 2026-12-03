#!/usr/bin/env python3
"""Solve and verify a finite cover of the mean-label-weight interval."""

import argparse
import json
import statistics
from fractions import Fraction
from pathlib import Path
from unittest.mock import patch

import model_v2
import solve_v2
from verify_flag_sos_v2 import (
    BRANCH_FORMAT,
    MAX_MEAN_WEIGHT,
    MIN_MEAN_WEIGHT,
    VerificationError,
    branch_model,
    check_branch_certificate,
    rationalized_dual,
)


def without_polar(model):
    """Keep weight branches independent of polar-polynomial auxiliary atoms."""
    def has_polar(expression):
        return any(
            tag in {"pu", "pr", "pc"}
            for name in expression
            for tag, *_ in model["monomials"].get(name, ())
        )

    return {
        **model,
        "equalities": {
            name: expression for name, expression in model["equalities"].items()
            if not name.startswith("7b-") and not has_polar(expression)
        },
        "blocks": {
            name: matrix for name, matrix in model["blocks"].items()
            if not name.startswith("7b-") and not any(has_polar(e) for line in matrix for e in line)
        },
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--visibility", type=Fraction, required=True)
    parser.add_argument("--stage", choices=("combined-tight-geometry", "combined-tight"), default="combined-tight-geometry")
    parser.add_argument("--count", type=int, default=16)
    parser.add_argument("--focus-first", action="store_true", help="Use half the branches below mean weight 1/8")
    parser.add_argument("--executable", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if not 1 <= args.count <= 128:
        parser.error("count must be between 1 and 128")
    executable = args.executable.resolve(strict=True)

    model = model_v2.build_model(args.visibility, args.stage)
    geometry_only = args.stage.endswith("-geometry")
    solver_model = without_polar(model) if geometry_only else model
    if args.focus_first and args.count < 2:
        parser.error("focus-first requires at least two branches")
    segments = [(MIN_MEAN_WEIGHT, MAX_MEAN_WEIGHT, args.count)]
    if args.focus_first:
        middle = Fraction(1, 8)
        segments = [
            (MIN_MEAN_WEIGHT, middle, args.count // 2),
            (middle, MAX_MEAN_WEIGHT, args.count - args.count // 2),
        ]
    intervals = [
        (left + i * (right - left) / count, left + (i + 1) * (right - left) / count)
        for left, right, count in segments
        for i in range(count)
    ]
    branches, reports = [], []
    for lower, upper in intervals:
        selected = branch_model(solver_model, lower, upper)
        # The solver and exporter consume the same authenticated affine rows.
        with patch.object(solve_v2, "build_model", return_value=selected):
            metrics, primal, numeric = solve_v2.solve(executable, args.visibility, args.stage, 12000, 1e-9)
        report = {
            **metrics,
            "lower": str(lower),
            "upper": str(upper),
            "mean_weight": primal.get("p0"),
            "second_independent_weight": primal.get("p0*p1"),
        }
        if metrics["status"] == "separator":
            branches.append({
                "lower": str(lower),
                "upper": str(upper),
                "dual": rationalized_dual(numeric, selected, 21),
            })
        print(f"[{lower}, {upper}] {metrics['status']} ({metrics['milliseconds']:.1f} ms)", flush=True)
        reports.append(report)

    args.output.mkdir(parents=True, exist_ok=True)
    report = {
        "stage": args.stage,
        "visibility": str(args.visibility),
        "median_milliseconds": statistics.median(item["milliseconds"] for item in reports),
        "branches": reports,
    }
    if len(branches) == args.count:
        certificate = {"format": BRANCH_FORMAT, "v": str(args.visibility), "stage": args.stage, "branches": branches}
        try:
            results = check_branch_certificate(certificate, model)
        except VerificationError as error:
            report["verification_error"] = str(error)
        else:
            report["exact_minimum_margin"] = str(min(result.margin for result in results))
            (args.output / "certificate.json").write_text(json.dumps(certificate, indent=2) + "\n", encoding="utf-8")
    (args.output / "progression.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    return 0 if "exact_minimum_margin" in report else 1


if __name__ == "__main__":
    raise SystemExit(main())
