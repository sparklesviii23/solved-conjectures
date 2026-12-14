"""Check the two scalar estimates before taking the p-th powers."""

from itertools import product
from fractions import Fraction as F

checks = 0
for metric in ("path", "star", "cycle"):
    points = range(7)

    def d(x, y):
        if metric == "path":
            return abs(x - y)
        if metric == "star":
            return 0 if x == y else x + y
        return min(abs(x - y), 7 - abs(x - y))

    for mask in range(64):
        K = [0] + [x for x in range(1, 7) if mask & (1 << (x - 1))]
        dist = [min(d(x, y) for y in K) for x in points]
        for a in map(F, ("1/2", "2/3", "1", "3/2", "2", "3", "5")):
            chi = [max(0, min(1, 2 - r / a)) for r in dist]
            for x, y in product(points, repeat=2):
                if not chi[x]:
                    x, y = y, x
                assert chi[y] * d(x, y) <= d(x, y)
                assert abs(chi[x] - chi[y]) * dist[x] <= 2 * d(x, y)
                if dist[x] == 0:
                    assert chi[x] == 1
                checks += 1
print(checks, "cutoff checks across three metrics, 64 sets and seven scales.")
