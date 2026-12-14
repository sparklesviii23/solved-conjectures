"""Exact examples of the interpolation formulas. No proof step uses this file."""
from fractions import Fraction as Q
from itertools import product


def add(x, y):
    return (x + y) / (1 + x*y)


def cosh_radius(x):
    return (1 + x*x) / (1 - x*x)


def sinh_radius(x):
    return 2*x / (1 - x*x)


grid = [Q(i, 4) for i in range(-3, 4)]
count = 0
for a, d, p, q in product(grid, [Q(-1), *grid, Q(1)], grid[4:], grid[4:]):
    r = add(p, q)
    b = add(a, r*d)
    assert add(-a, b)/r == d

    def extremal(z):
        return add(a, z*add(d, add(r, -z)))

    assert extremal(0) == a and extremal(r) == b
    assert extremal(p) == add(a, p*add(d, q))
    interp = (sinh_radius(q)*cosh_radius(a)
              + sinh_radius(p)*cosh_radius(add(a, r))) / sinh_radius(r)
    assert interp == cosh_radius(add(a, p))
    assert cosh_radius(extremal(p)) >= (
        sinh_radius(q)*cosh_radius(a) + sinh_radius(p)*cosh_radius(b)
    ) / sinh_radius(r)
    count += 1
print(count, "rational examples passed, including d = -1 and d = 1")
