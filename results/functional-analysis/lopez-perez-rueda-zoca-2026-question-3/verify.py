"""Exact finite tests of the tree estimates. The Banach-space proof is analytic."""

from fractions import Fraction as F
from math import isqrt
from random import Random

rng = Random(1648)
options = [
    (0, 0, 1),
    (3, 4, 0),
    (4, 3, 0),
    (2, 3, 6),
    (6, 2, 3),
    (1, 0, 0),
    (0, 1, 0),
    (0, 3, 4),
]


def children(t):
    return [t + (0,), t + (1,)]


def flow():
    f = {(): F(1)}
    deficits = {}
    for depth in range(4):
        for t in level(f, depth):
            a, b, c = rng.choice(options)
            den = isqrt(a * a + b * b + c * c)
            assert den**2 == a * a + b * b + c * c
            v = f[t] / den
            f[t + (0,)] = a * v
            f[t + (1,)] = b * v
            deficits[t] = c * v
    for t in level(f, 4):
        deficits[t] = f[t]
    return f, deficits


def level(f, n):
    return [t for t in f if len(t) == n]


def extend(f, deficits, tag):
    y = f.copy()
    for t, d in deficits.items():
        if d:
            for j in range(1, 7 - len(t)):
                y[t + (tag,) * j] = d
    totals = {}
    for t, v in y.items():
        if t:
            totals[t[:-1]] = totals.get(t[:-1], 0) + v * v
    for t, v in y.items():
        if len(t) < 6:
            assert totals.get(t, 0) == v * v
    assert sum(y[t] ** 2 for t in level(y, 6)) == 1
    return y


def antichains(t):
    if len(t) == 3:
        return [[], [t]]
    a, b = children(t)
    return [[t]] + [l + r for l in antichains(a) for r in antichains(b)]


def envelope(t, x):
    if len(t) == 3:
        return x[t] ** 2
    return max(x.get(t, 0) ** 2, sum(envelope(c, x) for c in children(t)))


families = [a for a in antichains(()) if () not in a]


def test():
    f, df = flow()
    g, dg = flow()
    x = {t: (f[t] - g[t]) / 2 for t in f if t}
    assert max(sum(x[t] ** 2 for t in a) for a in families) == envelope((), x)
    u = extend(f, df, 2)
    v = extend(g, dg, 3)
    y = {}
    for t in set(u) | set(v):
        y[t] = x.get(t, 0) + u.get(t, 0) - f.get(t, 0) - v.get(t, 0) + g.get(t, 0)
        assert -v.get(t, 0) <= y[t] <= u.get(t, 0)
        assert y[t] - u.get(t, 0) + v.get(t, 0) == x.get(t, 0) - f.get(t, 0) + g.get(
            t, 0
        )
    assert sum(y[t] ** 2 for t in level(y, 6)) == 2
    # Compare the squared residual at level m with twice the loss of overlap.
    b = [sum(f[t] * g[t] for t in level(f, n)) for n in range(5)]
    for n in range(1, 5):
        for m in range(n, 5):
            err = F(0)
            for s in level(f, m):
                t = s[:n]
                a = min(f[t], g[t])
                r = a * f[s] / f[t] if f[t] else 0
                z = a * g[s] / g[t] if g[t] else 0
                err += (r - z) ** 2
            assert err <= 2 * (b[n] - b[m])


for _ in range(120):
    test()
print("120 pairs of rational tree functions passed")
print(len(families), "antichains per envelope test")
print("1200 residual estimates and 240 extensions to level 6 passed")
