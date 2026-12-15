"""Two-donor rational examples. The proof covers arbitrary finite profiles."""

from fractions import Fraction as Q
from itertools import product
from functools import lru_cache


def normalize(v):
    return tuple(x / sum(v) for x in v)


def value(v, a):
    return min(y / x for x, y in zip(v, a) if x)


@lru_cache(None)
def nash(v, w, c, d):
    # z is the ratio of the two utilities. On each linear interval
    # maximize z^c / (A z + B)^(c+d), also checking the breakpoints.
    zset = {y / x for x, y in zip(v, w) if x * y}
    for bits in product(range(2), repeat=len(v)):
        A = sum(x * b for x, b in zip(v, bits))
        B = sum(y * (1 - b) for y, b in zip(w, bits))
        if A * B:
            zset.add(c * B / (d * A))

    def amounts(z):
        return tuple(max(x * z, y) for x, y in zip(v, w))

    z = max(zset, key=lambda z: z**c / sum(amounts(z)) ** (c + d))
    return tuple((c + d) * e for e in normalize(amounts(z)))


rows = sorted(
    {
        normalize(tuple(map(Q, row)))
        for row in product(range(4), repeat=3)
        if 0 < sum(row) <= 4
    }
)
sp = delete = decrease = 0
for c, d in ((1, 1), (1, 2), (2, 1)):
    for v, w in product(rows, repeat=2):
        a = nash(v, w, c, d)
        t = value(v, a)
        assert sum(a) == c + d and t >= c and value(w, a) >= d
        for u in rows:
            assert value(v, nash(u, w, c, d)) <= t
            sp += 1
        for i, x in enumerate(v):
            if not x:
                continue
            u = list(v)
            u[i] /= 2
            b = nash(normalize(u), w, c, d)
            factor = value(u, b) / t
            assert factor >= 1
            assert all(y <= factor * z for y, z in zip(b, a))
            decrease += 1
            if a[i] > x * t:
                u[i] = Q(0)
                assert nash(normalize(u), w, c, d) == a
                delete += 1
print(sp, "unilateral strategyproofness comparisons")
print(decrease, "coordinate decreases and allocation ratio checks")
print(delete, "deletions of slack coordinates")
