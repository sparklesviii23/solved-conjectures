"""Soundness replay on the available archived qutrit contacts and exact frames."""

from fractions import Fraction as F
import gzip
from itertools import combinations_with_replacement, permutations
import json
from pathlib import Path
from runpy import run_path
from zipfile import ZipFile

import numpy as np

from trace_constraints import averaged_cuts, ELL, W2


ARCHIVE = Path(__file__).resolve().parents[1] / 'tilted-planted' / 'verify_tilt.pyz'
ORIGINAL_TESTS = Path(__file__).with_name('original-tests') / 'test_real_tuples.py'


def contact(c, rays, costs):
    """Normalize the trace variable to sum_i c_i s_i = 3."""
    normalization = np.dot(c, np.trace(costs, axis1=1, axis2=2).real) / 3
    return c, rays, costs / normalization


def hesse(alpha):
    omega = np.exp(2j * np.pi / 3)
    rays = np.array([np.roll([0, 1, -omega**k], axis) for axis in range(3) for k in range(3)]) / np.sqrt(2)
    c = np.full(9, 1 / 3)
    projectors = np.einsum('ia,ib->iab', rays, rays.conj())
    complements = np.eye(3) - projectors
    dominant = np.repeat(np.eye(3), 3, axis=0)
    dominant = np.einsum('ia,ib->iab', dominant, dominant)
    return contact(c, rays, (1 - alpha) * complements / 2 + alpha * dominant)


def flagged_tetrahedron():
    """The exposing tuple in structural/anisotropy_tuple.json."""
    pauli = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])
    signs = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]])
    plane = np.diag([1, 1, 0])
    flag = np.eye(3) - plane
    projectors = np.zeros((4, 3, 3), dtype=complex)
    projectors[:, :2, :2] = (np.eye(2) + np.einsum('ij,jab->iab', signs, pauli) / np.sqrt(3)) / 2
    rays = np.vstack((np.linalg.eigh(projectors)[1][:, :, -1], [0, 0, 1]))
    x = 1 / np.sqrt(3)
    h = np.sqrt(2 / 3)
    k = 3 + x
    ell = 2 * k - 2 * h**2
    q = (ell - np.sqrt(ell**2 - 4 * k**2 * x**2)) / (2 * k**2)
    v = 1 - 3 * q
    g = (1 - x + h / np.sqrt(1 - 2 * q)) / 2
    t = 2 * (1 - 2 * q) + 2 * q * g
    b = t - 1 - 2 * np.sqrt(2) / 3 - g
    z = b + v + q * (1 + g)
    f = -(b + v * g + q * (1 + g))
    costs = np.concatenate((v * (plane - projectors) + f * flag, [z * plane]))
    return contact(np.array([.5, .5, .5, .5, 1]), rays, costs)


def complex_array(raw):
    array = np.asarray(raw)
    return (array[..., 0] + 1j * array[..., 1]) / 10**15


def archived_contact(row):
    raw = complex_array(row['f'])
    eigenvalues, vectors = np.linalg.eigh(raw.T @ raw.conj())
    inverse_root = (vectors * eigenvalues**(-.5)) @ vectors.conj().T
    whitened = raw @ inverse_root.T
    c = np.linalg.norm(whitened, axis=1)**2
    rays = whitened / np.sqrt(c)[:, None]
    projectors = np.einsum('ia,ib->iab', rays, rays.conj())
    factor = (np.eye(3) - projectors) @ complex_array(row['cost_factors'])
    return contact(c, rays, factor @ factor.conj().transpose(0, 2, 1))


def original_tuples():
    """Load the original generator without running its writing entry point."""
    original = run_path(str(ORIGINAL_TESTS))
    for spec in original['generate_all_tuples']():
        rays = np.asarray(spec['psis'])
        rays /= np.linalg.norm(rays, axis=1)[:, None]
        yield spec['name'], np.asarray(spec['c']), rays, np.asarray(spec['A'])


def qutrit_tuples():
    """Yield (name, weights, rays as rows, costs)."""
    with ZipFile(ARCHIVE) as archive:
        for member, prefix in [('cert3.json.gz', 'archived'), ('fresh.gz', 'fresh')]:
            rows = json.loads(gzip.decompress(archive.read(member)))
            for index, row in enumerate(rows):
                if row.get('d', 3) == 3:
                    yield f"{prefix}:{index}:{row.get('name', row.get('n', ''))}", *archived_contact(row)
    yield from original_tuples()
    yield 'Hesse_SIC_iso', *hesse(0)
    yield 'Hesse_SIC_feasible_v0.6815', *hesse(0)
    yield 'Hesse_SIC_aniso_a0.5', *hesse(.5)
    yield 'flagged_tet_exposing_independent_formula', *flagged_tetrahedron()


