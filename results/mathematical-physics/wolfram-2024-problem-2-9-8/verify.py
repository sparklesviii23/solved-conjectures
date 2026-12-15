"""Exact checks of the flux direction, face centre, and two volumes."""

from fractions import Fraction as F
from itertools import product

c = (F(1, 3),) * 3


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


assert dot(c, (1, -1, 0)) == 0
assert [v for v in product((-1, 1), repeat=3) if dot(v, c) == 1] == [(1, 1, 1)]
assert all(dot(v, c) <= 1 for v in product((-1, 1), repeat=3))
D = F(1, 2) ** 3 / 6
off = (1 - F(3, 4)) ** 2 / 2
assert D == F(1, 48) and off == F(1, 32)
print("Trial flow has zero divergence coefficient.")
print("Tetrahedron and zero trial flow subregion volumes:", D, off)
