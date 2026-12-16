"""Exact finite checks for the disk dual, strip walks and rotation step."""

from fractions import Fraction as F
from itertools import combinations, permutations
from math import comb, isqrt


def circle(t):
    return ((1 - t * t) / (1 + t * t), 2 * t / (1 + t * t))


def norm(x, y):
    a = sum((u - v) ** 2 for u, v in zip(x, y))
    b = F(isqrt(a.numerator), isqrt(a.denominator))
    assert b * b == a
    return b


def matchings(R, B):
    for k in range(min(len(R), len(B)) + 1):
        for r in combinations(R, k):
            for b in permutations(B, k):
                yield tuple(zip(r, b))


def finite(R, B, P, cost, upper, lower):
    # Check every minimizer of the partial assignment with boundary prices.
    def terms(M):
        a, b = map(set, zip(*M)) if M else (set(), set())
        return (
            [(r, s, cost[r, s]) for r, s in M]
            + [(r, -1, upper[r]) for r in R if r not in a]
            + [(-1, s, -lower[s]) for s in B if s not in b]
        )

    def objective(M):
        return sum(c for i, j, c in terms(M))

    options = list(matchings(R, B))
    opt = min(map(objective, options))
    cnt = 0
    for M in options:
        if objective(M) != opt:
            continue
        cnt += 1
        # Constraints h[i]-h[j]<=c, with h[-1]=0 after translation.
        edges = (
            [(i, j, cost[i, j]) for i in P for j in P]
            + [(i, -1, upper[i]) for i in P]
            + [(-1, i, -lower[i]) for i in P]
        )
        edges += [(j, i, -c) for i, j, c in terms(M)]
        h = {i: 0 for i in (*P, -1)}
        for _ in range(len(P)):
            for i, j, c in edges:
                h[i] = min(h[i], h[j] + c)
        assert all(h[i] - h[j] <= c for i, j, c in edges)
        assert sum(h[r] - h[-1] for r in R) - sum(h[b] - h[-1] for b in B) == opt
    return cnt


# Rational points on a circle with rational chord lengths (double angles).
def twice(t):
    x, y = circle(t)
    return (x * x - y * y, 2 * x * y)


P = tuple(range(6))
Z = (6, 7, 8)
points = [twice(F(j, 6)) for j in range(-4, 5)]
cost = {(i, j): norm(x, y) for i, x in enumerate(points) for j, y in enumerate(points)}
runs = opts = 0
for p in [(F(0), F(0)), (F(3, 5), F(4, 5)), (F(-1, 4), F(-2, 3)), (F(-1), F(0))]:
    values = {z: sum(a * b for a, b in zip(p, points[z])) for z in Z}
    upper = {i: min(values[z] + cost[i, z] for z in Z) for i in P}
    lower = {i: max(values[z] - cost[i, z] for z in Z) for i in P}
    for mask in range(1 << len(P)):
        R = tuple(i for i in P if mask >> i & 1)
        B = tuple(i for i in P if i not in R)
        opts += finite(R, B, P, cost, upper, lower)
        runs += 1
print(
    "Boundary assignment problems",
    runs,
    "optimal matchings with feasible tight potentials",
    opts,
)

tests = 0
for l in range(16):
    table = {0: 1}
    for s in range(129):

        def count(k):
            return comb(s, k) if 0 <= k <= s else 0

        # Subtract paths reflected at the first visit to -l-1.
        total = sum(
            count(j) - count(j + l + 1) for j in range(s + 1) if 2 * j - s >= -l
        )
        assert sum(table.values()) == total
        assert total <= (2 * l + 2) * comb(s, s // 2)
        table = {i: table.get(i - 1, 0) + table.get(i + 1, 0) for i in range(-l, s + 2)}
        tests += 1
print("Reflection and survival bound checks", tests)


def side(x, y, z):
    return (y[0] - x[0]) * (z[1] - x[1]) - (y[1] - x[1]) * (z[0] - x[0])


def rotate(u):
    x, y = circle(F(1, 100))
    return (x * u[0] - y * u[1], x * u[1] + y * u[0])


counted = 0
for a, b in combinations([circle(F(i, 5)) for i in range(-8, 9)], 2):
    c, d = rotate(a), rotate(b)
    assert side(a, b, c) * side(a, b, d) < 0 and side(c, d, a) * side(c, d, b) < 0
    counted += 1
print("Transverse chord crossings", counted)
