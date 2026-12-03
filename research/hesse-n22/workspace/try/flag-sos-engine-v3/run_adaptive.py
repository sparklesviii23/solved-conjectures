#!/usr/bin/env python3
"""Build and run the 12-worker adaptive search with exact leaf closure."""

import argparse
from fractions import Fraction
import json
import math
import os
from pathlib import Path
import shutil
import subprocess
import sys
from time import monotonic
import traceback

HERE = Path(__file__).resolve().parent
V2 = HERE.with_name("flag-sos-engine-v2")
sys.dont_write_bytecode = True
sys.path.append(str(V2))


def write_json(path, obj):
    with path.open("w") as file:
        json.dump(obj, file, separators=(",", ":"), allow_nan=False)
        file.write("\n")


def evaluate(expression, primal):
    return sum(float(coeff) * (1 if name == "const" else primal[name])
               for name, coeff in expression.items())


def box_from_halves(root, halves):
    box = []
    for (lower, upper), path in zip(root, halves, strict=True):
        if path != "-":
            for half in path:
                midpoint = (lower + upper) / 2
                if half == "0":
                    upper = midpoint
                elif half == "1":
                    lower = midpoint
                else:
                    raise ValueError("invalid bisection path")
        box.append((lower, upper))
    return tuple(box)


class ModelInput:
    """Reuse unchanged solver rows across all boxes assigned to a worker."""

    def __init__(self):
        self.names = ()
        self.cache = {}

    def text(self, model, iterations, tolerance):
        from solve_v2 import block_scale

        names = tuple(model["bounds"])
        if names != self.names:
            self.names = names
            self.indices = {name: i for i, name in enumerate(names)}
            self.cache.clear()
        rows = [f'{len(names)} {len(model["equalities"]) + len(model["blocks"])} {iterations} {tolerance}']
        rows.extend(f"{name} {float(model['bounds'][name]):.17g}" for name in names)

        def serialize_row(expr):
            terms = [f"{self.indices[name]} {float(value):.17g}"
                     for name, value in expr.items() if name != "const"]
            return " ".join([f"{float(expr.get('const', 0)):.17g}", str(len(terms)), *terms])

        def serialize_matrix(name, data, equality=False):
            cached = self.cache.get(name)
            if cached is not None and cached[0] is data:
                return cached[1]
            matrix = [[data]] if equality else data
            result = [f"{name} {0 if equality else len(matrix)} {block_scale(matrix, model)}"]
            result.extend(serialize_row(matrix[row][col])
                          for col in range(len(matrix)) for row in range(col + 1))
            serialized = "\n".join(result)
            self.cache[name] = data, serialized
            return serialized

        rows.extend(serialize_matrix(name, expr, equality=True)
                    for name, expr in model["equalities"].items())
        rows.extend(serialize_matrix(name, matrix) for name, matrix in model["blocks"].items())
        return "\n".join(rows) + "\n"


def read_solution(executable, solver_input, model, v, mode):
    run = subprocess.run([executable, "--ipm"], input=solver_input, text=True,
                         capture_output=True, check=True)
    lines = iter(run.stdout.splitlines())
    status, iterations, milliseconds, residual = next(lines).split()
    primal = {}
    for expected in model["bounds"]:
        name, number = next(lines).split()
        if name != expected:
            raise ValueError(f"unexpected moment {name}")
        primal[name] = float(number)
    metrics = {"status": status, "iterations": int(iterations),
               "milliseconds": float(milliseconds), "residual": float(residual)}
    if status == "feasible" and metrics["residual"] <= 1e-13:
        return metrics, primal, None

    equalities, blocks = {}, {}
    for expected in model["equalities"]:
        name, number = next(lines).split()
        if name != expected:
            raise ValueError(f"unexpected equality {name}")
        value = float(number)
        if value:
            equalities[name] = value
    for expected, shape in model["blocks"].items():
        name, *packed = next(lines).split()
        size = len(shape)
        if name != expected or len(packed) != size * (size + 1) // 2:
            raise ValueError(f"invalid dual block {name}")
        entries = [float(value) for value in packed]
        if any(entries):
            matrix = [[0.0] * size for _ in range(size)]
            iterator = iter(entries)
            for col in range(size):
                for row in range(col + 1):
                    matrix[row][col] = matrix[col][row] = next(iterator)
            blocks[name] = matrix
    dual = {"v": str(v), "stage": mode, "equalities": equalities, "blocks": blocks}
    return metrics, primal, dual


