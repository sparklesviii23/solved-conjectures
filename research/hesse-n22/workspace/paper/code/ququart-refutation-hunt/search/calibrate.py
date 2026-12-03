"""Replay analytical landmark seeds and independently search their witnesses."""
import argparse
import json
from itertools import combinations, product
from pathlib import Path
from time import perf_counter

import numpy as np

from oracle import outer, separate, solve, solve_moments


def hesse():
    omega = np.exp(2j * np.pi / 3)
    fiducial = np.array([0, 1, -1]) / np.sqrt(2)
    rays = np.array([np.roll(fiducial * omega ** (z * np.arange(3)), x)
                     for z in range(3) for x in range(3)])
    full = np.zeros((10, 4), dtype=complex)
    full[:9, :3] = rays / np.sqrt(3)
    full[9, 3] = 1
    effects = outer(full)
    bases, labels = [], []
    for comb in combinations(range(9), 3):
        left, singular, right = np.linalg.svd(rays[list(comb)].T)
        if singular[-1] < 1e-8:
            continue
        h, m, small = singular
        u = (h + m) / (3 - small)
        leak = np.sqrt(1 - u * u)
        for sign in [-1, 1]:
            basis = np.zeros((4, 4), dtype=complex)
            basis[:3, :3] = (left * [1, 1, u]) @ right
            basis[:3, 3] = -sign * leak * left[:, 2]
            basis[3, :3] = sign * leak * right[2]
            basis[3, 3] = u
            bases.append(basis)
            labels.append((*comb, 9))
    witness = effects.copy()
    witness[:9] *= 3
    witness[:9] -= .68 * np.eye(4)
    witness[:9, 3, 3] += small
    witness[9] = 0
    return effects, (np.asarray(bases), np.asarray(labels)), witness, (4 * u * u - 1) / 3


def tetra_rays():
    omega = np.exp(2j * np.pi / 3)
    return np.array([[1, 0], *[[1 / np.sqrt(3), np.sqrt(2 / 3) * omega ** j] for j in range(3)]])


def pair_axes(a, b):
    overlap = np.vdot(a, b)
    b = b * overlap.conjugate() / abs(overlap)
    return (a + b) / np.linalg.norm(a + b), (a - b) / np.linalg.norm(a - b)


def tetra_flags(d, coarse=False):
    tetra = np.pad(tetra_rays(), ((0, 0), (0, d - 2)))
    flags = np.eye(d)[2:]
    effects = np.concatenate((outer(tetra) / 2, outer(flags)))
    count = d - 2
    x, h = 1 / np.sqrt(3), np.sqrt(2 / 3)
    k = 2 * (d - 1) - count * (1 - x)
    linear = 2 * k - 2 * count * h * h
    q = 2 * x * x / (linear + np.sqrt(linear * linear - 4 * k * k * x * x))
    p = count * q
    g = (1 - x + h / np.sqrt(1 - 2 * p)) / 2
    bases, labels = [], []
    for i, j in combinations(range(4), 2):
        plus, minus = pair_axes(tetra[i], tetra[j])
        for f, flag in enumerate(flags):
            for sign in [-1, 1]:
                diff = np.sqrt(.5 - p) * minus + sign * np.sqrt(p) * flag
                completion = np.sqrt(2 * p) * minus - sign * np.sqrt(1 - 2 * p) * flag
                columns = [plus / np.sqrt(2) + diff, plus / np.sqrt(2) - diff, completion]
                label = [i, j, 4 + f]
                if d == 4:
                    columns.append(flags[1 - f])
                    bases.append(np.column_stack(columns))
                    labels.append((*label, 4 + f))
                    label.append(5 - f)
                bases.append(np.column_stack(columns))
                labels.append(tuple(label))
    witness = np.zeros_like(effects)
    witness[:4] = outer(tetra) - .8 * np.eye(d) + g * outer(flags).sum(axis=0)
    labels = np.asarray(labels)
    if coarse and d == 4:
        effects[4] += effects[5]
        effects = effects[:5]
        witness = witness[:5]
        labels = np.minimum(labels, 4)
    return effects, (np.asarray(bases), labels), witness, 1 - d * q


def double_tetra():
    low = np.pad(tetra_rays(), ((0, 0), (0, 2)))
    high = np.pad(tetra_rays(), ((0, 0), (2, 0)))
    rays = np.concatenate((low, high))
    effects = outer(rays) / 2
    x = 1 / np.sqrt(3)
    p, q = np.sqrt((1 + x) / 2), np.sqrt((1 - x) / 2)
    c = (2 * p * q + np.sqrt((2 * p * q) ** 2 - (1 + 2 * p * p) * (2 * q * q - 1))) / (1 + 2 * p * p)
    s = np.sqrt(1 - c * c)
    a = c / ((1 + 2 * p * p) * c - 2 * p * q)
    b = (1 - a) / 2
    bases, labels = [], []
    for left, right in product(combinations(range(4), 2), repeat=2):
        first_sum, first_diff = pair_axes(*low[list(left)])
        second_sum, second_diff = pair_axes(*high[list(right)])
        for phase in [1, -1, 1j, -1j]:
            first_mix = c * first_diff + phase * s * second_diff
            second_mix = c * second_diff - phase.conjugate() * s * first_diff
            bases.append(np.column_stack((first_sum + first_mix, first_sum - first_mix,
                                          second_sum + second_mix, second_sum - second_mix)) / np.sqrt(2))
            labels.append((*left, *(4 + i for i in right)))
    witness = a * outer(rays)
    planes = (np.diag([1, 1, 0, 0]), np.diag([0, 0, 1, 1]))
    witness[:4] -= a * planes[0] + b * planes[1]
    witness[4:] -= a * planes[1] + b * planes[0]
    return effects, (np.asarray(bases), np.asarray(labels)), witness, c * c


