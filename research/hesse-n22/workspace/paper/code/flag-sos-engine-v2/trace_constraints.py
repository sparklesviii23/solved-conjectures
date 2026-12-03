"""Exact coefficients and numerical realization of three-label trace cuts."""

from fractions import Fraction as F

W2 = F(81649658, 10**8)
ELL = (1 - W2) / 2
K = W2 + ELL
GRAM_W = F(74377460209, 112500000000)
GRAM_U = F(4, 10000)
GRAM_M = F(189, 10000)
GRAM_J = F(9, 100)
GRAM_H = F(1, 3) + F(9985, 10**12) * (-40946496 * 2 + 70214677 * F(8, 9))
GRAM_A = 3 * (GRAM_H - GRAM_M - GRAM_J - GRAM_U)
GRAM_B = 3 * (GRAM_M + GRAM_J / 3)


def coefficients(v):
    """Failure gaps are nonnegative; averages use independent c/3 draws.

    Each polynomial key is the tuple of factors in a monomial. Prefix `1`,
    `2`, or `3` marks label i, j, or k in a trace variable when needed.
    The value is (one-, two-, and three-label polynomial dictionaries).
    """
    t = (1 - F(v)) / 3
    result = {
        'recovered_multiaffine': ({
            (): F(v) - GRAM_W,
            ('p',): -3 * F(v) * GRAM_U,
            ('s', 'p'): -F(v) * GRAM_B,
            ('s', 'p', 'p'): -F(v) * GRAM_A,
        }, {}, {}),
        'sym3_contraction': ({(): F(12, 35)}, {
            ('x', 'x'): -F(27, 7),
            ('x', 'x', 'x'): F(3),
        }, {}),
        'switched_column': ({}, {}, {
            ('s3',): 1 - t,
            ('s1',): -t,
            ('s2',): -t,
            ('x12', 's3'): t - 1,
            ('x12', 's1'): t,
            ('x12', 's2'): t,
            ('a13',): -F(1),
            ('a23',): -F(1),
            ('b123',): F(2),
            ('x12', 'a12'): F(1),
        }),
    }
    scale = 1 - 2 * t
    result['purity_variance'] = ({('q',): -F(1)}, {
        ('s1','s2'): 3 * (scale**2 + t**2),
        ('s1','s1'): -3 * scale * t,
        ('s2','s2'): -3 * scale * t,
        ('s2','a'): 3 * (scale + t),
        ('s1','a'): -3 * (scale + t),
    }, {})
    for r in range(3):
        power = ('s',) * r
        weight = ('s1',) * r
        result[f'plant_cost_bias_{r}'] = ({
            power: 3 * (ELL - t),
            power + ('s',): -t,
        }, {
            weight + ('x', 'a'): 3 * K,
            weight + ('x', 's2'): 3 * (t - ELL),
            weight + ('a',): -3 * ELL,
        }, {})
        result[f'antiray_cost_bias_{r}'] = ({
            power + ('s',): -t,
        }, {
            weight + ('s2',): F(3, 2) * (ELL - t),
            weight + ('x', 's2'): F(3, 2) * (K - t),
            weight + ('a',): -F(3, 2) * ELL,
            weight + ('x', 'a'): -F(3, 2) * ELL,
        }, {})
    return result


def averaged_cuts(c, rays, costs, v):
    """Evaluate the affine cuts and the completed-cost auxiliary on a tuple."""
    import numpy as np

    p = c / 3
    s = np.trace(costs, axis1=1, axis2=2).real
    q = np.einsum('iab,iba->i', costs, costs).real
    projectors = np.einsum('ia,ib->iab', rays, rays.conj())
    x = abs(rays.conj() @ rays.T)**2
    a = np.einsum('iab,jba->ij', projectors, costs).real
    b = np.einsum('iab,jbc,kca->ijk', projectors, projectors, costs).real
    features = (
        {'p': p, 's': s, 'q': q},
        {'s1': s[:, None], 's2': s[None, :], 'x': x, 'a': a},
        {'s1': s[:, None, None], 's2': s[None, :, None], 's3': s[None, None, :],
         'x12': x[:, :, None], 'a12': a[:, :, None], 'a13': a[:, None, :],
         'a23': a[None, :, :], 'b123': b},
    )
    measures = (p, np.einsum('i,j->ij', p, p), np.einsum('i,j,k->ijk', p, p, p))
    results = {}
    for name, blocks in coefficients(v).items():
        gap = 0.0
        for block, measure, values in zip(blocks, measures, features):
            for monomial, coefficient in block.items():
                value = float(coefficient)
                for factor in monomial:
                    value = value * values[factor]
                gap += float(np.sum(measure * value))
        results[name] = gap

    # X_j = p_j (A_j + I - G/3) is positive and sums to I, for G=sum c_j A_j.
    identity = np.eye(3)
    complement = identity - projectors
    normalized_cost_sum = np.einsum('i,iab->ab', p, costs)
    aux = p[:, None, None] * (costs + identity - normalized_cost_sum)
    b = s[None, :] - a
    mass = np.einsum('iab,jba->ij', complement, aux).real
    pairing = np.einsum('iab,jbc,icd,jda->ij', complement, costs, complement, aux).real
    t = float((1 - F(v)) / 3)
    cost_gap = -t * s + np.sum((float(K) * b - t * s[None, :]) * mass - float(W2) * pairing, axis=1)
    for r in range(3):
        results[f'completed_cost_auxiliary_{r}'] = float(np.sum(p * s**r * cost_gap))
    return results
