"""Multistart numerical census of the exact-formulation unrestricted n=8 SDP."""
import argparse
from concurrent.futures import ProcessPoolExecutor, as_completed
import json
import os
import sys

for variable in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ.setdefault(variable, "1")
sys.dont_write_bytecode = True

import numpy as np
from scipy.optimize import minimize

from generate_corpus import (
    ROOT, TRY, flagged_tetrahedron, from_rows, hesse, noise, polar, read_json,
    split, tight, validate,
)

sys.path.insert(0, str(TRY / "qutrit-disproof-hunt"))
from full_sdp import B, FullSDP


T3 = (1 + 4 * np.cos(np.pi / 9)) / 6
FLAGGED_VISIBILITY = 0.79845220447136


def pack(rows):
    return np.r_[rows.real.ravel(), rows.imag.ravel()]


def unpack(x):
    return (x[:24] + 1j * x[24:]).reshape(8, 3)


def solver_value(solver, rows):
    frame = from_rows(rows)
    value, solution = solver.solve(frame.effects, details=True)
    status, primal_residual, dual_residual, primal, dual = solver.last_status
    diagnostics = dict(
        status=status, primal_residual=primal_residual, dual_residual=dual_residual,
        primal_value=primal, dual_value=dual, primal_dual_gap=abs(primal - dual),
    )
    return value, solution, diagnostics


def gradient(value, solution, rows, inverse_stretch):
    """Pull back the envelope derivative in the unitary-quotient polar chart."""
    z = np.array(solution.z[:63]).reshape(7, 9)
    # The v-dependent part is traceless; the trace noise supplies coordinate 0.
    z[:, 1:] *= value
    W = np.zeros((8, 3, 3), complex)
    W[:-1] = np.einsum("na,aij->nij", z, B)
    G = 2 * np.einsum("nij,nj->ni", W, rows)
    return pack((G - rows @ (rows.conj().T @ G)) @ inverse_stretch)


def save_history(results, frames, output, expected):
    if not results:
        return
    results = sorted(results, key=lambda row: row["start_id"])
    valid = [r for r in results if r["minimum"] is not None]
    best = min(valid, key=lambda r: r["minimum"])
    non_control = [r for r in valid if r["kind"] != "flagged-boundary-control"]
    report = dict(
        method="Parallel multistart L-BFGS with analytic SDP dual derivatives",
        scope="Numerical census over unrestricted rank-one eight-outcome POVMs",
        expected_starts=expected, completed_starts=len(results),
        solver_evaluations=sum(item["evaluations"] for item in results),
        successful_evaluations=sum(item["successful_evaluations"] for item in results),
        flagged_benchmark=FLAGGED_VISIBILITY, hesse_benchmark=float(T3),
        best=best, best_non_control=min(non_control, key=lambda r: r["minimum"]) if non_control else None,
        absolute_difference_from_flagged=abs(best["minimum"] - FLAGGED_VISIBILITY),
        any_below_flagged_by_1e_6=any(r["minimum"] < FLAGGED_VISIBILITY - 1e-6 for r in valid),
        any_in_open_gap_with_1e_6_margin=any(T3 + 1e-6 < r["minimum"] < FLAGGED_VISIBILITY - 1e-6 for r in valid),
        certification="No global lower bound follows from finite multistart optimization. SDP values are floating point.",
        runs=results,
    )
    log = output / "n8_global_min_report.json"
    temp = log.with_suffix(".tmp")
    temp.write_text(json.dumps(report, indent=2, allow_nan=False) + "\n")
    temp.replace(log)
    frame = frames[best["start_id"]]
    np.savez_compressed(output / "n8_best.npz", rays=frame.rays, weights=frame.weights,
                         visibility=best["minimum"], start_id=best["start_id"])


