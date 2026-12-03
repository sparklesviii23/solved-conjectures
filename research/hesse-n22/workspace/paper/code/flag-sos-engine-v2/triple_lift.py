"""Pointwise three-label failure lift and the existential purity-hull constraint."""

from itertools import combinations, combinations_with_replacement

import numpy as np


def cofactor_matrix(matrix):
    """Adjugate of a 3x3 matrix, including the singular case."""
    square = matrix @ matrix
    trace = np.trace(matrix)
    pair_sum = (trace * trace - np.trace(square)) / 2
    return square - trace * matrix + pair_sum * np.eye(3)


def three_label_blocks(T, costs, v, multipliers, shifted_minorant):
    """Check the cubic lift, given y and Z=T*(H-beta I)T as a witness."""
    traces = np.trace(costs, axis1=1, axis2=2).real
    gram = T.conj().T @ T
    transformed = T.conj().T @ costs @ T
    beta = (1 - v) * traces.sum() / 9
    blocks = transformed - (multipliers + beta)[:, None, None] * gram - shifted_minorant
    equalities = [multipliers.sum(), np.trace(cofactor_matrix(gram) @ shifted_minorant)]
    return max(map(abs, equalities)), float(np.linalg.eigvalsh(blocks).min())


def isotropic_minorant(T):
    """Explicit Hesse triple minorant, before its trace is reduced to target."""
    spectrum, vectors = np.linalg.eigh(T @ T.conj().T)
    positive = spectrum > 1e-12
    if not positive.all():
        majorant = vectors[:, positive] @ vectors[:, positive].conj().T
    else:
        roots = np.sqrt(spectrum)
        root = (vectors * roots) @ vectors.conj().T
        majorant = roots.mean() * root
    return (np.eye(3) - majorant) / 2


def contact_hull_witness(costs):
    """Find a numerical simplex witness for min tr((sum w_j A_j)^2) <= 1/2.

    Search faces for a stationary point of the convex quadratic. The first
    point satisfying the requested purity is already a valid witness.
    """
    n = len(costs)
    trace = np.trace(costs, axis1=1, axis2=2).real
    normalized = costs / trace[:, None, None]
    gram = np.einsum('iab,jba->ij', normalized, normalized).real
    uniform = np.full(n, 1 / n)
    if uniform @ gram @ uniform <= .5:
        return uniform / trace
    for k in range(1, n + 1):
        for support in combinations(range(n), k):
            face = gram[np.ix_(support, support)]
            leading = np.ones((k + 1, k + 1))
            leading[:-1, :-1] = face
            leading[-1, -1] = 0
            target = np.eye(k + 1)[-1]
            eta = np.linalg.lstsq(leading, target, rcond=None)[0][:-1]
            if eta.min() >= -1e-13:
                eta = np.maximum(0, eta)
                eta /= eta.sum()
                if eta @ face @ eta <= .5 + 5e-13:
                    witness = np.zeros(n)
                    witness[list(support)] = eta / trace[list(support)]
                    return witness
    raise ArithmeticError('no contact-hull witness found')


def hull_block(costs, witness):
    matrix = np.einsum('i,iab->ab', witness, costs)
    # Real and imaginary parts give a real vector with squared norm tr(matrix^2).
    vector = np.concatenate([matrix.real.ravel(), matrix.imag.ravel()])
    block = np.eye(len(vector) + 1)
    block[0, 0] = .5
    block[0, 1:] = block[1:, 0] = vector
    return abs(1 - np.trace(matrix)), float(np.linalg.eigvalsh(block)[0])


def validate(tuples):
    maximum_equality_error = 0.0
    minimum_eigenvalue = 1.0
    isotropic_hesse_minimum_margin = 1.0
    for name, _, rays, costs in tuples:
        witness = contact_hull_witness(costs)
        error, smallest = hull_block(costs, witness)
        maximum_equality_error = max(maximum_equality_error, error)
        minimum_eigenvalue = min(minimum_eigenvalue, smallest)
        for indices in combinations_with_replacement(range(len(rays)), 3):
            selection = list(indices)
            T = rays[selection].T
            selected = costs[selection]
            error, smallest = three_label_blocks(T, selected, 1.0, np.zeros(3), np.zeros((3, 3)))
            maximum_equality_error = max(maximum_equality_error, error)
            minimum_eigenvalue = min(minimum_eigenvalue, smallest)
            if name == 'Hesse_SIC_iso':
                v = .793129
                minorant = isotropic_minorant(T)
                beta = (1 - v) / 3
                margin = np.trace(minorant).real / 3 - beta
                assert margin > 0, (indices, margin)
                isotropic_hesse_minimum_margin = min(isotropic_hesse_minimum_margin, margin)
                H = minorant - margin * np.eye(3)
                Z = T.conj().T @ (H - beta * np.eye(3)) @ T
                error, smallest = three_label_blocks(T, selected, v, np.zeros(3), Z)
                maximum_equality_error = max(maximum_equality_error, error)
                minimum_eigenvalue = min(minimum_eigenvalue, smallest)
    assert maximum_equality_error < 1e-12 and minimum_eigenvalue >= -1e-11
    return {'maximum_equality_error': maximum_equality_error, 'minimum_eigenvalue': minimum_eigenvalue,
            'isotropic_hesse_minimum_margin': isotropic_hesse_minimum_margin}
