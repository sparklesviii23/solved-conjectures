"""Finite exact arithmetic checks for the threshold and the two-law envelope."""

from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from math import exp, pi, sqrt


def check_threshold(rates, d):
    f = min(x * x + F(d, i) for i, x in enumerate(rates, 1))
    m = sum(x * x <= f / 4 for x in rates)
    assert 3 * m * f <= 4 * d
    s2 = 1 / (100 * d / f + m)
    assert f / (102 * d) <= s2 <= f / (100 * d)
    for x in rates[m:]:
        assert 4 * f / 25 < x * x
    # Posterior a and reflection, in one coordinate.
    w = sum(range(m))
    a = s2 * w
    theta = F(7, 11)
    other = 2 * a - theta

    def quadratic(t):
        return t * t / s2 - 2 * w * t

    assert quadratic(theta) == quadratic(other)
    assert 2 * a - other == theta


levels = [F(i, 8) for i in range(9)]
tested = 0
for n in range(1, 7):
    for vector in combinations_with_replacement(levels, n):
        for d in (1, 2, 5, 50):
            check_threshold(vector, d)
            tested += 1
for d in (1, 2, 100):
    check_threshold([F(0)] * (600 * d) + [F(1, 4), F(1)], d)
    tested += 1
print(f"Threshold counts, variance and reflection checked on {tested} cases.")

# Exhaustive two-atom probability distributions on a fixed grid.
pairs = 0
for p, r, rate in product(levels, repeat=3):
    if not rate or abs(p - r) > rate:
        continue
    c = 1 - (1 - rate) * (1 + abs(p - r))
    assert c >= 0
    q = [(1 - rate) * max(x, y) + c / 2 for x, y in ((p, r), (1 - p, 1 - r))]
    assert sum(q) == 1
    for v in (p, r):
        original = (v, 1 - v)
        noise = [(b - (1 - rate) * x) / rate for b, x in zip(q, original)]
        assert min(noise) >= 0 and sum(noise) == 1
        assert [(1 - rate) * x + rate * z for x, z in zip(original, noise)] == q
    pairs += 1
print(f"Two-atom common distributions checked on {pairs} ordered triples.")
assert exp(0.495) / 10 + 1 / 16 < 1 / 4
assert exp(-0.5) / sqrt(2 * pi) > 0.2
assert 10 * exp(-18) < 0.2
assert F(14, 15) * F(3, 4) / 2 > F(1, 5)
print("Numerical checks of tail constants passed.")
