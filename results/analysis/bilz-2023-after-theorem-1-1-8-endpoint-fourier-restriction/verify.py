"""Finite exact checks of frequency overlaps and scaling."""

from fractions import Fraction as Q
from itertools import product
from math import prod
from collections import Counter

checks = 0
for d in (1, 2, 3):
    for N in range(2, 7):
        grid = list(product(range(N), repeat=d))
        overlaps = Counter(
            tuple(x - y for x, y in zip(a, b)) for a in grid for b in grid
        )
        for t in product(range(-N - 1, N + 2), repeat=d):
            assert overlaps[t] == prod(max(N - abs(x), 0) for x in t)
            checks += 1
        # A quadratic form at a fourth root of unity with integer coefficients.
        vec = {x: 1 + sum(x) for x in product(range(-1, 3), repeat=d)}

        def term(x):
            return vec[x] * 1j ** (sum(x) % 4)

        sums = Counter()
        for x in vec:
            for y in grid:
                sums[tuple(a - b for a, b in zip(x, y))] += term(x)
        left = sum(v * v.conjugate() for v in sums.values())
        right = sum(
            term(x) * term(y).conjugate() * overlaps[tuple(a - b for a, b in zip(x, y))]
            for x in vec
            for y in vec
        )
        assert left == right
print(checks, "frequency overlap counts and 15 quadratic forms")
for d in range(1, 11):
    for j in range(1, 100):
        alpha = Q(d * j, 100)
        p = 2 * d / (2 * d - alpha)
        assert 1 < p < 2 and 2 * d * (1 - 1 / p) == alpha
print("990 endpoint scaling identities")