def symmetric_cubes(rays):
    return np.column_stack([
        len(set(permutations(indices)))**.5 * np.prod(rays[:, indices], axis=1)
        for indices in combinations_with_replacement(range(3), 3)
    ])


def structural(c, rays, costs):
    """Return physical equality residuals and structural block minima.

    Homogeneous cost identities are tested on costs with maximum trace at
    most one to avoid amplification on rare-label stress cases.
    """
    identity = np.eye(3)
    p = c / 3
    n = len(c)
    scale = max(1.0, float(np.trace(costs, axis1=1, axis2=2).real.max()))
    costs = costs / scale
    s = np.trace(costs, axis1=1, axis2=2).real
    P = np.einsum('ia,ib->iab', rays, rays.conj())
    G = rays.conj() @ rays.T
    x = abs(G)**2
    a = np.einsum('iab,jba->ij', P, costs)
    e = np.einsum('iab,jba->ij', P, costs @ costs)
    q = np.trace(costs @ costs, axis1=1, axis2=2).real
    triple = np.einsum('ij,jk,ki->ijk', G, G, G)
    ppa = np.einsum('iab,jbc,kca->ijk', P, P, costs)
    paa = np.einsum('iab,jbc,kca->ijk', P, costs, costs)
    aaa = np.einsum('iab,jbc,kca->ijk', costs, costs, costs)
    mean_cost = np.einsum('i,iab->ab', p, costs)
    determinants = 1 - x[:, :, None] - x[None, :, :] - x[:, None, :] + 2 * triple.real
    i, j, k = np.ogrid[:n, :n, :n]
    indices = np.broadcast_arrays(i, j, k)
    index_matrix = np.stack(indices, axis=-1)
    grams = G[index_matrix[..., :, None], index_matrix[..., None, :]]
    phases = np.stack([np.ones_like(grams[..., 0, 0]), grams[..., 0, 1].conj(),
                       grams[..., 0, 2].conj()], axis=-1)
    scaled_grams = phases[..., :, None].conj() * grams * phases[..., None, :]
    cubes = symmetric_cubes(rays)
    sym3 = np.eye(10) - np.einsum('i,ia,ib->ab', c, cubes, cubes.conj())
    aux = p[:, None, None] * (costs + identity - mean_cost)
    amp = lambda equalities: {name: float(np.max(np.abs(value))) for name, value in equalities.items()}
    equalities = amp({
        'Parseval': np.einsum('i,iab->ab', c, P) - identity,
        'cost_trace': np.dot(p, s) - 1 / scale,
        'rank_one': P @ P - P,
        'contact': costs @ P,
        'x_contraction': x @ p - 1 / 3,
        'a_contraction': p @ a - s / 3,
        'cost_square_contraction': p @ e - q / 3,
        'PPP_contraction': np.einsum('ijk,k->ij', triple, p) - x / 3,
        'PPA_A_contraction': np.einsum('ijk,k->ij', ppa, p) - np.einsum('iab,jbc,ca->ij', P, P, mean_cost),
        'PPA_P_contraction': np.einsum('ijk,j->ik', ppa, p) - a / 3,
        'PAA_P_contraction': np.einsum('ijk,i->jk', paa, p) - np.einsum('jab,kba->jk', costs, costs) / 3,
        'PAA_A_contraction': np.einsum('ijk,j->ik', paa, p) - np.einsum('iab,bc,kca->ik', P, mean_cost, costs),
        'AAA_A_contraction': np.einsum('ijk,k->ij', aaa, p) - np.einsum('iab,jbc,ca->ij', costs, costs, mean_cost),
        'Gram_determinant': determinants - np.linalg.det(grams),
        'Bargmann_squared_modulus': abs(triple)**2 - x[:, :, None] * x[:, None, :] * x[None, :, :],
        'Gram_phase_entry': scaled_grams[..., 1, 2] - triple,
        'Cauchy_Binet_mass': np.einsum('i,j,k,ijk', c, c, c, determinants) / 6 - 1,
        'Cauchy_Binet_marginal': np.einsum('j,k,ijk', c, c, determinants) / 2 - 1,
        'completed_cost_completeness': aux.sum(axis=0) - identity,
    })
    blocks = {name: float(np.min(value)) for name, value in {
        'positive_contact_cost': np.linalg.eigvalsh(costs),
        'gram_3': np.linalg.eigvalsh(grams),
        'phase_gram_3': np.linalg.eigvalsh(scaled_grams),
        'gram_det': determinants,
        'sym3': np.linalg.eigvalsh(sym3),
        'completed_cost_auxiliary': np.linalg.eigvalsh(aux),
        'cost_frobenius_lower': q - s**2 / 2,
        'cost_frobenius_upper': s**2 - q,
        'cross_cost_upper': (1 - x) * s[None, :] - a.real,
        'cross_cost_square': (1 - x) * e.real - abs(a)**2,
    }.items()}
    blocks['sym3_contraction'] = float(3 * (p @ (x**3) @ p) - 27 / 7 * (p @ (x**2) @ p) + 12 / 35)
    return equalities, blocks


