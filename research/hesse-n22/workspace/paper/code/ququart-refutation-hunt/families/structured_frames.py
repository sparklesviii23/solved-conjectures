"""Reproducible rank-one ququart families for numerical exploration."""

from itertools import combinations, permutations, product
from functools import lru_cache

import numpy as np


OMEGA = np.exp(2j * np.pi / 3)
I4 = np.eye(4, dtype=complex)


def parseval(rays, weights=None):
    columns = np.asarray(rays, dtype=complex).T
    columns = columns / np.linalg.norm(columns, axis=0)
    if weights is not None:
        columns *= np.sqrt(weights)
    eigenvalues, eigenvectors = np.linalg.eigh(columns @ columns.conj().T)
    if eigenvalues[0] < 1e-12:
        raise ValueError('The rays do not span the ququart')
    return (eigenvectors / np.sqrt(eigenvalues)) @ eigenvectors.conj().T @ columns


def effects(columns):
    return np.einsum('ia,ja->aij', columns, columns.conj())


def rotate(ray, i, j, angle, phase):
    moved = np.array(ray, dtype=complex, copy=True)
    c, s = np.cos(angle), np.sin(angle) * np.exp(1j * phase)
    moved[i], moved[j] = c * ray[i] - s.conjugate() * ray[j], s * ray[i] + c * ray[j]
    return moved


