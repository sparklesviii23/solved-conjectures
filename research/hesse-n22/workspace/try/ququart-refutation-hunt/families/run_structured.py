"""Screen reproducible ququart families with the hunt's column-generation oracle."""

import argparse
from functools import lru_cache
import json
from itertools import combinations
from pathlib import Path
import sys
import time
import warnings

import numpy as np
from scipy.optimize import minimize

from structured_frames import build, effects, frame_diagnostics

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'search'))
import oracle as column_oracle
from oracle import solve
from calibrate import double_tetra, hesse as hesse_landmark, tetra_flags


FOLD = Path(__file__).resolve().parent
TETRAS = ('tetra-plus-tetra', 'doubly-flagged-tetra')
FLAGS = ('flag-hesse', 'flag-icosahedron', 'flag-phase-sic', 'flag-real-7', 'flag-real-8', 'flag-complex-10')
POLYTOPES = ('24-cell-D4', '16-cell-plus-8-cell', '600-cell-subset')
ORBITS = ('A5', 'S5', 'C3xC3-C4', 'two-qubit-Pauli')
ETFS = tuple(f'ETF-{n}' for n in (7, 8, 9, 10, 11, 12, 13, 16))
FAMILIES = TETRAS + FLAGS + ORBITS + POLYTOPES + ETFS


def schedule(batch):
    if batch == 'representative':
        for family in FAMILIES:
            variant = 2 if family.startswith('flag-') else 0
            yield family, 0.4, 0.15, variant
        return
    if batch == 'bridge':
        for angle, asymmetry in [(0.055, 0), (0.16, 0.18), (0.35, -0.22), (0.65, 0), (1.05, 0.33)]:
            for family in TETRAS:
                for variant in (0, 1):
                    yield family, angle, asymmetry, variant
        for splits in range(1, 5):
            for angle, asymmetry in [(0.16, -0.15), (0.35, 0), (0.7, 0.2), (1.05, -0.35)]:
                yield 'flag-hesse', angle, asymmetry, splits
        return
    if batch == 'symmetric':
        for angle, asymmetry in [(0., 0.), (0.14, 0.23), (0.64, -0.3)]:
            for family in ORBITS + POLYTOPES + ETFS:
                yield family, angle, asymmetry, 0
        for family in POLYTOPES:
            yield family, 0.4, 0.15, 1
        for family in FLAGS[1:]:
            for angle, asymmetry, splits in [(0.18, -0.1, 1), (0.7, 0.25, 3)]:
                yield family, angle, asymmetry, splits
        return
    if batch == 'certificate-fixtures':
        for family in TETRAS:
            for variant in (0, 1):
                yield family, 0.055, 0., variant
        for splits in (2, 3, 4):
            yield 'flag-hesse', 0.16, -0.15, splits
        yield 'flag-hesse', 0.35, 0., 3
        yield 'flag-phase-sic', 0.18, -0.1, 1
        return
    if batch == 'benchmark':
        yield 'tetra-plus-tetra', 0.08, 0.1, 1
        yield 'flag-hesse', 0.4, 0.15, 2
        yield 'A5', 0.4, 0.15, 0
        return
    raise ValueError(batch)


def geometric_columns(columns):
    n = columns.shape[1]
    quadruples = np.array(list(combinations(range(n), 4)))
    triples = np.array(list(combinations(range(n), 3)))
    matrices = columns[:, quadruples].transpose(1, 0, 2)
    left, _, right = np.linalg.svd(matrices)
    bases_four = left @ right
    matrices = columns[:, triples].transpose(1, 0, 2)
    left, _, right = np.linalg.svd(matrices)
    left[:, :, :3] = left[:, :, :3] @ right
    bases_three = np.tile(left, (3, 1, 1))
    labels_three = np.concatenate([np.c_[triples, triples[:, j]] for j in range(3)])
    return np.concatenate([bases_four, bases_three]), np.concatenate([quadruples, labels_three])