def independent_gaps(c, rays, costs, v):
    """Use full operator expressions to cross-check the affine expansions."""
    p = c / 3
    t = float((1 - F(v)) / 3)
    w, ell = map(float, (W2, ELL))
    s = np.trace(costs, axis1=1, axis2=2).real
    P = np.einsum('ia,ib->iab', rays, rays.conj())
    Q = np.eye(3) - P
    result = {f'{kind}_cost_bias_{r}': 0.0 for kind in ('plant', 'antiray') for r in range(3)}
    result['switched_column'] = 0.0
    for i in range(len(p)):
        compressed_cost = Q[i] @ costs @ Q[i]
        compressed_rays = Q[i] @ P @ Q[i]
        complement = Q[i] @ Q @ Q[i] / 2
        for key, operators in [('plant', compressed_rays), ('antiray', complement)]:
            mu = np.trace(operators, axis1=1, axis2=2).real
            operators = operators if key == 'plant' else mu[:, None, None] * Q[i] - operators
            noisy = w * operators + ell * mu[:, None, None] * Q[i]
            expected_cost = np.dot(c, np.einsum('jab,jba->j', noisy, compressed_cost).real)
            expected_trace = s[i] + np.dot(c, s * mu)
            for r in range(3):
                result[f'{key}_cost_bias_{r}'] += p[i] * s[i]**r * (expected_cost - t * expected_trace)
        for j in range(len(p)):
            u = Q[i] @ rays[j]
            mass = np.vdot(u, u).real
            complement_cost = np.trace(compressed_cost, axis1=1, axis2=2).real
            difference = costs - costs[j]
            variation = np.einsum('a,kab,b->k', u.conj(), difference, u).real
            result['switched_column'] += p[i] * p[j] * np.dot(p, mass * (complement_cost - t * (s[i] + s[j] + s)) - variation)
    return result



def run():
    report = {'tuples': 0, 'maximum_equality_error': {}, 'minimum_structural_eigenvalue': {},
              'maximum_relative_score_formula_error': {}, 'minimum_failure_gap_at_v1': {}, 'special_failure_gaps': {}}
    for name, c, rays, costs in qutrit_tuples():
        report['tuples'] += 1
        equalities, blocks = structural(c, rays, costs)
        assert max(equalities.values()) < 1e-12, (name, equalities)
        assert min(blocks.values()) >= -1e-11, (name, blocks)
        for field, quantities, reducer, default in [
            ('maximum_equality_error', equalities, max, 0.0), ('minimum_structural_eigenvalue', blocks, min, float('inf')),
            ('minimum_failure_gap_at_v1', averaged_cuts(c, rays, costs, F(1)), min, float('inf')),
        ]:
            for key, value in quantities.items():
                report[field][key] = reducer(report[field].get(key, default), value)
        v = F(3, 4)
        affine = averaged_cuts(c, rays, costs, v)
        for key, value in independent_gaps(c, rays, costs, v).items():
            error = abs(value - affine[key]) / max(1.0, abs(value), abs(affine[key]))
            assert error < 1e-12, (name, key, error)
            maxima = report['maximum_relative_score_formula_error']
            maxima[key] = max(maxima.get(key, 0.0), error)
        if name.startswith(('Hesse', 'flagged')):
            report['special_failure_gaps'][name] = {
                str(v): averaged_cuts(c, rays, costs, v) for v in (F('0.6815'), F('0.75'), F('0.793129'))
            }
    assert min(report['minimum_failure_gap_at_v1'].values()) >= -1e-11
    from triple_lift import validate
    report['pointwise_lifts'] = validate(qutrit_tuples())
    return report


if __name__ == '__main__':
    print(json.dumps(run(), indent=2, sort_keys=True))
