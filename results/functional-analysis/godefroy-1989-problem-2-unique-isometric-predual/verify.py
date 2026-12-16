"""Exact finite tests of the two slices, swap, and coefficient equations."""

from fractions import Fraction as F
from itertools import product


# A two-dimensional l1 ball, with coordinates exchanged by S.
# Besides the full ball use [0,e1], [0,e2], {0}.
def distance(x):
    a, b = x

    def gap(z):
        return max(0, -z, z - 1)

    return (
        max(0, abs(a) + abs(b) - 1),
        gap(a) + abs(b),
        gap(b) + abs(a),
        abs(a) + abs(b),
    )


def ball(x, h):
    return (
        sum(map(abs, x)) <= 1
        and sum(t * t for t in h) <= 1
        and all(
            u <= 1 - t and v <= 1 + t
            for u, v, t in zip(distance(x), distance(tuple(-a for a in x)), h)
        )
    )


def translate(h, i, sign):
    return tuple(t + sign * (i == j) for j, t in enumerate(h))


def swap(h):
    return (h[0], h[2], h[1], h[3])


def grid(n):
    return [F(i, n) for i in range(-n, n + 1)]


zero = (0,) * 4
count = 0
for x in product(grid(2), repeat=2):
    for i in range(4):
        assert ball(x, translate(zero, i, 1)) == (
            distance(x)[i] == 0 and sum(map(abs, x)) <= 1
        )
    for h in product(grid(2), repeat=4):
        assert ball(x, h) == ball(x[::-1], swap(h))
        lhs = ball(x, translate(h, 0, 1)) and ball(x, translate(h, 0, -1))
        assert lhs == (h == zero and sum(map(abs, x)) <= 1)
        if sum(map(abs, x)) <= F(1, 2) and sum(t * t for t in h) <= F(1, 4):
            assert ball(x, h)
        count += 1
print("Finite norm and swap checks", count, "slice checks", 25 * 4)

steps = [F(i, 64) for i in range(65)]
sol = []
for t, s in product(steps, repeat=2):
    # The segment from (1,1,0) to (0,0,1) has equal first two coordinates.
    v = (t, s, 1 - s)
    assert (v == (t, t, 1 - t)) == (s == t)
    a = t * s + (1 - t) * (1 - s)
    assert 1 - a == t * (1 - s) + (1 - t) * s
    if a == 1:
        sol.append((t, s))
assert sol == [(0, 0), (1, 1)]
print(
    "Coefficient pairs",
    len(steps) ** 2,
    "passing outer limit",
    [(int(t), int(s)) for t, s in sol],
)