def search(task):
    index, kind, source, initial, iterations = task
    solver = FullSDP(8)
    calls = 0
    successes = 0
    best_value = np.inf
    best_rows = None
    best_diagnostics = None
    start_value = None

    def objective(x):
        nonlocal calls, successes, best_value, best_rows, best_diagnostics, start_value
        M = unpack(x)
        U, s, Vh = np.linalg.svd(M, full_matrices=False)
        if s[-1] < 1e-8 or np.min(np.linalg.norm(M, axis=1)) < 1e-10:
            return 2.0, np.zeros_like(x)
        rows = U @ Vh
        calls += 1
        value, solution, diagnostics = solver_value(solver, rows)
        if not np.isfinite(value):
            return 2.0, np.zeros_like(x)
        successes += 1
        if start_value is None:
            start_value = float(value)
        if value < best_value:
            best_value, best_rows, best_diagnostics = float(value), rows, diagnostics
        inv = (Vh.conj().T / s) @ Vh
        return float(value), gradient(value, solution, rows, inv)

    x0 = pack(initial)
    if iterations:
        res = minimize(objective, x0, jac=True, method="L-BFGS-B",
                       options=dict(maxiter=iterations, maxfun=2 * iterations + 12,
                                    maxls=14, ftol=2e-12, gtol=1e-7))
        status = str(res.message)
        nit = int(res.nit)
    else:
        objective(x0)
        status, nit = "Benchmark evaluation", 0

    frame = from_rows(best_rows) if best_rows is not None else None
    record = dict(start_id=index, kind=kind, source=source, start=start_value,
                  minimum=best_value if frame is not None else None,
                  evaluations=calls, successful_evaluations=successes, iterations=nit,
                  optimizer_status=status, diagnostics=best_diagnostics)
    if frame is not None:
        record.update(parseval_residual=validate(frame), weights=frame.weights.tolist())
    return record, frame


def starts(seed, iterations):
    rng = np.random.default_rng(seed)
    runs = []

    def add(kind, source, rows, count=iterations):
        runs.append((len(runs), kind, source, rows, count))

    flag = flagged_tetrahedron()
    flagged = split(flag, [2, 2, 2, 1, 1]).rows
    add("flagged-boundary-control", "Three tetrahedron effects split into duplicate labels", flagged, 0)
    add("flagged-boundary-control", "Flag effect split four ways", split(flag, [1, 1, 1, 1, 4]).rows, 0)
    for scale in (0.002, 0.01, 0.03, 0.1):
        add("perturbed-flagged", f"ambient scale {scale:g}", polar(flagged + scale * noise(rng, (8, 3))))
    for t in (0, np.pi / 18, np.pi / 9):
        add("deleted-sic-ray", f"drop one ray at phase {t:.8f}", tight(hesse(t).rows[1:]).rows)
        grouped = hesse(t).rows[1:].copy()
        grouped[0] *= 1.6
        add("reweighted-deleted-sic-ray", f"drop one, reweight one at phase {t:.8f}", polar(grouped))
    for _ in range(4):
        add("complex-random", "complex Gaussian isometry", polar(noise(rng, (8, 3))))
    for _ in range(2):
        add("real-random", "real Gaussian isometry, complex descent", polar(noise(rng, (8, 3), True)))
    for _ in range(2):
        rows = noise(rng, (8, 3)) * np.exp(rng.uniform(-2.5, 2.5, (8, 1)))
        add("skewed-random", "log-weight spread", polar(rows))
        centers = noise(rng, (5, 3))
        add("clustered-random", "three near-duplicate pairs",
            polar(centers[[0, 0, 1, 1, 2, 2, 3, 4]] + 0.06 * noise(rng, (8, 3))))
    source = "qutrit-disproof-hunt/hunt_results.json"
    old = next(run for run in read_json(TRY / source) if run["job"] == ["rank1", 8, "random"])
    add("archived-descent-restart", source, polar(unpack(np.array(old["x"]))))
    with np.load(ROOT / "data/corpus.npz") as data:
        for i in np.flatnonzero(data["n"] == 8):
            rows = data["rays"][i, :8] * np.sqrt(data["weights"][i, :8, None])
            add("corpus-control", str(data["frame_id"][i]), rows, 0)
    return runs


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, default=20261130)
    parser.add_argument("--iterations", type=int, default=45)
    parser.add_argument("--jobs", type=int, default=4)
    args = parser.parse_args()
    tasks = starts(args.seed, args.iterations)
    output = ROOT / "data"
    records, frames = [], {}
    with ProcessPoolExecutor(max_workers=args.jobs) as pool:
        pending = [pool.submit(search, task) for task in tasks]
        for future in as_completed(pending):
            record, frame = future.result()
            records.append(record)
            frames[record["start_id"]] = frame
            if frame is not None:
                print(f"{record['start_id']:2d} {record['kind']:27s} "
                      f"{record['start']:.9f} -> {record['minimum']:.9f} "
                      f"({record['evaluations']} evaluations)", flush=True)
                save_history(records, frames, output, len(tasks))


if __name__ == "__main__":
    main()
