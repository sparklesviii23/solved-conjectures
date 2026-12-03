"""Reproducible exploratory ququart search, with no float-only certificates."""
import argparse
import json
from dataclasses import dataclass
from itertools import product
from pathlib import Path
from time import perf_counter

import numpy as np

from calibrate import double_tetra, hesse, tetra_flags
from oracle import decode, encode, outer, separate, solve


@dataclass
class Proposal:
    name: str
    factors: np.ndarray
    owners: np.ndarray
    initial: object = None
    transfer: object = None

    @property
    def effects(self):
        out = np.zeros((int(max(self.owners)) + 1, 4, 4), dtype=complex)
        np.add.at(out, self.owners, outer(self.factors))
        return out


def whiten(factors):
    vals, basis = np.linalg.eigh(factors.T @ factors.conj())
    return factors @ ((basis * vals ** (-.5)) @ basis.conj().T).T


def frame(rng, ranks, weight_scale=0., real_fraction=0.):
    rows = rng.normal(size=(sum(ranks), 4)) + 1j * (1 - real_fraction) * rng.normal(size=(sum(ranks), 4))
    rows *= np.exp(weight_scale * rng.normal(size=(len(rows), 1)))
    owners = np.repeat(np.arange(len(ranks)), ranks)
    return whiten(rows), owners


def frame_from_effects(effects):
    values, vectors = np.linalg.eigh(effects)
    owners, slots = np.where(values > 1e-9)
    rows = vectors[owners, :, slots] * np.sqrt(values[owners, slots])[:, None]
    return rows, owners


def rotate(rows, i, j, angle, phase):
    left, right = rows[i].copy(), rows[j].copy()
    c, s = np.cos(angle), np.sin(angle)
    rows[i] = c * left + s * phase * right
    rows[j] = c * right - s * phase.conjugate() * left


def coupling(rng, landmark, angle, kind, split=1):
    effects, initial, witness, exact = landmark()
    rows, owners = frame_from_effects(effects)
    if split > 1:
        probabilities = rng.dirichlet(np.ones(split) * 2)
        flag = rows[-1].copy()
        rows[-1] *= np.sqrt(probabilities[0])
        rows = np.concatenate((rows, np.sqrt(probabilities[1:, None]) * flag))
        owners = np.arange(len(rows))
        bases, labels = initial
        initial = (np.tile(bases, (split, 1, 1)),
                   np.concatenate([np.where(labels == len(effects) - 1,
                                            len(effects) - 1 + slot, labels)
                                   for slot in range(split)]))
    left, right = (range(9), range(9, len(rows))) if kind == 'hesse' else (range(4), range(4, len(rows)))
    for i, j in product(left, right):
        varied = angle * rng.uniform(.4, 1) / np.sqrt(len(right))
        rotate(rows, i, j, varied, np.exp(2j * np.pi * rng.random()))
    for i, j in zip(left, list(left)[1:]):
        rotate(rows, i, j, angle * rng.uniform(-.5, .5), np.exp(2j * np.pi * rng.random()))
    trace = np.trace(effects, axis1=-2, axis2=-1).real
    baseline = trace[:, None, None] * np.eye(4) / 4
    support = float(np.einsum('aij,aji->', witness, baseline + exact * (effects - baseline)).real)
    transfer_witness = np.concatenate((witness, np.repeat(witness[-1:], split - 1, axis=0)))
    return Proposal(f'{kind}-{angle:.5f}-split{split}', rows, owners, initial, (transfer_witness, support))


