"""Fast numerical probes with exact rational pinned coefficients."""

from argparse import ArgumentParser
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction as F
import json
from pathlib import Path
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
V2 = HERE.with_name("flag-sos-engine-v2")
sys.path.insert(0, str(V2))

from model_v3 import MODES, base_model, box_rows, build_model
from pinned_grid import grid
from solve_v2 import solver_input


def evaluate(expr, moments):
    return sum(coeff * (1 if name == "const" else moments[name]) for name, coeff in expr.items())


def run_solver(executable, v, mode, box, iterations=120, tolerance=1e-9):
    model = build_model(v, mode, box)
    cmd = [str(executable), "--ipm"]
    run = subprocess.run(cmd, input=solver_input(model, iterations, tolerance),
                         capture_output=True, text=True, check=True)
    lines = iter(run.stdout.splitlines())
    status, iterations, ms, residual = next(lines).split()
    moments = {}
    for name in model["bounds"]:
        actual, value = next(lines).split()
        if actual != name:
            raise ValueError(f"unexpected moment {actual}, expected {name}")
        moments[name] = float(value)
    dual_eq = {}
    for name in model["equalities"]:
        actual, value = next(lines).split()
        if actual != name:
            raise ValueError(f"unexpected equality {actual}, expected {name}")
        dual_eq[name] = float(value)
    dual_blocks = {}
    for name, matrix in model["blocks"].items():
        actual, *values = next(lines).split()
        if actual != name:
            raise ValueError(f"unexpected block {actual}, expected {name}")
        vals = iter(map(float, values))
        size = len(matrix)
        gram = [[0.0]*size for _ in matrix]
        for j in range(size):
            for i in range(j+1):
                gram[i][j] = gram[j][i] = next(vals)
        dual_blocks[name] = gram
    metrics = {"status": status, "iterations": int(iterations), "milliseconds": float(ms),
               "residual": float(residual)}
    return metrics, moments, {"equalities": dual_eq, "blocks": dual_blocks}


def fake_case(v, filename):
    document = json.loads((V2 / filename).read_text())
    moments = {name: F(value) for name, value in document["moments"].items()}
    base = base_model(v, "full")
    coords = [evaluate(x, moments) for x, _ in base["coordinates"].values()]
    box = [(x,x) for x in coords[:3]]
    rows, _ = box_rows(v, "full", box, base)
    residuals = {name:str(evaluate(expr, moments)) for name, expr in rows.items()}
    return box, coords, residuals


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--solver", type=Path, required=True)
    parser.add_argument("--output", type=Path, default=HERE / "pinned_results.json")
    parser.add_argument("--workers", type=int, default=8)
    args = parser.parse_args()
    out = args.output
    numeric_dir = out.parent / "pinned_numeric"
    numeric_dir.mkdir(exist_ok=True)
    start = time.monotonic()
    jobs = []
    for v, filename in ((F(".670399"), "primal_certificate_saturated_basis_0670399.json"),
                         (F(".75"), "primal_certificate_saturated_basis_075.json")):
        box, coords, residuals = fake_case(v, filename)
        jobs.append(("v2-fake", v, "full", box, {"v2_coordinates": list(map(str, coords)),
                                                 "v2_pin_residuals": residuals}))
    for v in map(F, (".65", ".675", ".70", ".72", ".75")):
        for mode in MODES:
            base_model(v, mode)
            for box in grid(v):
                jobs.append(("grid", v, mode, box, {}))

    def run(job):
        i, (source, v, mode, box, extra) = job
        record = {"source": source, "v": str(v), "mode": mode,
                  "box": [[str(x), str(y)] for x,y in box], **extra}
        metrics, moments, dual = run_solver(args.solver, v, mode, box)
        record.update(metrics)
        if source == "v2-fake" or metrics["status"] in ("feasible", "unknown"):
            name = f"case_{i:03d}.json"
            (numeric_dir / name).write_text(json.dumps({
                "record": record, "moments": moments, "dual": dual
            }, allow_nan=False))
            record["numeric"] = f"pinned_numeric/{name}"
        return record

    with ThreadPoolExecutor(max_workers=args.workers) as threads, out.open("w") as stream:
        stream.write('{"cases":[\n')
        records = []
        try:
            for record in threads.map(run, enumerate(jobs)):
                if records:
                    stream.write(",\n")
                stream.write(json.dumps(record, allow_nan=False))
                stream.flush()
                records.append(record)
                if record["source"] == "v2-fake" or record["status"] != "infeasible":
                    print(record["source"], record["v"], record["mode"], record["box"],
                          record["status"], record["residual"], record.get("numeric"), flush=True)
        finally:
            stream.write('],\n"wall_seconds":'+str(time.monotonic()-start)+'}\n')
    print(len(records), "probes", time.monotonic()-start, "seconds", flush=True)


if __name__ == "__main__":
    main()