def sic():
    """Construct the published Weyl–Heisenberg SIC fiducial in dimension four."""
    z = np.exp(1j * np.pi / 4)
    golden = (1 + np.sqrt(5)) / 2
    v = np.asarray([np.sqrt(2), z * (1 - z) * (golden ** 1.5 + z.conjugate()),
                    (2 - np.sqrt(2)) * 1j, z * (1 - z) * (golden ** 1.5 - z.conjugate())])
    v /= np.linalg.norm(v)
    rays = np.asarray([np.roll(v * 1j ** (clock * np.arange(4)), shift)
                       for clock in range(4) for shift in range(4)])

    overlap_residual = np.max(abs(abs(rays @ rays.conj().T) ** 2 - (.8 * np.eye(16) + .2)))
    assert overlap_residual < 1e-9
    effects = outer(rays) / 4
    # Use all 1,820 independent labeled four-tuples, each with a polar seed.
    labels = np.asarray(tuple(combinations(range(len(rays)), 4)))
    left, _, right = np.linalg.svd(rays[labels].swapaxes(-1, -2))
    return effects, (left @ right, labels), None, None



def invariant_moments(name, effects):
    n, d, _ = effects.shape
    if name == 'ququart-sic':
        return None
    if name == 'two-tetra':
        planes = np.array([np.diag([1, 1, 0, 0]), np.diag([0, 0, 1, 1])])
        return np.array([2 * effects, np.repeat(planes, 4, axis=0)])
    useful = 9 if name == 'flagged-hesse' else 4
    weights = np.trace(effects, axis1=-2, axis2=-1).real
    signal, trace, leakage = (np.zeros_like(effects) for _ in range(3))
    signal[:useful] = effects[:useful] / weights[:useful, None, None]
    trace[:useful] = np.eye(d)
    leakage[:useful] = effects[useful:].sum(axis=0)
    if name == 'double-flag-tetra':
        diagonal = np.zeros_like(effects)
        diagonal[useful:] = effects[useful:]
        return np.array([signal, trace, leakage, diagonal])
    return np.array([signal, trace, leakage])

def calibrate(name, fixture, arguments, destination):
    effects, initial, witness, expected = fixture()
    start = perf_counter()
    result = solve(effects, initial=initial, max_iterations=arguments.iterations,
                   restarts=arguments.restarts, sweeps=arguments.sweeps,
                   random_bases=arguments.random_bases, max_patterns=None, warm=False)
    row = dict(name=name, dimension=effects.shape[-1], labels=len(effects), expected=expected,
               restricted_primal=result.visibility, oracle_detected_crossing=result.support_estimate,
               oracle_ky_fan_crossing=result.majorant_visibility, oracle_status=result.status,
               primal_residual=result.primal_residual, iterations=result.history,
               seconds=perf_counter() - start)
    if witness is not None:
        trace = np.trace(effects, axis1=1, axis2=2).real
        noise = trace[:, None, None] * np.eye(effects.shape[-1]) / effects.shape[-1]
        offset = np.einsum('aij,aji->', witness, noise).real
        slope = np.einsum('aij,aji->', witness, effects - noise).real
        support = offset + expected * slope
        found = separate(witness, seed=13, incumbent=support, restarts=6, sweeps=55,
                         max_patterns=None, random_bases=1500, starts=initial[0])
        row['archived_witness'] = dict(detected_crossing=(found.detected_support - offset) / slope,
                                      expected_support=support, detected_residual=found.detected_support-support,
                                      ky_fan_crossing=(found.support_majorant - offset) / slope,
                                      optimized_patterns=found.patterns_optimized,
                                      screened_patterns=found.patterns_screened)
    moments = invariant_moments(name, effects)
    if moments is not None:
        row['moment_iterations'] = solve_moments(effects, moments, initial=initial)
    extra = {} if witness is None else {'archived_W': witness, 'archived_cap': support}
    np.savez_compressed(destination / f'{name}.npz', E=effects, W=result.witness,
                        cap=result.visibility + result.support_offset,
                        labels=result.labels, bases=result.bases, weights=result.weights,
                        visibility=result.visibility, **extra)
    short = {key: value for key, value in row.items() if key not in ('iterations', 'moment_iterations')}
    if 'moment_iterations' in row:
        short['moment_final'] = row['moment_iterations'][-1]
    print(json.dumps(short), flush=True)
    return row


def main():
    fixtures = {'flagged-hesse': hesse, 'double-flag-tetra': lambda: tetra_flags(4),
                'two-tetra': double_tetra, 'qutrit-flag-tetra': lambda: tetra_flags(3),
                'coarse-flag-tetra': lambda: tetra_flags(4, coarse=True), 'ququart-sic': sic}
    parser = argparse.ArgumentParser()
    parser.add_argument('names', nargs='*')
    parser.add_argument('--iterations', type=int, default=30)
    parser.add_argument('--restarts', type=int, default=3)
    parser.add_argument('--sweeps', type=int, default=28)
    parser.add_argument('--random-bases', type=int, default=160)
    parser.add_argument('--out', type=Path, default=Path(__file__).resolve().parent / 'calibration')
    arguments = parser.parse_args()
    arguments.out.mkdir(parents=True, exist_ok=True)
    rows = []
    for name in arguments.names or fixtures:
        rows.append(calibrate(name, fixtures[name], arguments, arguments.out))
        (arguments.out / 'calibration.json').write_text(json.dumps(rows, indent=2) + '\n')


if __name__ == '__main__':
    main()
