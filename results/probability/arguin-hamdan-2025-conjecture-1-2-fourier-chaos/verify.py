"""Deterministic finite checks. No external Python packages."""

from fractions import Fraction as Q
from itertools import product
from math import exp, log, pi, sqrt


def close(x, y):
    assert abs(x - y) < 2e-9 * (1 + abs(y)), (x, y)


def integrate(f, lo, hi, n=4096):
    h = (hi - lo) / n
    return (
        h
        / 3
        * (f(lo) + f(hi) + sum((2 + 2 * (j % 2)) * f(lo + h * j) for j in range(1, n)))
    )


def killed(t, a, y):
    return (exp(-((y - a) ** 2) / (2 * t)) - exp(-((y + a) ** 2) / (2 * t))) / sqrt(
        2 * pi * t
    )


def bridges():
    count = 0
    for a, y, t, u in product((0.2, 1.4, 3.0), (0.5, 1.2), (1, 3), (0.75, 2)):

        def density(z, a=a, y=y, t=t, u=u):
            return killed(t, a, z) * killed(u, z, y)

        close(integrate(density, 0, 30), killed(t + u, a, y))

        # Norm of a 3D Gaussian increment from radius a.
        def radial(x, a=a, y=y, t=t):
            return (
                2
                * pi
                * y
                * y
                * exp(-(a * a + y * y - 2 * a * y * x) / (2 * t))
                / (2 * pi * t) ** 1.5
            )

        close(integrate(radial, -1, 1), y / a * killed(t, a, y))
        c = 3 / (2 * sqrt(2))

        def gap(z, a=a, y=y, t=t):
            return a + (y - a) * z / t + z * (t - z)

        def original(z, t=t, a=a, y=y, c=c):
            return -c * ((y - a) / t + t - 2 * z) / (1 + t - z)

        def transformed(z, gap=gap, c=c, t=t):
            return c * gap(z) / (1 + t - z) ** 2

        close(
            integrate(original, 0, t),
            -c * y + c * a / (1 + t) + integrate(transformed, 0, t),
        )
        count += 1
    print("bridge composition, radial density and drift formulas", count, "each")


def kernel(x):
    # Normalized cubic B-spline with support [-1,1].
    h = 2 * abs(x)
    return 1 - Q(3, 2) * h * h + Q(3, 4) * h**3 if h <= 1 else max(Q(0), 2 - h) ** 3 / 4


def regression():
    vectors = [Q(j, 4) for j in (-7, -3, -1, 1, 2, 6)]
    for scale in [Q(j, 20) for j in range(1, 21)]:
        pos = [scale * x for x in vectors]
        res = [[kernel(x - y) - kernel(x) * kernel(y) for y in pos] for x in pos]
        for i, x in enumerate(pos):
            for j, y in enumerate(pos):
                assert (
                    res[i][j] + (kernel(x) - 1) * (kernel(y) - 1)
                    == kernel(x - y) - kernel(x) - kernel(y) + 1
                )
        # Exact positive pivots after removing the central Gaussian coordinate.
        while res:
            pivot = res[0][0]
            assert pivot > 0
            res = [
                [res[i][j] - res[i][0] * res[0][j] / pivot for j in range(1, len(res))]
                for i in range(1, len(res))
            ]
    print("exact regression covariance matrices", 20)


def telescoping():
    cases = 0
    for vals in product((1, 1j, -1), repeat=7):
        total = 1
        for z in vals:
            total *= z
        for radius in (0, 1, 2, 4, 6):
            approx = 1
            pairs = 0
            for i, z in enumerate(vals):
                start = max(0, i - radius)
                term = z - 1
                for a in vals[start:i]:
                    term *= a
                approx += term
                if z != 1:
                    pairs += sum(a != 1 for a in vals[:start])
            assert abs(approx - total) <= 4 * pairs
            if radius == 6:
                assert approx == total
            cases += 1
    # Not retaining the preceding active site changes the product in this case.
    assert 1 + (-1 - 1) + (-1 - 1) != (-1) * (-1)
    print("telescoping and pair bounds", cases)
    print("omitted-neighbor control", 1)


def tails():
    q = sqrt(2)
    count = 0
    for g in (0.71, 0.8, 1, 1.2, 1.4, 1.414):
        delta = (q - g) ** 2
        assert 2 * g > q and 0 < delta < 1
        close(g * g - (2 * g - q) ** 2 / 2, 1 - delta)
        for t, s in product((1, 7, 30, 80), repeat=2):
            c = 3 / (2 * q)

            def D(u, c=c, g=g, q=q):
                return exp((1 + g * g / 2) * u - g * (q * u - c * log(1 + u)))

            close(
                (D(t) / D(s)) ** 2,
                ((1 + t) / (1 + s)) ** (2 * c * g) * exp(delta * (t - s)),
            )
            count += 1
    print("scale ratios", count)


if __name__ == "__main__":
    bridges()
    regression()
    telescoping()
    tails()