@lru_cache(maxsize=None)
def landmark_columns(family, variant):
    if family == 'tetra-plus-tetra':
        landmark, (bases, labels), _, _ = double_tetra()
    elif family == 'doubly-flagged-tetra':
        landmark, (bases, labels), _, _ = tetra_flags(4)
    elif family == 'flag-hesse':
        landmark, (bases, labels), _, _ = hesse_landmark()
    else:
        return np.empty((0, 4, 4), dtype=complex), np.empty((0, 4), dtype=int)
    local = effects(build(family, 0, 0, variant))
    similarity = np.einsum('aij,bji->ab', landmark, local).real
    labels = np.argmax(similarity, axis=1)[labels]
    if family == 'flag-hesse' and variant > 1:
        bases = np.concatenate([bases] * variant)
        labels = np.concatenate([np.where(labels == 9, 9 + k, labels) for k in range(variant)])
    return bases, labels


def evaluate(point, *, iterations, max_patterns, restarts, initial=None):
    family, angle, asymmetry, variant = point
    started = time.monotonic()
    columns = build(family, angle, asymmetry, variant)
    e = effects(columns)
    geometric_bases, geometric_labels = geometric_columns(columns)
    endpoint_bases, endpoint_labels = landmark_columns(family, variant)
    seed_bases = np.concatenate((geometric_bases, endpoint_bases))
    seed_labels = np.concatenate((geometric_labels, endpoint_labels))
    if initial is not None:
        seed_bases = np.concatenate((seed_bases, initial[0]))
        seed_labels = np.concatenate((seed_labels, initial[1]))
    result = solve(e, seed=55, max_iterations=iterations, restarts=restarts, sweeps=12,
                   max_patterns=max_patterns, random_bases=96, initial=(seed_bases, seed_labels))
    row = {'family': family, 'angle': float(angle), 'asymmetry': float(asymmetry),
           'variant': variant, 'iterations': result.iterations, 'status': result.status,
           'primal': float(result.visibility), 'support_estimate': float(result.support_estimate),
           'majorant': float(result.majorant_visibility), 'primal_residual': float(result.primal_residual),
           'seconds': round(time.monotonic() - started, 3), **frame_diagnostics(columns)}
    return row, e, result


def save_candidate(folder, tag, row, e, result):
    filename = (f'{tag}_{row["family"]}_{row["variant"]}_'
                f'{row["angle"]:.5f}_{row["asymmetry"]:.5f}.npz')
    np.savez_compressed(folder / filename, E=e, W=result.witness, weights=result.weights,
                        bases=result.bases, labels=result.labels,
                        white_noise_offset=result.support_offset, detected_support=result.detected_support)
    row['candidate'] = filename


def record(stream, row):
    line = json.dumps(row, sort_keys=True)
    print(line, flush=True)
    stream.write(line + '\n')
    stream.flush()


