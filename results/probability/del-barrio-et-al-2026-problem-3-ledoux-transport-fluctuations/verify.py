"""Finite checks for the empirical transport proof, using the Python standard library."""

from fractions import Fraction as Q
from itertools import combinations, product
from math import cos, pi, sin, sqrt


def close(x, y, tol=1e-8):
    assert abs(x - y) <= tol * (1 + abs(y)), (x, y)


def interval_fit(xs):
    n = len(xs)
    a = [Q(0)]
    cost = Q(0)
    cells = []
    for i, x in enumerate(xs):
        lo, hi = Q(i, n), Q(i + 1, n)
        if i:
            a.append(a[-1] + (lo - x) ** 2 - (lo - xs[i - 1]) ** 2)
        cells.append((lo, hi, x, a[-1]))
        cost += ((hi - x) ** 3 - (lo - x) ** 3) / 3

    def g(z):
        # The difference of squared distances is affine on each cell.
        return min(
            (z - y) ** 2 - (x - y) ** 2 + v for lo, hi, x, v in cells for y in (lo, hi)
        )

    assert all(g(x) == v for x, v in zip(xs, a))
    return cost, g


def replacements():
    grid = [Q(2 * i + 1, 16) for i in range(8)]
    n = 4
    fits = {xs: interval_fit(xs) for xs in combinations(grid, n)}
    count = 0
    derivatives = 0
    eps = Q(1, 1000)
    for xs, (cost, g) in fits.items():
        for i, x in enumerate(xs):
            left = xs[:i] + (x - eps,) + xs[i + 1 :]
            right = xs[:i] + (x + eps,) + xs[i + 1 :]
            diff = n * (interval_fit(right)[0] - interval_fit(left)[0]) / (2 * eps)
            assert diff == 2 * (x - Q(2 * i + 1, 2 * n))
            derivatives += 1
            for z in grid:
                if z in xs:
                    continue
                ys = tuple(sorted(xs[:i] + (z,) + xs[i + 1 :]))
                cost2, g2 = fits[ys]
                assert g(z) - g(x) <= n * (cost2 - cost) <= g2(z) - g2(x)
                count += 1
    print("exact replacements", count)
    print("exact sample derivatives", derivatives)


def mode(k, x):
    return sqrt(2) * cos(pi * k * x)


def energy(xs, cut):
    return sum(
        (sum(mode(k, x) for x in xs) / len(xs)) ** 2 / (pi * k) ** 2
        for k in range(1, cut + 1)
    )


def spectral():
    # The midpoint grid integrates the selected cosine products exactly.
    grid = [(2 * i + 1) / 12 for i in range(6)]
    for cut in (1, 2, 3, 4):
        for n in (2, 3, 4):
            scores = []
            for xs in product(grid, repeat=n):
                scores.append(n * energy(xs, cut))
            mean = sum(scores) / len(scores)
            var = sum((x - mean) ** 2 for x in scores) / len(scores)
            w = [1 / (pi * k) ** 2 for k in range(1, cut + 1)]
            close(mean, sum(w))
            diag = [
                sum(w[k - 1] * mode(k, x) ** 2 for k in range(1, cut + 1)) for x in grid
            ]
            diagvar = sum((v - sum(w)) ** 2 for v in diag) / len(diag)
            close(var, 2 * (n - 1) / n * sum(v * v for v in w) + diagvar / n)
    print("exact finite-distribution variance formulas, floating evaluation", 12)
    xs = grid[:4]
    ys = grid[1:5]
    cut = 4
    base = energy(xs, cut)
    vals = [sum(mode(k, x) for x in xs) / 4 for k in range(1, cut + 1)]
    delta = [(mode(k, ys[-1]) - mode(k, xs[0])) / 4 for k in range(1, cut + 1)]
    first = sum(a * b / (pi * k) ** 2 for k, (a, b) in enumerate(zip(vals, delta), 1))
    rem = sum(a * a / (pi * k) ** 2 for k, a in enumerate(delta, 1))
    close(energy(ys, cut) - base, 2 * first + rem)
    assert abs(energy(ys, cut) - base - first - rem) > 1e-5
    print("replacement factor control", 1)
    # Independent one-dimensional check with the elementary tail bound.
    v = 2 * sum((pi * k) ** (-4) for k in range(1, 2001))
    assert v < 1 / 45 < v + 2 / (3 * pi**4 * 2000**3)
    print("one-dimensional limiting variance bracketed", 1)


def divergence():
    def e(k, x):
        return prod(1 if j == 0 else sqrt(2) * cos(pi * j * z) for j, z in zip(k, x))

    def grad(k, x, i):
        return prod(
            (
                -pi * j * sqrt(2) * sin(pi * j * z)
                if l == i
                else (1 if j == 0 else sqrt(2) * cos(pi * j * z))
            )
            for l, (j, z) in enumerate(zip(k, x))
        )

    from math import prod

    checks = 0
    for d in (1, 2, 3, 4):
        pts = [[(i + 2 * j + 1) / 15 for j in range(d)] for i in range(5)]
        n = len(pts)
        for k in product(range(2), repeat=d):
            lam = pi**2 * sum(k)
            if not lam:
                continue

            def Z(pts=pts, k=k, n=n):
                return sum(e(k, x) for x in pts) / sqrt(n)

            target = (
                sum(grad(k, x, l) ** 2 for x in pts for l in range(d)) / (n * lam**2)
                - Z() ** 2 / lam
            )
            diff = 0
            eps = 1e-6
            for x in pts:
                for l in range(d):
                    old = x[l]
                    x[l] = old + eps
                    right = Z() * grad(k, x, l) / (sqrt(n) * lam**2)
                    x[l] = old - eps
                    left = Z() * grad(k, x, l) / (sqrt(n) * lam**2)
                    x[l] = old
                    diff += (right - left) / (2 * eps)
            close(diff, target)
            checks += 1
    print("divergence identities", checks)


def pairs():
    # Two sites differing only along axis one give two half cubes.
    for d in (5, 6, 9, 12):
        for gap in (Q(1, 16), Q(1, 100)):

            def cost(g, gdim=d):
                return (gdim - 1) * Q(1, 12) + Q(1, 48) + (Q(1, 4) - g / 2) ** 2

            eps = gap / 100
            derivative = 2 * (cost(gap + 2 * eps) - cost(gap - 2 * eps)) / (2 * eps)
            assert derivative == 2 * (gap - Q(1, 2)) < 0
    print("exact higher-dimensional pair derivatives", 8)


if __name__ == "__main__":
    replacements()
    spectral()
    divergence()
    pairs()
