"""Exact checks for the splitting rates and tagged changes of measure."""

from fractions import Fraction as F
from math import comb, factorial
from itertools import product


def integral(i, j):
    # Integral of x^i (1-x)^j on [0,1].
    return F(factorial(i) * factorial(j), factorial(i + j + 1))


def harmonic(n):
    return sum((F(1, i) for i in range(1, n + 1)), F(0))


count = 0
for m in range(2, 101):
    rate = F(0)
    for i in range(1, m):
        actual = comb(m, i) * integral(i - 1, m - i - 1) / 2
        assert actual == F(m, 2 * i * (m - i))
        rate += actual
        count += 1
    assert rate == harmonic(m - 1)
print(
    count, "ordered split rates and 99 total rates for clades of sizes 2 through 100."
)

# Discrete binary dislocations with finite intensity. At a uniformly tagged
# point the two possible child fractions have their own sizes as probabilities.
rates = [(F(1, 2), F(2)), (F(1, 4), F(1, 3)), (F(2, 5), F(5, 2))]
children = [(z, r) for p, r in rates for z in (p, 1 - p)]
checks = 0
for q in range(2, 8):
    k = sum(r * (1 - p**q - (1 - p) ** q) for p, r in rates)
    assert sum(r * z * (1 - z ** (q - 1)) for z, r in children) == k
    assert sum(r for _, r in rates) - sum(r * z**q for z, r in children) == k
    for steps in range(1, 5):
        for history in product(children, repeat=steps):
            raw = tag = tilt = size = F(1)
            for z, r in history:
                raw *= r
                tag *= z * r
                tilt *= r * z**q
                size *= z
            assert raw * size == tag and tag * size ** (q - 1) == tilt
            assert tilt / size**q == raw
            checks += 1
print(checks, "tagged path weight checks with discrete dislocation measures.")
