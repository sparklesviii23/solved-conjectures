"""Exact harmonic coefficients and scoped Gate 0 obstructions for Track 1."""

from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations_with_replacement, product
from math import comb, factorial


ZERO = (0, 0, 0)
ONE = (ZERO, ZERO)


def compositions(k):
    for a in range(k + 1):
        for b in range(k - a + 1):
            yield (a, b, k - a - b)


def basis(k):
    """Monomial indices before harmonic projection, in a rational basis."""
    return tuple((a, b) for a, b in product(compositions(k), repeat=2)
                 if a[2] == 0 or b[2] == 0)


def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def multiply_monomials(x, y):
    return add(x[0], y[0]), add(x[1], y[1])


def unit(i):
    return tuple(int(j == i) for j in range(3))


def remove_unit(exponents, i):
    return tuple(count - (j == i) for j, count in enumerate(exponents))


def falling(n, k):
    return factorial(n) // factorial(n - k)


def multinomial(n, a):
    return factorial(n) // product_factorials(a)


def product_factorials(a):
    return factorial(a[0]) * factorial(a[1]) * factorial(a[2])


@lru_cache(maxsize=1024)
def harmonic(a, b):
    """Project z**a conjugate(z)**b to the homogeneous harmonic summand."""
    k = sum(a)
    result = defaultdict(F)
    for j in range(k + 1):
        coefficient = F((-1)**j * factorial(2*k + 1 - j),
                        factorial(j) * factorial(2*k + 1))
        for d in compositions(j):
            if any(d[i] > min(a[i], b[i]) for i in range(3)):
                continue
            derivative = multinomial(j, d)
            for i in range(3):
                derivative *= falling(a[i], d[i]) * falling(b[i], d[i])
            for r in compositions(j):
                row = tuple(a[i] - d[i] + r[i] for i in range(3))
                col = tuple(b[i] - d[i] + r[i] for i in range(3))
                result[row, col] += coefficient * derivative * multinomial(j, r)
    return {key: value for key, value in result.items() if value}


def entries(m):
    row, col = m
    rows = [i for i, count in enumerate(row) for _ in range(count)]
    cols = [i for i, count in enumerate(col) for _ in range(count)]
    return zip(rows, cols)


@lru_cache(maxsize=1024)
def third_column(m):
    """Expand the third-column monomial in the first two columns."""
    expansion = {(ONE, ONE): 1}
    for i, j in entries(m):
        coordinate = (unit(i), unit(j))
        updated = defaultdict(int)
        for (first, second), coefficient in expansion.items():
            if i == j:
                updated[first, second] += coefficient
            updated[multiply_monomials(first, coordinate), second] -= coefficient
            updated[first, multiply_monomials(second, coordinate)] -= coefficient
        expansion = updated
    return tuple((first, second, value)
                 for (first, second), value in expansion.items() if value)


@lru_cache(maxsize=4096)
def projector_permanent(rows, cols):
    """Permanent of entries of I - zz*, expanded in z and conjugate(z)."""
    if rows == ZERO:
        return {ONE: 1}
    i = next(i for i in range(3) if rows[i])
    remaining_rows = remove_unit(rows, i)
    result = defaultdict(int)
    for j, count in enumerate(cols):
        if count == 0:
            continue
        remaining_cols = remove_unit(cols, j)
        coordinate = (unit(i), unit(j))
        for m, value in projector_permanent(remaining_rows, remaining_cols).items():
            coefficient = value * count
            if i == j:
                result[m] += coefficient
            result[multiply_monomials(m, coordinate)] -= coefficient
    return {key: value for key, value in result.items() if value}


@lru_cache(maxsize=16384)
def monomial_triangle(first, second, third):
    """Haar integral of a monomial evaluated on each of three ordered columns."""
    total = F(0)
    for first_extra, second_extra, coefficient in third_column(third):
        u = multiply_monomials(first, first_extra)
        v = multiply_monomials(second, second_extra)
        subtotal = F(0)
        for m, value in projector_permanent(*v).items():
            row, col = multiply_monomials(u, m)
            if row == col:
                subtotal += F(2 * value * product_factorials(row),
                              factorial(sum(row) + 2))
        total += coefficient * subtotal / factorial(sum(v[0]) + 1)
    return total


def contract(first, second, third):
    """Contract three polynomial coefficient maps with the full triangle tensor."""
    total = F(0)
    for (a, a_coeff), (b, b_coeff), (c, c_coeff) in product(
            first.items(), second.items(), third.items()):
        if add(add(a[0], b[0]), c[0]) == add(add(a[1], b[1]), c[1]):
            total += a_coeff * b_coeff * c_coeff * monomial_triangle(a, b, c)
    return total


def triangle(first, second, third):
    """Exact C entry for any three of the 784 rational harmonic basis indices."""
    return contract(harmonic(*first), harmonic(*second), harmonic(*third))


def jacobi(k):
    return tuple((-1)**(k - j) * comb(k, j) * comb(k + j + 1, j)
                 for j in range(k + 1))


def zonal_triangle(i, j, k):
    total = F(0)
    for (a, ai), (b, bj), (c, ck) in product(
            enumerate(jacobi(i)), enumerate(jacobi(j)), enumerate(jacobi(k))):
        numerator = 2 * ai * bj * ck * factorial(a) * factorial(b) * factorial(c)
        total += F(numerator, factorial(a + b + c + 2))
    return total


def zonal_polynomial(k):
    return {((j, 0, 0), (j, 0, 0)): F(value)
            for j, value in enumerate(jacobi(k))}


