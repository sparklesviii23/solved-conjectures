"""Stabilizer-moment column generation for the unweighted 12-ray A5 orbit."""

import argparse
from itertools import permutations
import json
from pathlib import Path
import sys

import numpy as np
from scipy.optimize import linprog

from run_structured import geometric_columns
from structured_frames import even, frame_diagnostics

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'search'))
from oracle import separate


def axes():
    """[outcome, stabilizer character, coordinate] for the standard representation."""
    transform = np.zeros((5, 4))
    for j in range(4):
        transform[:j+1, j] = 1 / np.sqrt((j+1)*(j+2))
        transform[j+1, j] = -(j+1)*transform[0, j]
    frequencies = np.exp(2j*np.pi*np.outer(np.arange(1, 5), np.arange(5))/5) / np.sqrt(5)
    result = []
    for p in permutations(range(5)):
        if not even(p):
            continue
        rotated = frequencies[:, p] @ transform
        if not any(abs(np.vdot(orbit[0], rotated[0])) > 1-1e-10 for orbit in result):
            result.append(rotated)
    assert len(result) == 12
    return np.array(result)


def moments(fourier_axes, bases, labels):
    outcome_axes = fourier_axes[labels]
    coordinates = np.einsum('brki,bir->brk', outcome_axes.conj(), bases)
    return np.sum(np.abs(coordinates)**2, axis=1)


def solve_moments(iterations=14):
    fourier_axes = axes()
    n = len(fourier_axes)
    columns = fourier_axes[:, 0].T * np.sqrt(4/n)
    bases, labels = geometric_columns(columns)
    target_slope = np.array([3., -1., -1.])
    target_white = np.ones(3)
    records = []
    for i in range(iterations):
        strategy = moments(fourier_axes, bases, labels)
        a_eq = np.column_stack([np.vstack([strategy[:, :3].T, np.ones(len(strategy))]),
                                np.r_[-target_slope, 0.]])
        objective = np.r_[np.zeros(len(strategy)), -1.]
        lp = linprog(objective, A_eq=a_eq, b_eq=np.r_[target_white, 1.], bounds=(0, None), method='highs-ds')
        if not lp.success:
            raise RuntimeError(lp.message)
        visibility = float(lp.x[-1])
        multipliers = np.r_[-lp.eqlin.marginals[:3], 0.]
        witness = np.einsum('k,aki,akj->aij', multipliers, fourier_axes, fourier_axes.conj())
        support_offset = multipliers[:3] @ target_white
        active = lp.x[:-1] > 1e-11
        separation = separate(witness, incumbent=-lp.eqlin.marginals[-1], seed=17+i,
                              max_patterns=256, restarts=2, sweeps=20, random_bases=150,
                              starts=bases[active])
        discovered = float(separation.detected_support-support_offset)
        records.append({'iteration': i+1, 'primal': visibility, 'support_estimate': discovered,
                        'majorant': float(separation.support_majorant-support_offset),
                        'primal_residual': float(np.max(abs(a_eq @ lp.x - 1)))})
        if discovered <= visibility + 1e-7 or i == iterations-1:
            break
        order = np.argsort(separation.scores)[-96:]
        bases = np.concatenate([bases, separation.bases[order]])
        labels = np.concatenate([labels, separation.labels[order]])
    return ({'family': 'A5', 'angle': 0., 'asymmetry': 0., 'variant': 0,
             'iterations': len(records), 'status': 'moment-lp', 'history': records,
             **records[-1], **frame_diagnostics(columns)}, bases[active], labels[active], lp.x[:-1][active], witness)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    parser.add_argument('--iterations', type=int, default=14)
    args = parser.parse_args()
    row, _, _, _, _ = solve_moments(args.iterations)
    with args.output.open('x') as stream:
        stream.write(json.dumps(row, sort_keys=True) + '\n')
    print(json.dumps(row, sort_keys=True))


if __name__ == '__main__':
    main()
