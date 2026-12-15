"""Finite tests of the persistence step. No simulation of an infinite process."""

from fractions import Fraction as Q
from functools import lru_cache
from random import Random
from itertools import accumulate

rng = Random(1595)
checks = inside = 0
for mode in ["inverse", "log", "rational"]:
    count = 0
    for sample in range(40):
        points = [0] + list(accumulate(rng.randrange(1, 10000) ** 2 for _ in range(17)))

        def cost(i, j):
            d = points[j] - points[i]
            if mode == "log":
                return d
            if mode == "inverse":
                return -Q(1, d)
            return Q(d, 10**7 + d)

        def combine(x, y, z):
            return x * y * z if mode == "log" else x + y + z

        @lru_cache(None)
        def opt(i, j):
            if i > j:
                return int(mode == "log"), frozenset()
            options = []
            for k in range(i + 1, j + 1, 2):
                v, A = opt(i + 1, k - 1)
                w, B = opt(k + 1, j)
                options.append((combine(cost(i, k), v, w), A | B | {(i, k)}))
            r = min(options, key=lambda pair: pair[0])
            assert sum(x == r[0] for x, _ in options) == 1
            return r

        for i in range(len(points)):
            for j in range(i + 3, len(points), 2):
                F = opt(i, j)[1]
                if (i, j) not in F:
                    continue
                for a in range(i + 1):
                    for b in range(j, len(points)):
                        if (b - a) % 2 == 0 or (a, b) == (i, j):
                            continue
                        big = opt(a, b)[1]
                        assert F - {(i, j)} <= big
                        count += 1
                        if a < i and b > j:
                            inside += 1
        opt.cache_clear()
    print(mode, count, "strict enlargements")
    checks += count
print(checks, "total persistence checks including", inside, "two-sided enlargements")