def polish(stream, args, candidates):
    prior_rows = [json.loads(line) for line in args.polish.read_text().splitlines()]
    seeds = {}
    for row in prior_rows:
        if row['support_estimate'] < 0.790 and row['overlap_graph_connected']:
            key = row['family'], row['variant']
            if key not in seeds or row['support_estimate'] < seeds[key]['support_estimate']:
                seeds[key] = row
    if args.family:
        seeds = {key: value for key, value in seeds.items() if key[0] == args.family}
    index, count = args.part
    for item_index, seed in enumerate(seeds.values()):
        if item_index % count != index:
            continue
        family, variant = seed['family'], seed['variant']
        # All polish evaluations use the same, stronger oracle settings as the starting point.
        best = None
        warm = None

        def evaluate_candidate(parameters):
            nonlocal best, warm
            angle, asymmetry = parameters
            row, e, result = evaluate((family, angle, asymmetry, variant), iterations=args.iterations,
                                      max_patterns=args.max_patterns, restarts=args.restarts, initial=warm)
            row['stage'] = 'polish'
            if best is None or row['support_estimate'] < best[0]['support_estimate']:
                best = (row.copy(), e, result)
            warm = (result.bases, result.labels)
            record(stream, row)
            return row['support_estimate']

        start = (seed['angle'], seed['asymmetry'])
        angle_step = 0.08
        asymmetric_step = 0.1
        simplex = [start, (start[0] + angle_step, start[1]), (start[0], start[1] + asymmetric_step)]
        min_angle = max(0.01, start[0] - 0.14)
        bounds = ((min_angle, start[0] + 0.14), (start[1] - 0.22, start[1] + 0.22))
        minimize(evaluate_candidate, start, method='Nelder-Mead', bounds=bounds,
                 options={'initial_simplex': simplex, 'maxfev': args.polish_evaluations})
        chosen, _, rough = best
        winning = (family, chosen['angle'], chosen['asymmetry'], variant)
        row, e, result = evaluate(winning, iterations=2*args.iterations,
                                  max_patterns=args.max_patterns, restarts=args.restarts,
                                  initial=(rough.bases, rough.labels))
        row['stage'] = 'polish-minimum'
        save_candidate(candidates, 'polish', row, e, result)
        record(stream, row)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('batch', choices=['bridge', 'symmetric', 'representative', 'benchmark', 'certificate-fixtures'])
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--iterations', type=int, default=8)
    parser.add_argument('--max-patterns', type=int, default=160)
    parser.add_argument('--restarts', type=int, default=2)
    parser.add_argument('--polish', type=Path)
    parser.add_argument('--polish-evaluations', type=int, default=12)
    parser.add_argument('--family', choices=FAMILIES)
    parser.add_argument('--point', nargs=3, metavar=('ANGLE', 'ASYMMETRY', 'VARIANT'))
    parser.add_argument('--initial-file', type=Path,
                        help='Include the basis pool from a NumPy candidate snapshot')
    parser.add_argument('--skip-existing', type=Path, nargs='+', default=[])
    parser.add_argument('--lp-ipm', action='store_true',
                        help='Use HiGHS interior point for degenerate structured LPs')
    parser.add_argument('--part', nargs=2, type=int, metavar=('INDEX', 'COUNT'), default=(0, 1))
    args = parser.parse_args()
    if args.lp_ipm:
        from scipy.optimize import OptimizeWarning, linprog

        def interior_point(*positional, **keywords):
            keywords['method'] = 'highs-ipm'
            keywords['options'] = {**keywords.get('options', {}), 'run_crossover': 'off'}
            with warnings.catch_warnings():
                warnings.filterwarnings('ignore', message='Unrecognized options detected', category=OptimizeWarning)
                return linprog(*positional, **keywords)

        column_oracle.linprog = interior_point
    candidates = args.output.resolve().parent / 'candidates'
    candidates.mkdir(exist_ok=True)
    with args.output.open('x') as stream:
        if args.polish:
            polish(stream, args, candidates)
            return
        existing = set()
        for path in args.skip_existing:
            for line in path.read_text().splitlines():
                row = json.loads(line)
                existing.add((row['family'], row['angle'], row['asymmetry'], row['variant']))
        index, count = args.part
        if not 0 <= index < count:
            parser.error('--part requires 0 <= INDEX < COUNT')
        points = schedule(args.batch)
        if args.point is not None:
            if args.family is None:
                parser.error('--point requires --family')
            angle, asymmetry, variant = args.point
            points = [(args.family, float(angle), float(asymmetry), int(variant))]
        initial = None
        if args.initial_file:
            with np.load(args.initial_file, allow_pickle=False) as snapshot:
                initial = (snapshot['bases'], snapshot['labels'])
        for k, point in enumerate(points):
            if k % count != index or point in existing:
                continue
            if args.family and point[0] != args.family:
                continue
            row, e, result = evaluate(point, iterations=args.iterations,
                                      max_patterns=args.max_patterns, restarts=args.restarts, initial=initial)
            if row['support_estimate'] < 0.795 or (row['primal'] < 0.790 and row['support_estimate'] < 0.82):
                save_candidate(candidates, args.output.stem, row, e, result)
            record(stream, row)


if __name__ == '__main__':
    main()