def geometry(effects):
    # Remove the identity direction from the domain, using an orthonormal basis.
    _, _, right = np.linalg.svd(np.r_[np.ones(4), np.zeros(12)][None, :])
    traceless_basis = decode(right[1:], 4)
    comm = effects[:, None] @ traceless_basis - traceless_basis @ effects[:, None]
    comm_singular = np.linalg.svd(encode(1j * comm).transpose(0, 2, 1).reshape(-1, 15), compute_uv=False)
    support = []
    ranks = []
    for effect in effects:
        eig, vectors = np.linalg.eigh(effect)
        rank = int(np.sum(eig > 1e-8))
        ranks.append(rank)
        local_vectors = vectors[:, -rank:]
        local_basis = decode(np.eye(rank * rank), rank)
        support.append(encode(local_vectors @ local_basis @ local_vectors.conj().T))
    all_support = np.concatenate(support)
    support_singular = np.linalg.svd(all_support, compute_uv=False)
    return ranks, float(comm_singular[-1]), float(support_singular[-1]) if len(all_support) <= 16 else 0.


def noise(effects):
    return np.trace(effects, axis1=-2, axis2=-1).real[:, None, None] * np.eye(4) / 4


def crossing(witness, cap, effects):
    baseline = noise(effects)
    offset = np.einsum('aij,aji->', witness, baseline).real
    slope = np.einsum('aij,aji->', witness, effects - baseline).real
    return float((cap - offset) / slope) if slope > 1e-9 else None


def generate(seed, scale):
    rng = np.random.default_rng(seed)
    for n in range(6, 17):
        for rep in range(scale):
            rows, owners = frame(rng, [1] * n, [0., .28, .50][(n + rep) % 3], [0., .65][rep % 2])
            yield Proposal(f'random-rank1-n{n}-{rep}', rows, owners)
    for kind, landmark in [('hesse', hesse), ('two-tetra', double_tetra), ('double-flag', lambda: tetra_flags(4))]:
        angles = [.22, .40, .72] if kind == 'hesse' else [.0005, .01, .09, .32]
        for angle in angles:
            splits = [1, 2, 4, 7] if kind == 'hesse' else [1]
            for split in splits:
                yield coupling(rng, landmark, angle, kind, split)
    for family in [(2,), (2, 2), (3,)]:
        max_n = 16 - sum(rank * rank for rank in family) + len(family)
        for n in range(6, max_n + 1):
            for rep in range(scale):
                rows, owners = frame(rng, [*family, *[1] * (n - len(family))], .27 + rep * .1)
                pattern = ''.join(map(str, family))
                yield Proposal(f'mixed-{pattern}-n{n}-{rep}', rows, owners)
    # These near the Hesse shape have one rank-2/3 effect, sharing the original
    # flag direction and chosen qutrit effects. The coarse graining only
    # initializes the effect. Complex row rotations move every constituent.
    ef, _, _, _ = hesse()
    constructive_rows, _ = frame_from_effects(ef)
    for rank in [2, 3]:
        for angle in [.22, .45, .75]:
            rows = constructive_rows.copy()
            owners = np.r_[np.arange(9 - (rank - 1)) + 1, np.zeros(rank, dtype=int)]
            for k in range(9):
                rotate(rows, k, 9, angle * rng.uniform(.3, 1), np.exp(2j * np.pi * rng.random()))
            yield Proposal(f'mixed-hesse-rank{rank}-{angle:.2f}', rows, owners)


def fit(proposal, seed, iterations, full=False):
    effects = proposal.effects
    options = dict(max_patterns=None, random_bases=550, sweeps=32, restarts=4) if full else dict(
        max_patterns=200, random_bases=96, sweeps=14, restarts=2)
    stop_above = None if full else .798
    return solve(effects, seed=seed, max_iterations=iterations, initial=proposal.initial,
                 stop_above=stop_above, **options)


