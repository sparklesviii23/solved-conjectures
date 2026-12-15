"""Finite tests for the slice estimates. All comparisons are rational."""

from fractions import Fraction as F
from itertools import product

for i in range(32, 513):
    t = F(1, i)
    d = t**6 / 100
    assert (1 + t**2 / 2) / (1 + 15 * t**2 / 16) < 1 - t**2 / 4
    assert 8 * t**3 / 16 / t**2 == t / 2
    assert 2 * d < (t / 2) ** 2 and 2 * d / t**2 < t**3 / 16
    assert t**8 / (2 * (1 - t**24)) < t**8 / (1 + t**8)
    assert (1 - d / 4) / (1 + t**8) > 1 - d
    assert 6 * t + 2 * t**8 < 7 * t
print("Slice and tail estimates at 481 rational scales.")

# Unit vectors with Hilbert entries parametrized by Pythagorean triples.
# Later members can use coordinates assigned to earlier members.
t = F(1, 32)
vectors = []
for k in range(1, 81):
    b = F(2 * k, 1 + k**2)
    a = F(1 - k**2, 1 + k**2)
    z = {0: a, k: b, k + 1: t}
    vectors.append(z)
for i, j in product(range(len(vectors)), repeat=2):
    val = sum(v * vectors[j].get(c, 0) for c, v in vectors[i].items())
    if i == j:
        assert val == 1 + t**2
    else:
        assert val**2 <= 1 + t**2
print(len(vectors) ** 2, "ordered coordinate tests.")
