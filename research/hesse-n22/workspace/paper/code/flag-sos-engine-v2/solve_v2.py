#!/usr/bin/env python3
"""Run the Accelerate feasibility solver against the exact Python model."""

import argparse
from fractions import Fraction
import json
from pathlib import Path
import statistics
import subprocess
import tempfile

from model_v2 import STAGES, build_model


def block_scale(matrix, model):
    # Positive scalar rescaling preserves each cone and balances its residual.
    # Full worst-case trace powers over-damp high-degree moment rows.
    return 1/max(
        1.0,
        *(abs(float(c)) * float(model["bounds"].get(name, 1))**.25
          for row in matrix for expr in row for name, c in expr.items()),
    )


def solver_input(model, iterations, tolerance):
    names = list(model["bounds"])
    indices = dict(zip(names, range(len(names))))

    def row(expr):
        terms = [(indices[name], coeff) for name, coeff in expr.items() if name != "const"]
        return " ".join([format(float(expr.get("const", 0)), ".17g"), str(len(terms))]
                        + [f"{i} {float(value):.17g}" for i, value in terms])

    rows = [f'{len(names)} {len(model["equalities"]) + len(model["blocks"])} {iterations} {tolerance}']
    rows.extend(f'{name} {float(model["bounds"][name]):.17g}' for name in names)
    for name, expr in model["equalities"].items():
        rows.extend((f"{name} 0 {block_scale([[expr]], model)}", row(expr)))
    for name, matrix in model["blocks"].items():
        rows.append(f"{name} {len(matrix)} {block_scale(matrix, model)}")
        for col in range(len(matrix)):
            rows.extend(row(matrix[i][col]) for i in range(col+1))
    return "\n".join(rows) + "\n"


def solve(executable, v, stage, iterations, tolerance):
    model = build_model(v, stage)
    command = [str(executable)]
    if stage.startswith("combined-"):
        command.append("--ipm")
    run = subprocess.run(command, input=solver_input(model, iterations, tolerance),
                         capture_output=True, text=True, check=True)
    lines = iter(run.stdout.splitlines())
    status, count, ms, residual = next(lines).split()
    metrics = {"v": str(v), "stage": stage, "status": status, "iterations": int(count),
               "milliseconds": float(ms), "residual": float(residual),
               "moments": len(model["bounds"]), "equalities": len(model["equalities"]),
               "blocks": len(model["blocks"])}
    primal = {}
    for name in model["bounds"]:
        actual, value = next(lines).split()
        if actual != name:
            raise ValueError(f"unexpected moment {actual}, expected {name}")
        primal[name] = float(value)
    eq = {}
    for name in model["equalities"]:
        actual, value = next(lines).split()
        if actual != name:
            raise ValueError(f"unexpected equality {actual}, expected {name}")
        eq[name] = float(value)
    blocks = {}
    for name, shape in model["blocks"].items():
        actual, *values = next(lines).split()
        if actual != name or len(values) != len(shape)*(len(shape)+1)//2:
            raise ValueError(f"unexpected block {actual}, expected {name}")
        matrix = [[0.0]*len(shape) for _ in shape]
        packed = iter(map(float, values))
        for col in range(len(shape)):
            for row in range(col+1):
                matrix[row][col] = matrix[col][row] = next(packed)
        blocks[name] = matrix
    dual = {"v": str(v), "stage": stage, "equalities": eq, "blocks": blocks}
    return metrics, primal, dual


def save(path, obj):
    path.write_text(json.dumps(obj, indent=2, sort_keys=True, allow_nan=False) + "\n")


def run(args, executable):
    out = args.output
    out.mkdir(parents=True, exist_ok=True)
    stages = STAGES if args.stage == "all" else (args.stage,)
    reports = []
    for stage in stages:
        solved = []

        def trial(v, factor=1):
            entry, primal, dual = solve(executable, v, stage, factor*args.iterations, args.tolerance)
            solved.append(entry)
            print(f'{stage:>5} {float(v):.9f} {entry["status"]:>13} '
                  f'{entry["residual"]:.2e} {entry["milliseconds"]:.1f} ms', flush=True)
            return entry, primal, dual

        if args.visibility is not None:
            entry, primal, dual = trial(args.visibility)
            save(out / f"primal_{stage}.json", {"solve": entry, "moments": primal})
            if entry["status"] == "separator":
                save(out / f"dual_{stage}.json", dual)
        else:
            low, high = args.lower, args.upper
            below, above = trial(low), trial(high)
            if below[0]["status"] == "separator" and above[0]["status"] == "feasible":
                for _ in range(args.steps):
                    midpoint = (low + high)/2
                    result = trial(midpoint)
                    if result[0]["status"] == "indeterminate":
                        result = trial(midpoint, 4)
                    if result[0]["status"] == "separator":
                        low, below = midpoint, result
                    elif result[0]["status"] == "feasible":
                        high, above = midpoint, result
                    else:
                        # Keep both resolved endpoints when a probe is indeterminate.
                        result = trial((midpoint + high)/2)
                        if result[0]["status"] == "separator":
                            low, below = Fraction(result[0]["v"]), result
                        elif result[0]["status"] == "feasible":
                            high, above = Fraction(result[0]["v"]), result
                        else:
                            break
            if below[0]["status"] == "separator":
                save(out / f"dual_{stage}.json", below[2])
            save(out / f"primal_{stage}.json", {"solve": above[0], "moments": above[1]})
            if below[0]["status"] == "separator":
                probe = Fraction(below[0]["v"]) + Fraction(1, 10000)
                entry, primal, _ = trial(probe, 4)
                save(out / f"boundary_{stage}.json", {"solve": entry, "moments": primal})
        reports.append({"stage": stage, "median_milliseconds": statistics.median(r["milliseconds"] for r in solved),
                        "trials": solved})
        save(out / "progression.json", reports)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--stage", choices=(*STAGES, "all"), default="all")
    parser.add_argument("--visibility", type=Fraction)
    parser.add_argument("--lower", type=Fraction, default=Fraction(".60"))
    parser.add_argument("--upper", type=Fraction, default=Fraction(".7931"))
    parser.add_argument("--steps", type=int, default=13)
    parser.add_argument("--iterations", type=int, default=12000)
    parser.add_argument("--tolerance", type=float, default=3e-7)
    parser.add_argument("--output", type=Path, default=Path(__file__).parent / "runs")
    parser.add_argument("--executable", type=Path)
    args = parser.parse_args()
    if args.executable is not None:
        run(args, args.executable.resolve())
        return
    with tempfile.TemporaryDirectory(prefix="flag-sos-v2-") as directory:
        executable = Path(directory) / "flag_sos_engine"
        subprocess.run(["clang++", "-O3", "-std=c++17", "-framework", "Accelerate",
                        str(Path(__file__).with_name("flag_sos_engine.cpp")), "-o", str(executable)], check=True)
        run(args, executable)


if __name__ == "__main__":
    main()
