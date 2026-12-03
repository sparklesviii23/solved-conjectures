"""Numerical unrestricted primal and direct contact minimax comparison."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import gzip
from itertools import combinations
import json
from pathlib import Path
import sys
from types import SimpleNamespace
import warnings

import clarabel
import numpy as np
from scipy import sparse
from scipy.optimize import OptimizeWarning, linprog

ARCHIVE = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ARCHIVE / "ququart-refutation-hunt/search"),
                str(ARCHIVE / "qutrit-ramsey-harmonic/harmonic")]
from common import check_tuple, hesse_tuple, m63_tuple
import oracle
from oracle import outer, separate, solve, warm_columns

I = np.eye(3)
FLIP = np.diag([1, 1, -1])
MOVE = (0, 3, 6)
T3 = (1 + 4 * np.cos(np.pi / 9)) / 6
SIGMA = np.array([np.eye(2), [[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])


def single_thread_linprog(cost, *, A_eq, b_eq, bounds, method, options):
    options = dict(options, threads=1)
    with warnings.catch_warnings():
        warnings.filterwarnings("ignore", "Unrecognized options", OptimizeWarning)
        result = linprog(cost, A_eq=A_eq, b_eq=b_eq, bounds=bounds, method=method, options=options)
        if not result.success:
            options.update(primal_feasibility_tolerance=1e-7, dual_feasibility_tolerance=1e-7)
            result = linprog(cost, A_eq=A_eq, b_eq=b_eq, bounds=bounds, method="highs-ipm", options=options)
    if result.success:
        return result
    assert bounds == [(0, None)] * (len(cost) - 1) + [(0, 1)]
    upper_row = sparse.csc_matrix(([1.], ([0], [len(cost) - 1])), shape=(1, len(cost)))
    system = sparse.vstack((sparse.csc_matrix(A_eq), -sparse.eye(len(cost)), upper_row), format="csc")
    rhs = np.r_[b_eq, np.zeros(len(cost)), 1.]
    settings = clarabel.DefaultSettings()
    settings.verbose = False
    settings.max_threads = 1
    cones = [clarabel.ZeroConeT(len(b_eq)), clarabel.NonnegativeConeT(len(cost) + 1)]
    fit = clarabel.DefaultSolver(sparse.csc_matrix((len(cost), len(cost))), cost,
                                 system, rhs, cones, settings).solve()
    return SimpleNamespace(success=str(fit.status) in ("Solved", "AlmostSolved"), message=str(fit.status),
                           x=np.array(fit.x),
                           eqlin=SimpleNamespace(marginals=-np.array(fit.z[:len(b_eq)])))


# Keep the archived solver unchanged and give each scout worker a single HiGHS thread.
oracle.linprog = single_thread_linprog


def retract(rows):
    vals, vecs = np.linalg.eigh(rows.T @ rows.conj())
    if vals[0] < 1e-12:
        raise ValueError("frame operator is singular")
    whitening = (vecs * vals**-0.5) @ vecs.conj().T
    rows = rows @ whitening.T
    weights = np.sum(abs(rows)**2, axis=1)
    return rows / np.sqrt(weights[:, None]), weights


def isotropic(rays):
    return (I - outer(rays)) / 2


def reflected(rays, weights, costs):
    rotated = rays.copy()
    costs = costs.copy()
    rotated[list(MOVE)] = rotated[list(MOVE)] @ FLIP
    costs[list(MOVE)] = FLIP @ costs[list(MOVE)] @ FLIP
    rays, weights = retract(rotated * np.sqrt(weights[:, None]))
    before, after = outer(rotated), outer(rays)
    # The polar factor of the direct rotation transports each orthogonal plane.
    left, _, right = np.linalg.svd(after @ before + (I - after) @ (I - before))
    transport = left @ right
    return rays, weights, transport @ costs @ transport.conj().swapaxes(-1, -2)


def wh(fiducial):
    clock = np.exp(2j * np.pi * np.arange(3) / 3)
    return np.array([np.roll(fiducial * clock**z, x) for x in range(3) for z in range(3)])


def benchmarks():
    rays, weights, iso = hesse_tuple()
    axes = outer(np.repeat(I, 3, axis=0))
    yield "B1_Hesse_isotropic", rays, weights, iso
    yield "B2_Hesse_mixed", rays, weights, .605 * axes + .395 * (I - outer(rays) - axes)
    yield "B2_Hesse_rank_one", rays, weights, axes
    yield "B3_m63", *m63_tuple()
    fiducial = np.array([-389, 68431, -70841]) + 1j * np.sqrt(3) * np.array([-7592, 5890, 2684])
    rays = wh(fiducial / np.linalg.norm(fiducial))
    yield "B4_Gurvits", rays, weights, isotropic(rays)
    with gzip.open(ARCHIVE / "qutrit-d2-global/counterexample.json.gz", "rt") as source:
        archive = json.load(source)
    parts = np.array(archive["rays"], dtype=float) / float(archive["rays_denom"])
    rays = parts[..., 0] + 1j * parts[..., 1]
    rays, weights = retract(rays / np.sqrt(3))
    yield "B4_squared_law", rays, weights, isotropic(rays)


def generated(kind, index):
    rng = np.random.default_rng(np.random.SeedSequence([37941, index]))
    real = rng.normal(size=(9, 3))
    complex_noise = real + 1j * rng.normal(size=(9, 3))
    if kind == "real":
        rows = real
    elif kind == "clustered":
        centers = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
        rows = np.repeat(centers, 3, axis=0) + rng.uniform(.04, .2) * complex_noise
    elif kind == "near_Hesse":
        rays, _, _ = hesse_tuple()
        rows = rays + rng.uniform(.002, .12) * complex_noise
    else:
        rows = complex_noise
    rows *= rng.permutation(np.linalg.norm(rows, axis=1))[:, None] / np.linalg.norm(rows, axis=1)[:, None]
    rays, weights = retract(rows)
    complement = I - outer(rays)
    test = np.einsum("aij,aj->ai", complement, rng.normal(size=(9, 3)) + 1j * rng.normal(size=(9, 3)))
    axes = outer(test / np.linalg.norm(test, axis=1)[:, None])
    mix = rng.uniform(0, .5, size=(9, 1, 1))
    return f"{kind}_{index:03}", rays, weights, mix * complement + (1 - 2 * mix) * axes


def cut_coefficients(bases, labels, components, t):
    columns = outer(bases.swapaxes(-1, -2))
    values = t * np.array([2, 0, 0, 0]) - np.einsum(
        "bkqij,bkji->bkq", components[labels], columns).real
    coefficients = np.zeros((len(bases), len(components), 4))
    np.add.at(coefficients, (np.arange(len(bases))[:, None], labels), values)
    return coefficients.reshape(len(bases), -1)


def fit_contact(rays, weights, bases, labels, v, seed, rounds):
    """Minimize over all PSD contact costs at fixed visibility, using basis cuts."""
    n = len(rays)
    _, _, vh = np.linalg.svd(rays.conj()[:, None, :], full_matrices=True)
    complement = vh.conj().swapaxes(-1, -2)[:, :, 1:]
    components = complement[:, None] @ SIGMA @ complement[:, None].conj().swapaxes(-1, -2)
    t = (1 - v) / 3
    cuts = cut_coefficients(bases, labels, components, t)
    eq = np.zeros(4 * n + 1)
    eq[0:4*n:4] = 2 * weights
    cone_slack = sparse.hstack((-sparse.eye(4 * n), sparse.csc_matrix((4 * n, 1))))
    settings = clarabel.DefaultSettings()
    settings.verbose = False
    settings.max_threads = 1
    objective = np.zeros(4 * n + 1)
    objective[-1] = 1
    for step in range(rounds):
        inequalities = np.column_stack((cuts, -np.ones(len(cuts))))
        system = sparse.vstack((sparse.csc_matrix(eq[None]), cone_slack,
                                sparse.csc_matrix(inequalities)), format="csc")
        cones = [clarabel.ZeroConeT(1)] + [clarabel.SecondOrderConeT(4) for _ in rays]
        cones.append(clarabel.NonnegativeConeT(len(cuts)))
        solver = clarabel.DefaultSolver(sparse.csc_matrix((len(eq), len(eq))), objective,
                                        system, np.r_[3., np.zeros(system.shape[0] - 1)], cones, settings)
        result = solver.solve()
        if str(result.status) not in ("Solved", "AlmostSolved"):
            raise RuntimeError(str(result.status))
        vector = np.array(result.x)
        costs = np.einsum("ai,aijk->ajk", vector[:-1].reshape(n, 4), components)
        witness = t * np.trace(costs, axis1=1, axis2=2).real[:, None, None] * I - costs
        separated = separate(witness, seed=np.random.SeedSequence([seed, step, 1]),
                             restarts=2, sweeps=9, random_bases=30, max_patterns=None)
        gap = separated.detected_support - vector[-1]
        if gap < 1e-5:
            break
        select = np.flatnonzero(separated.scores > vector[-1] + 1e-6)
        new_cuts = cut_coefficients(separated.bases[select], separated.labels[select], components, t)
        cuts = np.concatenate((cuts, new_cuts))
    return [float(vector[-1]), float(separated.detected_support),
            float(separated.support_majorant), step + 1]


def fixed_support(costs, v, seed):
    s = np.trace(costs, axis1=1, axis2=2).real
    witness = (1 - v) / 3 * s[:, None, None] * I - costs
    fit = separate(witness, seed=seed, restarts=2, sweeps=16,
                   random_bases=30, max_patterns=None)
    return [float(fit.detected_support), float(fit.support_majorant)]


def solve_endpoint(rays, weights, costs, seed, rounds):
    check_tuple(rays, weights, costs)
    effects = weights[:, None, None] * outer(rays)
    fit = solve(effects, seed=seed, max_iterations=rounds, restarts=2, sweeps=9,
                max_patterns=None, random_bases=30, cuts_per_iter=120, tolerance=2e-5)
    warm_bases, warm_labels = warm_columns(effects, seed)
    bases = np.concatenate((fit.bases, warm_bases))
    labels = np.concatenate((fit.labels, warm_labels))
    return dict(primal=float(fit.visibility), primal_search=float(fit.support_estimate),
                primal_majorant=float(fit.majorant_visibility), residual=fit.primal_residual,
                iteration=fit.iterations, status=fit.status,
                minimax_075=fit_contact(rays, weights, bases, labels, .75, seed, rounds),
                minimax_t3=fit_contact(rays, weights, bases, labels, T3, seed, rounds),
                given_075=fixed_support(costs, .75, seed),
                given_t3=fixed_support(costs, T3, seed))


def scores(rays):
    g = rays.conj() @ rays.T
    def pair(i, j):
        return abs(abs(g[i, j])**2 - .25)
    def triple(ids):
        return sum(pair(i, j)**2 for i, j in combinations(ids, 2))
    def invariant(i, j, k):
        value = g[i, j] * g[j, k] * g[k, i]
        return min(abs(value - .125)**2, abs(value + .125)**2)
    return [pair(0, 2), triple((6, 7, 8)), invariant(4, 6, 8)]


def run(job):
    index, case, rounds = job
    name, rays, weights, costs = case
    new_rays, new_weights, new_costs = reflected(rays, weights, costs)
    return dict(name=name, scores=[scores(rays), scores(new_rays)],
                original=solve_endpoint(rays, weights, costs, index, rounds),
                reflected=solve_endpoint(new_rays, new_weights, new_costs, index, rounds))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--count", type=int, default=52, help="per random frame category")
    parser.add_argument("--rounds", type=int, default=10)
    parser.add_argument("--jobs", type=int, default=4)
    parser.add_argument("--benchmark-rounds", type=int, default=24)
    parser.add_argument("--benchmarks", action=argparse.BooleanOptionalAction, default=True)
    args = parser.parse_args()
    cases = [(i, case, args.benchmark_rounds) for i, case in enumerate(benchmarks())] if args.benchmarks else []
    cases += [(100 + 4*i + k, generated(kind, 100 + 4*i + k), args.rounds)
              for i in range(args.count)
              for k, kind in enumerate(("complex", "clustered", "real", "near_Hesse"))]
    with ProcessPoolExecutor(max_workers=args.jobs) as pool:
        for result in pool.map(run, cases):
            print(json.dumps(result, allow_nan=False), flush=True)


if __name__ == "__main__":
    main()
