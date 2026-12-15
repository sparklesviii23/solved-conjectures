"""Check the quadratic comparison by matching polynomial coefficients.
The geometry and the probability limit are in the written proof.
"""

from fractions import Fraction as F
from itertools import product


def difference(c, x, y):
    # W = x + (y-x-b)t + bt^2
    m = min(x, y)
    b = c * m / (2 + c / 4)
    left = (c * x - 2 * b, c * (y - x - b), c * b)
    # c[(1-t)(x-m) + t(y-m) + b(t-1/2)^2]
    right = (c * (x - m + b / 4), c * (y - m - x + m - b), c * b)
    assert left == right
    assert (b > 0) == (m > 0)


grid = [F(0), F(1, 1000), F(1, 2), F(1), F(1000)]
for values in product(grid[1:], grid, grid):
    difference(*values)
print("Quadratic comparison coefficients agree for 100 rational triples.")