def refine(proposal, fitted, seed, cycles, iteration_budget):
    """Alternate dual learning with backtracked Stiefel steps and re-fitting."""
    current = proposal
    current_fit = fitted
    for cycle in range(cycles):
        effects = current.effects
        witness, cap = current_fit.witness, current_fit.detected_support
        cross = crossing(witness, cap, effects)
        if current.transfer is not None:
            w, bound = current.transfer
            transfer_value = crossing(w, bound, effects)
            if transfer_value is not None and (cross is None or transfer_value < cross):
                witness, cap, cross = w, bound, transfer_value
        if cross is None:
            break
        v = np.clip(cross, 0, 1)
        noisy_w = v * witness + (1 - v) * noise(witness)
        gradient = np.einsum('kij,kj->ki', noisy_w[current.owners], current.factors)
        norm = np.linalg.norm(gradient)
        if norm < 1e-12:
            break
        for step in [.14, .07, .035, .0175]:
            factors = whiten(current.factors + step * gradient / norm)
            guess = Proposal(f'{proposal.name}-polish{cycle + 1}', factors, current.owners,
                             (current_fit.bases, current_fit.labels), current.transfer)
            improved = crossing(witness, cap, guess.effects)
            if improved is not None and improved < cross - 1e-8:
                current = guess
                break
        else:
            break
        current_fit = fit(current, seed + cycle, iteration_budget, full=cycle + 1 == cycles)
        yield current, current_fit


def record(destination, proposal, result, dt, save=False):
    effects = proposal.effects
    ranks, comm, independence = geometry(effects)
    row = dict(name=proposal.name, n=len(effects), ranks=ranks, commutator_min=comm,
               extremality_min=independence, restricted_primal=result.visibility,
               detected_crossing=result.support_estimate, ky_fan_crossing=result.majorant_visibility,
               primal_residual=result.primal_residual, status=result.status, iterations=result.iterations,
               elapsed_s=dt)
    if proposal.transfer is not None:
        transfer_value = crossing(*proposal.transfer, effects)
        if transfer_value is not None:
            row['landmark_transfer_crossing'] = transfer_value
    if save or min(result.visibility, row.get('landmark_transfer_crossing', 1)) < .79:
        data = dict(E=effects, W=result.witness, cap=result.visibility+result.support_offset,
                    detected_cap=result.detected_support, bases=result.bases, labels=result.labels,
                    weights=result.weights, visibility=result.visibility, factors=proposal.factors,
                    owners=proposal.owners)
        if proposal.transfer is not None:
            data['landmark_W'], data['landmark_cap'] = proposal.transfer
        np.savez_compressed(destination / 'candidates' / f'{proposal.name}.npz', **data)
        row['file'] = f'candidates/{proposal.name}.npz'
    with (destination / 'runs.jsonl').open('a') as log:
        log.write(json.dumps(row) + '\n')
    print(json.dumps(row), flush=True)
    return row


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--seed', type=int, default=391047)
    parser.add_argument('--repetitions', type=int, default=1)
    parser.add_argument('--iterations', type=int, default=18)
    parser.add_argument('--polish-count', type=int, default=4)
    parser.add_argument('--polish-cycles', type=int, default=2)
    parser.add_argument('--polish-iterations', type=int, default=28)
    parser.add_argument('--filter', default='')
    parser.add_argument('--labels', type=int, nargs='+')
    parser.add_argument('--resume', action='store_true')
    parser.add_argument('--out', type=Path, default=Path(__file__).resolve().parent)
    args = parser.parse_args()
    (args.out / 'candidates').mkdir(parents=True, exist_ok=True)
    polished = []
    log = args.out / 'runs.jsonl'
    completed = {json.loads(line)['name'] for line in log.read_text().splitlines()} if args.resume and log.exists() else set()
    for trial, proposal in enumerate(generate(args.seed, args.repetitions)):
        if args.filter not in proposal.name or proposal.name in completed:
            continue
        if args.labels and int(max(proposal.owners)) + 1 not in args.labels:
            continue
        start = perf_counter()
        result = fit(proposal, args.seed + trial, args.iterations)
        row = record(args.out, proposal, result, perf_counter() - start)
        score = min(row['detected_crossing'], row.get('landmark_transfer_crossing', 1))
        polished.append((score, trial, proposal, result))
    for _, trial, proposal, fitted in sorted(polished)[:args.polish_count]:
        start = perf_counter()
        for improvement, result in refine(proposal, fitted, args.seed + trial + 1000,
                                          args.polish_cycles, args.polish_iterations):
            record(args.out, improvement, result, perf_counter() - start, save=True)
            start = perf_counter()


if __name__ == '__main__':
    main()