def cap_bound(visibility, triples, cutoff):
    """Exact upper bound for Haar E phi from A_i >= s_i e_i (I-P_i)."""
    alpha = (1 - visibility) / 3
    bound = cutoff
    for multiplicity, s, e in triples:
        radius = (alpha * s - cutoff) / (s * e)
        assert 0 <= radius <= 1
        bound += multiplicity * s * e * radius**3 / 3
    return bound


def verify_gate():
    # Eisenstein pairs encode a+b omega with omega^2 = -1-omega.
    roots = ((1, 0), (0, 1), (-1, -1))
    vectors = []
    for plane in range(3):
        for a, b in roots:
            z = [(0, 0)] * 3
            z[(plane + 1) % 3] = (1, 0)
            z[(plane + 2) % 3] = (-a, -b)
            vectors.append(z)

    def conjugate(z):
        a, b = z
        return a - b, -b

    def multiply(z, w):
        a, b = z
        c, d = w
        return a*c - b*d, a*d + b*c - b*d

    def sum_pairs(pairs):
        return tuple(map(sum, zip(*pairs)))

    overlap_square_sum = F(0)
    for i, z in enumerate(vectors):
        for j, w in enumerate(vectors):
            a, b = sum_pairs(multiply(conjugate(x), y) for x, y in zip(z, w))
            overlap = F(a*a - a*b + b*b, 4)
            assert overlap == (1 if i == j else F(1, 4))
            overlap_square_sum += overlap**2
    assert overlap_square_sum / 81 == F(1, 6)
    for i, j in product(range(3), repeat=2):
        assert sum_pairs(multiply(z[i], conjugate(z[j])) for z in vectors) == (
            6 * (i == j), 0)

    # 8(1-sqrt(3)/2) > 1 is equivalent to 49 > 48.
    assert 7**2 > 16 * 3
    v = F(3, 4)
    assert cap_bound(v, [(9, F(1), F(1, 2))], -F(1, 12)) == -F(1, 36)
    assert cap_bound(F(2, 3), [(9, F(1), F(1, 2))], -F(1, 18)) == 0
    assert cap_bound(v, [(9, F(1), F(79, 200))], -F(29, 600)) == -F(1, 225)
    assert cap_bound(F(221, 300), [(9, F(1), F(79, 200))], -F(79, 1800)) == 0

    # Coordinate-rank-one costs: integrate (1-3t)^2 from t=0 to t=1/3.
    mean_coordinate_min = F(1, 3) - F(1, 3) + F(1, 9)
    assert mean_coordinate_min == F(1, 9)
    assert (1 - v) / 3 - mean_coordinate_min == -F(1, 36)

    flux = tuple(F(k, 100) for k in (48, 35, 63))
    frame_weights = tuple((flux[(g+1) % 3] + 1 - flux[(g+2) % 3]) / 3
                          for g in range(3))
    assert frame_weights == (F(6, 25), F(23, 60), F(113, 300))
    assert 3 * sum(frame_weights) == 3
    s = F(63, 100)
    c = frame_weights[0]
    big = (3 - s*c) / (3 - c)
    assert c*s + (3-c)*big == 3
    data = [(1, s, F(48, 100)), (2, big, F(48, 100)),
            (3, big, F(50, 100)), (3, big, F(49, 100))]
    bound = cap_bound(v, data, -F(1, 12))
    assert bound == -F(11190911593452684967, 470472169204967731200)
    assert bound < -F(1, 50)

    mean_coordinate_max = sum(F((-1)**(j + 1) * comb(3, j), 3*j)
                              for j in range(1, 4))
    assert mean_coordinate_max == F(11, 18)
    assert 1 - 3 * (1 - mean_coordinate_max) / 2 == F(5, 12)
    # Both cos(pi/9) and 7/8 lie above 1/2, where 4x^3-3x increases.
    assert 4 * F(7, 8)**3 - 3 * F(7, 8) < F(1, 2)
    assert (1 + 4 * F(7, 8)) / 6 == F(3, 4)


def verify():
    spectrum = tuple(F(jacobi(k)[0], sum(jacobi(k))) for k in range(7))
    assert spectrum == (F(1), -F(1, 2), F(1, 3), -F(1, 4),
                        F(1, 5), -F(1, 6), F(1, 7))
    assert tuple(len(basis(k)) for k in range(7)) == (1, 8, 27, 64, 125, 216, 343)
    for i, j, k in combinations_with_replacement(range(7), 3):
        assert zonal_triangle(i, j, k) == contract(
            zonal_polynomial(i), zonal_polynomial(j), zonal_polynomial(k))
    assert zonal_triangle(0, 1, 1) == -F(1, 4)
    assert zonal_triangle(1, 1, 1) == F(1, 5)
    assert zonal_triangle(6, 6, 6) == -F(100393, 11316305)
    for k, expected in ((1, F(1, 60)), (6, F(23, 3910915008))):
        assert triangle(((k, 0, 0), (0, k, 0)),
                        ((0, k, 0), (0, 0, k)),
                        ((0, 0, k), (k, 0, 0))) == expected
    for k in range(7):
        for a, b in basis(k):
            derivative = defaultdict(F)
            for (row, col), value in harmonic(a, b).items():
                for i in range(3):
                    if row[i] and col[i]:
                        derivative[remove_unit(row, i), remove_unit(col, i)] += (
                            value * row[i] * col[i])
            assert all(value == 0 for value in derivative.values())
    verify_gate()
    print("Track 1: spectrum 0–6, all 84 common-axis contractions, "
          "full tensor formula, and exact Gate 0 inequalities verified.")


if __name__ == "__main__":
    verify()