def exact_closure(numeric, model):
    from verify_flag_sos_v2 import VerificationError, check_certificate, rationalized_dual

    for digits in (14, 17):
        certificate = rationalized_dual(numeric, model, digits)
        try:
            result = check_certificate(certificate, model)
        except VerificationError:
            continue
        return certificate, str(result.margin)
    return None


def run_worker(config_path):
    from model_v3 import base_model, build_model, global_box

    config = json.loads(config_path.read_text())
    v, mode = Fraction(config["v"]), config["mode"]
    scratch = Path(config["scratch"])
    root = global_box(v)
    serializer = ModelInput()
    base = None
    for line in sys.stdin:
        node, *halves = line.split()
        try:
            if base is None:
                base = base_model(v, mode)
            box = box_from_halves(root, halves)
            model = build_model(v, mode, box, base=base)
            rows = serializer.text(model, 80, config["tolerance"])
            metrics, primal, numeric = read_solution(config["solver"], rows, model, v, mode)
            timing = f"{metrics['milliseconds']:.17g} {metrics['status']} {metrics['residual']:.17g}"
            closed = exact_closure(numeric, model) if numeric is not None else None
            if closed is not None:
                certificate, margin = closed
                write_json(scratch / f"{node}.json", {"certificate": certificate, "margin": margin})
                print(f"certified {timing}", flush=True)
                continue
            means = {}
            defects = {}
            midpoint = []
            for (name, (moment, product)), (lower, upper) in zip(
                    model["coordinates"].items(), box, strict=True):
                means[name] = evaluate(moment, primal)
                defects[name] = evaluate(product, primal) - means[name] ** 2
                score = abs(defects[name])
                if not math.isfinite(score):
                    raise ValueError(f"nonfinite factorization defect for {name}")
                midpoint.extend((format(score, ".17g"), str((lower + upper) / 2)))
            write_json(scratch / f"{node}.json", {
                "box": [[str(lower), str(upper)] for lower, upper in box],
                "means": means, "defects": defects, "metrics": metrics, "moments": primal,
            })
            print(f"open {timing} {' '.join(midpoint)}", flush=True)
        except Exception:
            traceback.print_exc()
            print("error", flush=True)


def compile_executable(source, output, accelerate=False):
    command = ["clang++", "-O3", "-std=c++17", str(source), "-o", str(output)]
    if accelerate:
        command.extend(["-framework", "Accelerate"])
    subprocess.run(command, check=True)


def warm_tree(manifest, v, mode, root, scratch):
    from model_v3 import build_model
    from verify_flag_sos_v2 import check_certificate

    if manifest["format"] != "flag-sos-v3-tree-1" or Fraction(manifest["v"]) != v or manifest["mode"] != mode:
        raise ValueError("saved tree differs in format, visibility, or mode")
    if tuple(tuple(map(Fraction, pair)) for pair in manifest["root_box"]) != root:
        raise ValueError("saved tree differs in root box")
    seed = scratch / "saved_tree.txt"

    def visit(node, node_id, box, stream):
        if "axis" in node:
            axis, midpoint = node["axis"], Fraction(node["split"])
            lower, upper = box[axis]
            if midpoint != (lower + upper) / 2:
                raise ValueError("saved tree must use exact midpoint splits")
            stream.write(f"split {axis} {midpoint}\n")
            visit(node["left"], node_id + "0", (*box[:axis], (lower, midpoint), *box[axis+1:]), stream)
            visit(node["right"], node_id + "1", (*box[:axis], (midpoint, upper), *box[axis+1:]), stream)
            return
        status = node["status"]
        stream.write(status + "\n")
        if status == "certified":
            certificate = node["certificate"]
            if Fraction(certificate["v"]) != v or certificate["stage"] != mode:
                raise ValueError(f"{node_id}: saved leaf certificate differs in visibility or mode")
            result = check_certificate(certificate, build_model(v, mode, box))
            write_json(scratch / f"{node_id}.json",
                       {"certificate": certificate, "margin": str(result.margin)})

    with seed.open("w") as stream:
        visit(manifest["tree"], "r", root, stream)
    return seed