def perturb(rays, angle, asymmetry):
    """Ray-indexed Givens rotations and outcome trace asymmetry before whitening."""
    moved = []
    weights = []
    for k, ray in enumerate(rays):
        i = k % 4
        j = (i + 1 + (k // 4) % 3) % 4
        phase = np.pi * ((3 * k + 1) % 11) / 11
        scale = np.cos((k + 1) * 1.7)
        moved.append(rotate(np.asarray(ray, dtype=complex), i, j, angle * scale, phase))
        weights.append(np.exp(asymmetry * np.sin((k + 1) * 2.1)))
    return parseval(moved, weights)


def tetrahedron():
    return np.array([[1, 0], [1 / np.sqrt(3), np.sqrt(2 / 3)],
                     [1 / np.sqrt(3), np.sqrt(2 / 3) * OMEGA],
                     [1 / np.sqrt(3), np.sqrt(2 / 3) * OMEGA.conjugate()]], dtype=complex)


def tetra_bridge(kind, angle, asymmetry, variant):
    tetra = tetrahedron()
    left = np.pad(tetra, ((0, 0), (0, 2)))
    if kind == 'tetra-plus-tetra':
        right = np.pad(tetra, ((0, 0), (2, 0)))
        initial_weights = np.full(8, 0.5)
    else:
        right = I4[2:]
        initial_weights = np.array([0.5] * 4 + [1, 1])
    rays = np.concatenate([left, right])
    couplings = [(0, 0, 2, 1, 0.2), (2, 1, 3, -0.73, 0.61)]
    if variant == 1:
        couplings = [(1, 0, 3, 1, 0.31), (3, 1, 2, 0.63, 1.2),
                     (4, 1, 2, -0.84, 0.42), (len(rays) - 1, 0, 3, -0.4, 0.15)]
    for k, i, j, scale, phase in couplings:
        rays[k] = rotate(rays[k], i, j, scale * angle, phase)
    outcome_asymmetry = np.cos(2 * np.pi * np.arange(len(rays)) / len(rays))
    return parseval(rays, initial_weights * np.exp(asymmetry * outcome_asymmetry))


def hesse():
    return np.array([np.roll(np.array([0, 1, -OMEGA**j], dtype=complex), k)
                     / np.sqrt(2) for k, j in product(range(3), repeat=2)])


def flagged_bridge(qutrit_rays, angle, asymmetry, splits, *, spread=True):
    top = np.pad(qutrit_rays, ((0, 0), (0, 1)))
    n = len(top)
    for k in range(n):
        if spread or k % 3 == 1:
            top[k] = rotate(top[k], k % 3, 3, angle * np.cos((k + 1) * 1.1), k * 0.73)
    flags = np.repeat(I4[3:4], splits, axis=0)
    for k in range(splits):
        flags[k] = rotate(flags[k], (k + 1) % 3, 3, angle * (0.62 + 0.2 * k), 1.6 * k)
        flags[k] = rotate(flags[k], (k + 2) % 3, 3, -0.3 * angle, 0.9 * k)
    flag_weights = np.linspace(1.6, 0.4, splits) if splits > 1 else np.ones(1)
    top_weights = 3 * np.exp(asymmetry * np.sin(2.3 * np.arange(n))) / n
    return parseval(np.concatenate([top, flags]), np.r_[top_weights, flag_weights / splits])


def qutrit_frame(kind):
    if kind == 'hesse':
        return hesse()
    if kind == 'phase-sic':
        return np.array([np.roll([0, 1, -np.exp(0.54j) * OMEGA**j], k)
                         / np.sqrt(2) for k, j in product(range(3), repeat=2)])
    if kind == 'icosahedron':
        phi = (1 + np.sqrt(5)) / 2
        return np.array([np.roll([0, 1, sign * phi], k)
                         / np.sqrt(1 + phi**2) for k, sign in product(range(3), [-1, 1])])
    n = int(kind.split('-')[1])
    t = 2 * np.pi * np.arange(n) / n
    if kind.startswith('real'):
        return np.column_stack([np.ones(n), np.sqrt(2) * np.cos(t), np.sqrt(2) * np.sin(t)]) / np.sqrt(3)
    return np.exp(1j * np.outer(t, [0, 1, 3])) / np.sqrt(3)


def even(permutation):
    return sum(i > j for i, j in combinations(permutation, 2)) % 2 == 0


def permuted_rays(seed, *, only_even=False):
    orbit = []
    for permutation in permutations(range(len(seed))):
        if only_even and not even(permutation):
            continue
        ray = np.asarray(seed)[list(permutation)]
        if not any(abs(np.vdot(v, ray)) > 1 - 1e-10 for v in orbit):
            orbit.append(ray)
    return np.array(orbit)


def standard_rep(kind):
    # Orthonormal Helmert coordinates on the hyperplane perpendicular to (1,1,1,1,1).
    transform = np.zeros((5, 4))
    for j in range(4):
        transform[:j + 1, j] = 1 / np.sqrt((j + 1) * (j + 2))
        transform[j + 1, j] = -(j + 1) * transform[0, j]
    if kind == 'A5':
        seed = np.exp(2j * np.pi * np.arange(5) / 5) / np.sqrt(5)
        orbit = permuted_rays(seed, only_even=True)
    else:
        seed = np.array([3, 3, -2, -2, -2]) / np.sqrt(30)
        orbit = permuted_rays(seed)
    return orbit @ transform


def phase_orbit():
    # Four distinct characters, transitively permuted by an order-four automorphism.
    return np.array([[OMEGA**a, OMEGA**b, OMEGA**(-a), OMEGA**(-b)]
                     for a, b in product(range(3), repeat=2)]) / 2


def pauli_orbit():
    x = np.array([[0, 1], [1, 0]])
    z = np.diag([1, -1])
    paulis = [np.eye(2), x, z, x @ z]
    seed = np.array([1, 0.63 + 0.41j, 0.19 - 0.37j, -0.49 + 0.55j])
    return np.array([np.kron(a, b) @ seed for a, b in product(paulis, repeat=2)]) / np.linalg.norm(seed)


def d4_cells():
    pairs = [((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2))]
    return np.array([(I4[i] + s * I4[j]) / np.sqrt(2)
                     for matching in pairs for i, j in matching for s in [1, -1]])


def axis_cube():
    plus = [(1, *s) for s in product([1, -1], repeat=3) if np.prod(s) == 1]
    minus = [(1, *s) for s in product([1, -1], repeat=3) if np.prod(s) == -1]
    return np.concatenate([I4, np.array(plus + minus) / 2])


def golden_cells():
    phi = (1 + np.sqrt(5)) / 2
    rays = []
    for p in permutations(range(4)):
        if not even(p):
            continue
        seed = np.array([0, 1, phi, 1 / phi])[list(p)] / 2
        nonzero = np.flatnonzero(seed)
        for signs in product([1, -1], repeat=2):
            ray = seed.copy()
            ray[nonzero[1:]] *= signs
            rays.append(ray)
    rays = np.array(rays)
    gram = rays @ rays.T
    unused = set(range(len(rays)))
    bases = []
    while unused and len(bases) < 12:
        for indices in combinations(sorted(unused), 4):
            if np.max(np.abs(gram[np.ix_(indices, indices)] - np.eye(4))) < 1e-10:
                bases.extend(indices)
                # Store one complete base at a time, with globally distinct rays.
                unused.difference_update(indices)
                break
        else:
            break
    if len(bases) != 12:
        raise RuntimeError('Could not find three disjoint golden-coordinate bases')
    return rays[bases]


@lru_cache(maxsize=None)
def near_equiangular(n):
    """Alternating projections toward a prescribed Welch modulus and rank four."""
    target = np.sqrt((n - 4) / (4 * (n - 1)))
    scores = []
    for seed in [n, 700 + n, 900 + n]:
        rng = np.random.default_rng(seed)
        initial = rng.normal(size=(n, 4)) + 1j * rng.normal(size=(n, 4))
        columns = parseval(initial)
        g = (n / 4) * columns.conj().T @ columns
        for _ in range(400):
            g = target * np.exp(1j * np.angle(g))
            g = (g + g.conj().T) / 2
            np.fill_diagonal(g, 1)
            _, u = np.linalg.eigh(g)
            columns = u[:, -4:].conj().T
            g = (n / 4) * columns.conj().T @ columns
        achieved = np.abs(g[np.triu_indices(n, 1)])
        scores.append((np.sqrt(np.mean((achieved - target)**2)), columns.T))
    return min(scores, key=lambda item: item[0])


def build(family, angle, asymmetry, variant):
    if family in {'tetra-plus-tetra', 'doubly-flagged-tetra'}:
        return tetra_bridge(family, angle, asymmetry, variant)
    if family.startswith('flag-'):
        return flagged_bridge(qutrit_frame(family[5:]), angle, asymmetry, variant,
                              spread=(variant != 1))
    if family.startswith('ETF-'):
        _, rays = near_equiangular(int(family[4:]))
        return perturb(rays, angle, asymmetry)
    if family in {'A5', 'S5'}:
        return perturb(standard_rep(family), angle, asymmetry)
    rays = {'C3xC3-C4': phase_orbit, 'two-qubit-Pauli': pauli_orbit,
            '24-cell-D4': d4_cells, '16-cell-plus-8-cell': axis_cube,
            '600-cell-subset': golden_cells}[family]()
    if variant == 1:
        return np.concatenate([np.diag(np.exp(1j * angle * np.arange(4) * k**2))
                               @ rays[4*k:4*k+4].T * np.sqrt(w)
                               for k, w in enumerate((1 + asymmetry, 1, 1 - asymmetry))], axis=1) / np.sqrt(3)
    return perturb(rays, angle, asymmetry)


def frame_diagnostics(columns):
    n = columns.shape[1]
    traces = np.sum(np.abs(columns)**2, axis=0)
    projectors = effects(columns / np.sqrt(traces))
    g = columns.conj().T @ columns / np.sqrt(traces[:, None] * traces)
    off_diagonal = np.abs(g[np.triu_indices(n, 1)])
    reached = {0}
    while True:
        expanded = reached.union(np.flatnonzero(np.any(np.abs(g[list(reached)]) > 1e-8, axis=0)))
        if expanded == reached:
            break
        reached = expanded
    coordinates = np.column_stack([projectors.real.reshape(n, -1), projectors.imag.reshape(n, -1)])
    singular_values = np.linalg.svd(coordinates, compute_uv=False)
    numeric_rank = int(np.sum(singular_values > 1e-9))
    welch = np.sqrt((n - 4) / (4 * (n - 1)))
    return {'n': n, 'parseval_error': float(np.max(np.abs(columns @ columns.conj().T - I4))),
            'min_trace': float(min(traces)), 'max_trace': float(max(traces)),
            'max_overlap': float(max(off_diagonal)), 'overlap_graph_connected': len(reached) == n,
            'rank_of_effect_span': numeric_rank, 'least_effect_singular_value': float(singular_values[-1]),
            'welch_rms': float(np.sqrt(np.mean((off_diagonal - welch)**2)))}
