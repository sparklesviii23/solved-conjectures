"""Count points on v^3 = u^5 + 2 over F_(p^r), then recover the Jacobian order."""

from collections import Counter
from itertools import product
from math import gcd


def remainder(poly, modulus, p):
    """Remainder on division by a monic polynomial, low coefficient first."""
    work = list(poly)
    degree = len(modulus) - 1
    for high in reversed(range(degree, len(work))):
        lead = work[high]
        for j, coefficient in enumerate(modulus):
            i = high - degree + j
            work[i] = (work[i] - lead * coefficient) % p
    return tuple(work[:degree])


def count_points(p, modulus):
    degree = len(modulus) - 1
    for d in range(1, degree // 2 + 1):
        for low in product(range(p), repeat=d):
            assert any(remainder(modulus, low + (1,), p)), "reducible modulus"

    def multiply(x, y):
        coeffs = [0] * (2 * degree - 1)
        for i, a in enumerate(x):
            for j, b in enumerate(y):
                coeffs[i + j] += a * b
        return tuple(t % p for t in remainder(coeffs, modulus, p))

    cubes, shifted_fifths = Counter(), Counter()
    for x in product(range(p), repeat=degree):
        square = multiply(x, x)
        cube = multiply(square, x)
        fifth = multiply(square, cube)
        cubes[cube] += 1
        shifted_fifths[((fifth[0] + 2) % p,) + fifth[1:]] += 1
    # The smooth projective completion has one rational point at infinity.
    return 1 + sum(m * cubes[y] for y, m in shifted_fifths.items())


def jacobian_order(p, counts):
    """Newton identities and the functional equation for genus four."""
    traces = [p**r + 1 - count for r, count in enumerate(counts, 1)]
    coeffs = [1]
    for k in range(1, 5):
        numerator = -sum(coeffs[k-i] * traces[i-1] for i in range(1, k+1))
        assert numerator % k == 0
        coeffs.append(numerator // k)
    return sum(coeffs) + sum(coeffs[i] * p**(4-i) for i in range(4))


if __name__ == "__main__":
    orders = {}
    for p, linear in [(7, 1), (11, 4)]:
        moduli = [(0, 1), (1, 0, 1), (1, linear, 0, 1), (1, linear, 0, 0, 1)]
        counts = [count_points(p, m) for m in moduli]
        orders[p] = jacobian_order(p, counts)
        print(p, counts, orders[p])
    assert gcd(orders[7], orders[11]) == 1
    assert orders[7] % 11 and orders[11] % 7
