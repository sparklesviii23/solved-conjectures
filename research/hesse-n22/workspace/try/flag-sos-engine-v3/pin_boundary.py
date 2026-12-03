#!/usr/bin/env python3
"""Try exact four-coordinate primal witnesses from an open adaptive leaf."""

from argparse import ArgumentParser
from decimal import Decimal
from fractions import Fraction
from pathlib import Path
import json
import sys

sys.dont_write_bytecode = True
from pinned_diagnostic import run_solver
from model_v3 import base_model, build_model, global_box
from verify_flag_sos_v2 import VerificationError, check_primal, project_primal
from run_adaptive import write_json


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("boundary", type=Path)
    parser.add_argument("--visibility", type=Fraction)
    parser.add_argument("--solver", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    diagnostic = json.loads(args.boundary.read_text(), parse_float=Decimal)
    v = args.visibility if args.visibility is not None else Fraction(diagnostic["v"])
    mode = diagnostic["mode"]
    base = base_model(v, mode)
    means = [Fraction(diagnostic["means"][name]) for name in base["coordinates"]]
    for denominator in (100, 1000, 10_000, 100_000, 1_000_000):
        point = [min(max(value.limit_denominator(denominator), lower), upper)
                 for value, (lower, upper) in zip(means, global_box(v), strict=True)]
        box = tuple((value, value) for value in point)
        metrics, primal, _ = run_solver(args.solver, v, mode, box, tolerance=1e-9)
        print(f"{mode} v={v} {' '.join(map(str, point))} "
              f"{metrics['status']} residual={metrics['residual']:.4g}", flush=True)
        if metrics["status"] != "feasible":
            continue
        model = build_model(v, mode, box)
        try:
            moments = {name: Decimal(str(value)) for name, value in primal.items()}
            primal = project_primal({"moments": moments}, model, v, mode)
            check_primal(primal, model)
        except VerificationError as error:
            print(f"Exact primal check failed for this point: {error}", flush=True)
            continue
        write_json(args.output, {
            "format": "flag-sos-v3-pinned-primal-1",
            "v": str(v), "mode": mode,
            "box": [[str(value), str(value)] for value in point],
            "certificate": primal,
        })
        return 0
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