def search(args):
    from model_v3 import global_box

    output = args.output.resolve()
    output.mkdir(parents=True, exist_ok=True)
    if (output / "manifest.json").exists():
        raise ValueError(f"run already exists in {output}")
    scratch = output / ".scratch"
    scratch.mkdir()
    driver = args.driver.resolve() if args.driver else scratch / "adaptive_tree"
    solver = args.solver.resolve() if args.solver else scratch / "flag_sos_engine"
    if args.driver is None:
        compile_executable(HERE / "adaptive_tree.cpp", driver)
    if args.solver is None:
        compile_executable(V2 / "flag_sos_engine.cpp", solver, accelerate=True)
    root = global_box(args.visibility)
    config = scratch / "config.json"
    write_json(config, {"v": str(args.visibility), "mode": args.mode, "scratch": str(scratch),
                        "solver": str(solver), "tolerance": args.tolerance})
    partition_path = scratch / "partition.json"
    previous = json.loads(args.resume.read_text()) if args.resume else None
    resume_args = [warm_tree(previous, args.visibility, args.mode, root, scratch)] if previous else []
    env = os.environ.copy()
    env["VECLIB_MAXIMUM_THREADS"] = "1"
    started = monotonic()
    subprocess.run([driver, sys.executable, __file__, config, partition_path,
                    str(len(root)), str(args.workers), str(args.max_nodes),
                    str(args.max_depth), str(args.stop_defect), *resume_args], env=env, check=True)
    elapsed = monotonic() - started
    partition = json.loads(partition_path.read_text())
    if previous:
        partition["previous_solves"] = previous["solved"] + previous.get("previous_solves", 0)
        partition["previous_elapsed_seconds"] = previous["elapsed_seconds"] + previous.get("previous_elapsed_seconds", 0)
        partition["previous_solve_milliseconds"] = (
            previous["solve_milliseconds"] + previous.get("previous_solve_milliseconds", 0)
        )
    candidates = []
    unresolved = 0

    def materialize(node):
        nonlocal unresolved
        if "axis" in node:
            materialize(node["left"])
            materialize(node["right"])
            return
        node_path = scratch / f"{node['id']}.json"
        if node["status"] == "certified":
            node.update(json.loads(node_path.read_text()))
        else:
            unresolved += 1
            if node_path.exists():
                diagnostic = json.loads(node_path.read_text())
                defect = max(map(abs, diagnostic["defects"].values()))
                metrics = diagnostic["metrics"]
                priority = (metrics["status"] != "feasible", defect, metrics["residual"], node["id"])
                candidates.append((priority, node_path))

    materialize(partition["tree"])
    if candidates:
        _, source = min(candidates)
        diagnostic = json.loads(source.read_text())
        diagnostic["node"] = source.stem
        diagnostic["v"] = str(args.visibility)
        diagnostic["mode"] = args.mode
        write_json(output / "boundary.json", diagnostic)
    partition.update({
        "format": "flag-sos-v3-tree-1", "v": str(args.visibility), "mode": args.mode,
        "root_box": [[str(lower), str(upper)] for lower, upper in root],
        "unresolved": unresolved, "elapsed_seconds": elapsed, "workers": args.workers,
        "search_parameters": {"max_nodes": args.max_nodes, "max_depth": args.max_depth,
                              "stop_defect": args.stop_defect, "tolerance": args.tolerance},
    })
    temporary = output / "manifest.json.tmp"
    write_json(temporary, partition)
    temporary.replace(output / "manifest.json")
    shutil.rmtree(scratch)
    print(f"{args.mode} v={args.visibility}: {partition['certified']} exact leaves, "
          f"{unresolved} unresolved, {partition['solved']} solves, {elapsed:.2f} s",
          flush=True)
    if partition["errors"]:
        return 1
    return 2 if unresolved else 0


def main():
    if len(sys.argv) == 3 and sys.argv[1] == "--worker":
        run_worker(Path(sys.argv[2]))
        return 0
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--visibility", required=True, type=Fraction)
    parser.add_argument("--mode", choices=("full", "polynomial-free"), required=True)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--workers", type=int, default=12)
    parser.add_argument("--max-nodes", type=int, default=1023)
    parser.add_argument("--max-depth", type=int, default=24)
    parser.add_argument("--stop-defect", type=float, default=-1)
    parser.add_argument("--tolerance", type=float, default=3e-7)
    parser.add_argument("--solver", type=Path)
    parser.add_argument("--driver", type=Path)
    parser.add_argument("--resume", type=Path, help="reuse certified leaves from a saved tree at the same trial")
    args = parser.parse_args()
    if args.workers < 1 or args.max_nodes < 1 or args.max_depth < 0 or args.tolerance <= 0:
        parser.error("workers, max-nodes and tolerance must be positive; max-depth must be nonnegative")
    return search(args)


if __name__ == "__main__":
    raise SystemExit(main())
