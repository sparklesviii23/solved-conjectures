"""Numerical nine-contact portfolio search at visibility 3/4."""

import argparse
import gzip
from itertools import combinations
import json
from pathlib import Path

import clarabel
import numpy as np
from scipy.linalg import null_space
from scipy.optimize import minimize
from scipy.sparse import csc_matrix

VISIBILITY = 3 / 4
OFFSET = (1 - VISIBILITY) / 3
POLE_MIXING = 0.045
TRACE_FLOOR = 0.19531
BLOCK_VISIBILITY = (1 + np.sqrt(2 / 3)) / (4 - 2 * np.sqrt(2 / 3))
BLOCK_THRESHOLD = (1 - VISIBILITY / BLOCK_VISIBILITY) / 2
PAIR = np.array(list(combinations(range(9), 2)))
TRIPLE = np.array(list(combinations(range(9), 3)))
PAULI = np.array([np.eye(2), [[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])


def pack(array):
    return np.stack((array.real, array.imag), axis=-1).tolist()


def unpack(array):
    values = np.array(array)
    return values[..., 0] + 1j * values[..., 1]


def parseval(frame):
    left, _, right = np.linalg.svd(frame, full_matrices=False)
    return left @ right


def hesse():
    rays = []
    for plane in range(3):
        for phase in range(3):
            ray = np.zeros(3, dtype=complex)
            ray[(plane + 1) % 3] = 1
            ray[(plane + 2) % 3] = -np.exp(2j * np.pi * phase / 3)
            rays.append(ray / np.sqrt(6))
    return np.array(rays)


def nearly_reducible(rng):
    theta = rng.uniform(0, 2 * np.pi, size=8)
    amplitude = rng.lognormal(sigma=rng.uniform(0.015, 1.2), size=8)
    phase = rng.uniform(0, 2 * np.pi, size=8)
    latitude = rng.beta(0.6, 0.6, size=8)
    belt = rng.integers(0, 4)
    if belt:
        latitude[belt:] = rng.uniform(.2, .8)
    plane = parseval(amplitude[:, None] * np.stack((np.sqrt(1 - latitude),
                         np.sqrt(latitude) * np.exp(1j * theta)), axis=1))
    third = (rng.normal(size=8) + 1j * rng.normal(size=8)) * 10**rng.uniform(-3.5, -0.35)
    rows = np.column_stack((plane * np.exp(1j * phase[:, None]), third))
    return parseval(np.concatenate((rows, [[0, 0, 1]])))


def axial(c, spill):
    phase = np.exp(np.outer(2j * np.pi * np.arange(7) / 7, [0, 1, 3]))
    ring = phase * np.sqrt(np.array([1 - c, 1, spill]) / 7)
    return np.concatenate(([[np.sqrt(c), 0, 0], [0, 0, np.sqrt(1 - spill)]], ring))


class Geometry:
    def __init__(self, frame):
        self.frame = frame
        self.c = np.sum(abs(frame)**2, axis=1)
        self.rays = frame / np.sqrt(self.c[:, None])
        rays = self.rays
        assert np.min(self.c) > 0 and np.max(self.c) <= 1 + 1e-12
        assert np.max(abs(frame.T @ frame.conj() - np.eye(3))) < 1e-10
        complement = np.array([null_space(ray.conj()[None, :]) for ray in rays])
        self.operator = np.einsum('iak,tkl,ibl->itab', complement, PAULI, complement.conj()) / 2
        self.signed = self.operator.copy()
        self.signed[:, 0] -= OFFSET * np.eye(3)
        self.on_contacts = np.einsum('ja,it ab,jb->ijt', rays.conj(), self.operator, rays).real
        i, j = PAIR.T
        normals = np.cross(rays[i], rays[j]).conj()
        self.d = np.sum(abs(normals)**2, axis=1)
        self.d = np.minimum(self.d, 1)
        self.d[self.d < 1e-14] = 0
        self.normal_vectors = normals / np.sqrt(np.where(self.d > 0, self.d, 1))[:, None]
        self.on_normals = np.einsum('pa,itab,pb->pit', self.normal_vectors.conj(), self.signed, self.normal_vectors).real
        self.conditional_weights = np.zeros((9, len(PAIR)))
        self.conditional_weights[i, np.arange(len(PAIR))] = self.c[j] / 2
        self.conditional_weights[j, np.arange(len(PAIR))] = self.c[i] / 2
        self.k = self.polar_gradient()
        self.b1 = self.k.copy()
        self.b1[:, 0] -= OFFSET * self.c

    def polar_gradient(self):
        c = self.c
        q = (1 + 2 * 7577 / 10000) / 3
        with np.errstate(divide="ignore"):
            bracket = np.maximum(np.sqrt(q / (1 - q)) - 1 / np.sqrt(2 * np.maximum(1 - c, 0)), 0)
        z = 1e-5 + (1 - (72139 / 100000 - 55703 / 1000000) * c) * bracket**2
        unweighted = self.rays[TRIPLE].transpose(0, 2, 1)
        weighted = unweighted * np.sqrt(z[TRIPLE])[:, None, :]
        left, _, right = np.linalg.svd(weighted)
        probability = abs(np.linalg.det(unweighted))**2 * np.prod(c[TRIPLE], axis=1)
        assert abs(np.sum(probability) - 1) < 1e-12
        basis = (left @ right).transpose(0, 2, 1)
        column_cost = np.einsum('spa,sptab,spb->spt', basis.conj(), self.operator[TRIPLE], basis).real
        gradient = np.zeros((9, 4))
        np.add.at(gradient, TRIPLE, probability[:, None, None] * column_cost)
        return gradient

    def pair_cuts(self, values):
        i, j = PAIR.T
        row = np.arange(len(PAIR))
        d = self.d
        x = 1 - d
        a = np.sum(self.on_contacts[i, j] * values[i], axis=1)
        b = np.sum(self.on_contacts[j, i] * values[j], axis=1)
        discriminant = np.sqrt(d * (a + b)**2 + x * (a - b)**2)
        nonzero = np.where(discriminant > 0, discriminant, 1)
        da = (1 - ((a + b) * d + (a - b) * x) / nonzero) / 2
        db = (1 - ((a + b) * d - (a - b) * x) / nonzero) / 2
        best_normal = np.argmin(np.einsum('pit,it->pi', self.on_normals, values), axis=1)
        gradients = np.zeros((len(PAIR), 9, 4))
        gradients[row, i] = da[:, None] * self.on_contacts[i, j]
        gradients[row, j] = db[:, None] * self.on_contacts[j, i]
        gradients[row, i, 0] -= OFFSET * d
        gradients[row, j, 0] -= OFFSET * d
        gradients[row, best_normal] += d[:, None] * self.on_normals[row, best_normal]
        gradients[d == 0] = 0
        return gradients

    def binary_cuts(self, values):
        i, j = PAIR.T
        signed_costs = np.einsum('it,itab->iab', values, self.signed)
        eigenvalue, v = np.linalg.eigh(signed_costs[i] - signed_costs[j])
        projectors = np.einsum('pak,pk,pbk->pab', v, eigenvalue < 0, v.conj())
        cuts = np.zeros((len(PAIR), 9, 4))
        row = np.arange(len(PAIR))
        cuts[row, i] = np.einsum('pab,ptba->pt', projectors, self.signed[i]).real
        cuts[row, j] = np.einsum('pab,ptba->pt', np.eye(3) - projectors, self.signed[j]).real
        return cuts

    def block_cut(self, axis):
        mass = self.c * abs(self.rays.conj() @ axis)**2
        gradient = mass[:, None] * np.einsum('a,itab,b->it', axis.conj(), self.operator, axis).real
        gradient[:, 0] -= BLOCK_THRESHOLD * self.c / 3
        return gradient

    def worst_block(self, values, seeds, limit=5):
        costs = np.einsum('it,itab->iab', values, self.operator)
        contact = self.c[:, None, None] * self.rays[:, :, None] * self.rays.conj()[:, None, :]

        def evaluate(raw):
            f = raw[:3] + 1j * raw[3:]
            norm = np.linalg.norm(f)
            f /= norm
            pf = contact @ f
            af = costs @ f
            ap = (pf @ f.conj()).real
            bp = (af @ f.conj()).real
            j = np.sum(ap * bp)
            der = 2 * (bp @ pf + ap @ af - 2 * j * f) / norm
            return j, np.concatenate((der.real, der.imag))

        trials = [(evaluate(np.r_[axis.real, axis.imag])[0], axis) for axis in seeds]
        results = []
        for _, axis in sorted(trials, key=lambda item: item[0])[:limit]:
            result = minimize(evaluate, np.r_[axis.real, axis.imag], jac=True, method='BFGS',
                              options={'gtol': 1e-10})
            axis = result.x[:3] + 1j * result.x[3:]
            results.append((result.fun, axis / np.linalg.norm(axis)))
        return min(results, key=lambda item: item[0])


def fixed_trace_conditional(geo, values):
    signed = np.einsum('pit,it->pi', geo.on_normals, values)
    adaptive = np.min(signed, axis=1)
    # Replace the adaptive normal choice by each fixed default in turn.
    base = np.einsum('pit,it->p', geo.pair_cuts(values), values) - geo.d * adaptive
    terms = base[:, None] + geo.d[:, None] * signed
    return geo.conditional_weights @ terms


def solve(geo, rng, mode, enforce_binary, enforce_block, max_rounds, exception):
    """Solve a fixed-frame SOCP, with optional binary and block separation."""
    dimension = 37 + 2 * len(PAIR)
    weighted = np.zeros(dimension)
    weighted[:36:4] = geo.c
    positive = []
    positive_rhs = []
    soc = []

    def positive_constraint(vector, rhs=0):
        positive.append(np.pad(vector, (0, dimension - len(vector))))
        positive_rhs.append(rhs)

    def unit(index):
        vector = np.zeros(dimension)
        vector[index] = 1
        return vector

    def margin(gradient):
        positive_constraint(np.r_[gradient.ravel(), -1])

    margin(geo.b1)
    for label in range(9):
        ball = 1 - 2 * (0.001 if label == exception else POLE_MIXING)
        positive_constraint(unit(4 * label), -TRACE_FLOOR)
        soc.append([ball * unit(4 * label), *(unit(4 * label + axis) for axis in range(1, 4))])

    plane = []
    total = []
    for pair, (i, j) in enumerate(PAIR):
        d = geo.d[pair]
        a = np.zeros(dimension)
        b = np.zeros(dimension)
        a[4*i:4*i+4] = geo.on_contacts[i, j]
        b[4*j:4*j+4] = geo.on_contacts[j, i]
        disc = unit(37 + pair)
        lower = unit(37 + len(PAIR) + pair)
        soc.append([disc, np.sqrt(d) * (a + b), np.sqrt(1 - d) * (a - b)])
        plane.append((a + b - disc) / 2 - OFFSET * d * (unit(4 * i) + unit(4 * j)))
        total.append(plane[-1] + lower)
        if mode in {'pointwise', 'adaptive'}:
            for label in range(9):
                normal = np.zeros(dimension)
                normal[4*label:4*label+4] = geo.on_normals[pair, label]
                positive_constraint(d * normal - lower)
        if mode == 'pointwise' and d > 0:
            positive_constraint(total[-1] / d - unit(36))
    if mode == 'adaptive':
        for pivot_weights in geo.conditional_weights:
            positive_constraint(pivot_weights @ np.array(total) - unit(36))
    if mode == 'fixed':
        for label in range(9):
            normal_terms = np.zeros((len(PAIR), dimension))
            normal_terms[:, 4*label:4*label+4] = geo.d[:, None] * geo.on_normals[:, label]
            for pivot_weights in geo.conditional_weights:
                positive_constraint(pivot_weights @ (np.array(plane) + normal_terms) - unit(36))
        for pair in range(len(PAIR)):
            positive_constraint(unit(37 + len(PAIR) + pair))

    if mode == 'polar':
        for pair in range(len(PAIR)):
            positive_constraint(unit(37 + len(PAIR) + pair))

    starts = np.concatenate((geo.rays, np.eye(3), rng.normal(size=(7, 3)) + 1j * rng.normal(size=(7, 3))))
    starts /= np.linalg.norm(starts, axis=1)[:, None]
    if enforce_block:
        for axis in starts:
            margin(geo.block_cut(axis))
    settings = clarabel.DefaultSettings()
    settings.verbose = False
    objective = -unit(36)
    best = None
    for _ in range(max_rounds):
        rows = np.vstack((weighted, positive, *soc))
        rhs = np.r_[-3, positive_rhs, np.zeros(sum(map(len, soc)))]
        cones = [clarabel.ZeroConeT(1), clarabel.NonnegativeConeT(len(positive))]
        cones.extend(clarabel.SecondOrderConeT(len(block)) for block in soc)
        result = clarabel.DefaultSolver(csc_matrix((dimension, dimension)), objective,
                                        csc_matrix(-rows), rhs, cones, settings).solve()
        if str(result.status) not in {'Solved', 'AlmostSolved'}:
            raise RuntimeError(str(result.status))
        values = np.array(result.x[:36]).reshape(9, 4)
        upper = result.x[36]
        tested = score(geo, values, starts, mode, enforce_binary, enforce_block, limit=4)
        if best is None or tested['objective'] > best[0]['objective']:
            best = tested, values
        if best[0]['objective'] > upper - 5e-7:
            break
        if enforce_binary:
            for gradient in geo.binary_cuts(values):
                if np.sum(gradient * values) + 2e-8 < upper:
                    margin(gradient)
        if enforce_block and tested['b3_minimized_J'] - BLOCK_THRESHOLD + 2e-8 < upper:
            margin(geo.block_cut(unpack(tested['b3_axis'])))
        if not enforce_binary and not enforce_block:
            break
    return best


def score(geo, values, block_axes, mode, enforce_binary, enforce_block, limit=8):
    pair_cost = np.einsum('pit,it->p', geo.pair_cuts(values), values)
    active = geo.d > 0
    pointwise = np.full(len(PAIR), np.inf)
    pointwise[active] = pair_cost[active] / geo.d[active]
    cond = geo.conditional_weights @ pair_cost
    b1 = np.sum(geo.b1 * values)
    binaries = np.einsum('pit,it->p', geo.binary_cuts(values), values)
    block, axis = geo.worst_block(values, block_axes, limit)
    eps = (1 - np.linalg.norm(values[:, 1:], axis=1) / values[:, 0]) / 2
    conditional_defaults = fixed_trace_conditional(geo, values)
    chosen = {'pointwise': min(pointwise), 'adaptive': min(cond), 'fixed': np.min(conditional_defaults),
              'polar': np.inf}[mode]
    objective = min(b1, chosen, block - BLOCK_THRESHOLD if enforce_block else np.inf,
                    min(binaries) if enforce_binary else np.inf)
    gap = np.linalg.norm(values[:, 1:], axis=1) / values[:, 0]
    return {
        'objective': float(objective),
        'b1': float(b1),
        'b2_conditional_adaptive_all': float(min(cond)),
        'b2_conditional_fixed_default': float(np.min(conditional_defaults)),
        'b2_pointwise': float(min(pointwise)),
        'b2_independent_binary': float(min(binaries)),
        'b3_minimized_J': float(block),
        'b3_axis': pack(axis),
        'b4_minimum_secondary': float(min(eps)),
        'minimum_trace': float(min(values[:, 0])),
        'trace_weighted_mean_anisotropy': float(np.sum(geo.c * values[:, 0] * gap) / 3),
        'secondary_fractions': eps.tolist(),
    }


def run(args):
    rng = np.random.default_rng(args.seed)
    bases = [('hesse', hesse())]
    c_values = [0.06, 0.2, 0.37, 0.54, 0.72, 0.9]
    for c in c_values:
        for spill in [0.0001, 0.08, 0.25]:
            bases.append((f'axial-{c}-{spill}', axial(c, spill)))
    for path in args.start:
        path = Path(path)
        if path.suffix == '.npz':
            frames = {path.stem: pack(parseval(np.load(path)['f']))}
        else:
            data = json.loads(path.read_text())
            frames = {path.stem: data['frame']} if 'frame' in data else data['frames']
        for name, frame in frames.items():
            bases.insert(0, (name, unpack(frame)))
    best = None
    rows = []
    for trial in range(args.trials):
        if trial < len(bases):
            family, frame = bases[trial]
        elif args.belt and trial % 4 < 2:
            family = 'near qubit and line'
            frame = nearly_reducible(rng)
        elif trial % 5 == 0:
            family = 'haar'
            frame = parseval(rng.normal(size=(9, 3)) + 1j * rng.normal(size=(9, 3)))
        else:
            family, parent = bases[rng.integers(len(bases))] if best is None or trial % 3 == 0 else ('best walk', best[1])
            scale = 10**rng.uniform(args.walk_min, args.walk_max)
            frame = parseval(parent + scale * (rng.normal(size=(9, 3)) + 1j * rng.normal(size=(9, 3))))
        geo = Geometry(frame)
        found, values = solve(geo, rng, args.mode, args.binary, args.block, args.rounds, args.exception)
        rows.append({'trial': trial, 'family': family, **found})
        if best is None or found['objective'] > best[0]['objective']:
            best = found, frame
            costs = np.einsum('it,itab->iab', values, geo.operator)
            data = {'trial': trial, 'family': family, **found, 'frame': pack(frame), 'cost': pack(costs)}
            args.out.write_text(json.dumps(data, indent=2) + '\n')
            print(trial, family, {key: round(found[key], 8) for key in
                                  ['objective', 'b1', 'b2_conditional_adaptive_all', 'b2_pointwise',
                                   'b2_independent_binary', 'b3_minimized_J', 'minimum_trace']}, flush=True)
    with gzip.open(args.out.with_suffix('.trials.json.gz'), 'wt') as output:
        json.dump(rows, output, indent=2)
        output.write('\n')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--seed', type=int, default=375)
    parser.add_argument('--trials', type=int, default=90)
    parser.add_argument('--rounds', type=int, default=25)
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--start', nargs='*', default=[])
    parser.add_argument('--mode', choices=['fixed', 'adaptive', 'pointwise', 'polar'], default='fixed')
    parser.add_argument('--block', action='store_true')
    parser.add_argument('--belt', action='store_true')
    parser.add_argument('--exception', type=int, default=-1,
                        help='Allow one label to have a secondary fraction as small as 0.001')
    parser.add_argument('--binary', action='store_true')
    parser.add_argument('--walk-min', type=float, default=-2.5)
    parser.add_argument('--walk-max', type=float, default=-0.5)
    run(parser.parse_args())
