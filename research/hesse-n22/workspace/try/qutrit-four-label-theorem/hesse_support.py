#!/usr/bin/env python3
"""Rational replay of a four-label Hesse leakage witness at visibility 39/50."""
from fractions import Fraction as F
from itertools import combinations, permutations, product

# Each row is one raw column in Gaussian integers. Gram–Schmidt makes the
# rank-one orthogonal projectors rational, without square root evaluation.
RAW = {
    (0, 3, 5): [[(395, 0), (4738, 8207), (-1585, -2745)],
                [(7066, 0), (-2075, 892), (-5763, 3430)],
                [(7066, 0), (1810, -1351), (5852, -3276)]],
    (0, 3, 8): [[(3294, 0), (-4452, -4935), (5432, 3933)],
                [(6647, 0), (-2286, -2534), (-5384, -3898)],
                [(6706, 0), (4452, 4935), (2668, 1931)]],
    (0, 5, 8): [[(3294, 0), (-2048, -6323), (689, 6671)],
                [(6647, 0), (-1052, -3247), (-683, -6611)],
                [(6706, 0), (2048, 6323), (339, 3276)]],
    (3, 5, 8): [[(6706, 0), (-1375, -1792), (-6072, 3613)],
                [(6706, 0), (-865, -2087), (6165, -3452)],
                [(3170, 0), (4738, 8207), (-198, -342)]],
}
I3 = [[(F(int(i == j)), F(0)) for j in range(3)] for i in range(3)]


def add(a, b):
    return a[0] + b[0], a[1] + b[1]


def mul(a, b):
    return a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0]


def scale(a, r):
    return r * a[0], r * a[1]


def conj(a):
    return a[0], -a[1]


def total(entries):
    result = (F(0), F(0))
    for item in entries:
        result = add(result, item)
    return result


def inner(a, b):
    return total(mul(conj(x), y) for x, y in zip(a, b))


def column_projector(v, norm_squared):
    return [[scale(mul(x, conj(y)), 1 / norm_squared) for y in v] for x in v]


def gram_schmidt_projectors(raw):
    orthogonal = []
    norms = []
    for column in raw:
        v = [(F(a), F(b)) for a, b in column]
        for u, norm_squared in zip(orthogonal, norms):
            coefficient = scale(inner(u, v), -1 / norm_squared)
            v = [add(y, mul(coefficient, x)) for x, y in zip(u, v)]
        norm_squared, imaginary = inner(v, v)
        assert imaginary == 0 and norm_squared > 0
        assert all(inner(u, v) == (0, 0) for u in orthogonal)
        orthogonal.append(v)
        norms.append(norm_squared)
    return [column_projector(v, norm_squared) for v, norm_squared in zip(orthogonal, norms)]


def matmul(a, b):
    return [[total(mul(x, y) for x, y in zip(row, col)) for col in zip(*b)] for row in a]


def shifted(a, r):
    return [[add(scale(x, -1), scale(I3[i][j], r)) for j, x in enumerate(row)]
            for i, row in enumerate(a)]


def determinant(a):
    n = len(a)
    terms = []
    for p in permutations(range(n)):
        sign = (-1) ** sum(p[i] > p[j] for i, j in combinations(range(n), 2))
        term = (F(sign), F(0))
        for i, j in enumerate(p):
            term = mul(term, a[i][j])
        terms.append(term)
    return total(terms)


def replay():
    q = F(8660254, 10000000)
    approximation = F(1, 10000000)
    assert (q - approximation) ** 2 < F(3, 4) < (q + approximation) ** 2
    # In P' = aa*/2 only one nonzero component of a is perturbed. Since ||a|| =
    # sqrt(2), ||P'-P|| < 2*approximation. With ||M|| <= 1 the full
    # compression changes by at most 2*approximation*(2+2*approximation).
    error = 2 * approximation
    reserve = F(1, 1000000)
    assert error * (2 + error) < reserve
    labels = (0, 3, 5, 8)
    projs = {indices: gram_schmidt_projectors(columns) for indices, columns in RAW.items()}
    for bases in projs.values():
        assert all(total(Q[i][j] for Q in bases) == I3[i][j]
                   for i, j in product(range(3), repeat=2))
    minimum_minors = []
    for label in labels:
        assigned = [bases[indices.index(label)] for indices, bases in projs.items()
                    if label in indices]
        M = [[scale(total(Q[i][j] for Q in assigned), F(1, 4)) for j in range(3)]
             for i in range(3)]
        assert total(M[i][i] for i in range(3)) == (F(3, 4), F(0))
        shift, phase = divmod(label, 3)
        z = (F(-1, 2), -q) if phase == 2 else (F(1), F(0))
        assert phase in {0, 2}
        ray = [(F(0), F(0)), (F(1), F(0)), scale(z, -1)]
        ray = [ray[(i - shift) % 3] for i in range(3)]
        K = shifted(column_projector(ray, F(2)), F(1))
        cap = (1 - F(39, 50)) / 3 * F(3, 4) - reserve
        slack = shifted(matmul(matmul(K, M), K), cap)
        # Positive definiteness by Sylvester's criterion.
        for n in (1, 2, 3):
            real, imaginary = determinant([row[:n] for row in slack[:n]])
            assert real > 0 and imaginary == 0
            minimum_minors.append(real)
    return min(minimum_minors)


if __name__ == "__main__":
    minimum = replay()
    print(f"Hesse four-label ONB mixture certified at visibility 39/50. "
          f"Smallest exact leading minor {float(minimum):.6g}.")
