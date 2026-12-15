"""Finite orbit checks and rational checks of numerical margins."""

from math import exp, log, sqrt, cos, sin, pi, fsum
from fractions import Fraction as Q
from itertools import combinations

tau = Q(1, 100)
eta = Q(1, 10**8)
kappa = Q(1, 10**14)
A = 10**6
assert kappa / tau**2 < eta
assert (2 + tau) ** 2 / (2 * A * A) < eta
assert 2 * (1 - eta) - (1 + eta) / (1 - eta) >= 1 - 5 * eta
assert (1 + eta) / (1 - 5 * eta) - (1 - eta) < 10 * eta
assert Q(7, 10) - 100 * 10 * eta > Q(69, 100)
assert tau**2 + 100 * 10 * eta < Q(1, 100)
assert 4 * tau**2 + 8 * eta < 2
assert 2 * eta / (1 + eta) > kappa
print("Rational margins for mass, kernel comparison and moment growth passed.")


def orbit(x, m, refl):
    return [
        complex(cos(2 * pi * j / m), sin(2 * pi * j / m)) * u
        for j in range(m)
        for u in ((x, x.conjugate()) if refl else (x,))
    ]


def stats(dists, t):
    sq = [(d / t) ** 2 for d in dists]
    ws = [exp(-z / 2) for z in sq]
    z = fsum(ws)
    return (
        z,
        fsum(a * w for a, w in zip(sq, ws)) / z,
        fsum(a * a * w for a, w in zip(sq, ws)) / z,
    )


def pairs(m, refl):
    points = [0j, 1 + 0j, 0.5j, 1 + 0.001j, 1 + 1e-8j, 1 + 1e-9, 1.3 + 2j, 3 + 1j]
    for x, y in combinations(points, 2):
        gx, gy = orbit(x, m, refl), orbit(y, m, refl)
        xy = [abs(x - z) for z in gy]
        delta = min(xy)
        if delta < 1e-12:
            continue
        L = 1 + log(len(gy))
        t0 = delta / sqrt(8 * L)
        xx = [abs(x - z) for z in gx]
        yy = [abs(y - z) for z in gy]
        basex, mx, _ = stats(xx, t0)
        basey, my, _ = stats(yy, t0)
        for k in range(-1, 15):
            s = t0 * 2**k
            t = s * A
            zx, ex, fx = stats(xx, t)
            zy, ey, fy = stats(yy, t)
            assert max(ex, ey) <= 2 * log(len(gx)) + 1e-9
            assert ex * ex <= fx + 1e-8 and ey * ey <= fy + 1e-8
            gamma = stats(xy, s)[0] / sqrt(stats(xx, s)[0] * stats(yy, s)[0])
            assert -1e-8 <= gamma <= 1 + 1e-8
            if s <= t0:
                assert gamma < 0.5
            if max(mx, my) < kappa and max(zx / basex, zy / basey) <= 1 + eta:
                assert 1 - gamma + 1e-11 >= 0.1 * min(1, (delta / s) ** 2)
                yield int(s >= delta)
            else:
                yield -1


rows = [
    k for m in (2, 3, 4, 8, 17, 31) for refl in (False, True) for k in pairs(m, refl)
]
print(f"{len(rows)} finite group, pair and scale tests (floating point).")
print(
    f"{rows.count(0) + rows.count(1)} separation lemma tests, including {rows.count(1)} at large kernel scales."
)
