"""Deterministic checks of formulas in the Fourier martingale proof."""

import cmath
from math import erf, exp, pi, sqrt


def integrate(f, lo, hi, n=4096):
    assert not n % 2
    step = (hi - lo) / n
    return (
        step
        / 3
        * (
            f(lo)
            + f(hi)
            + sum((4 if j % 2 else 2) * f(lo + j * step) for j in range(1, n))
        )
    )


def close(x, y, tol=1e-9):
    assert abs(x - y) <= tol * (1 + abs(y)), (x, y)


def reflection():
    count = 0
    for b in (0.25, 1, 3):
        for s in (0.25, 1, 4, 16):

            def density(y, b=b, s=s):
                return (
                    exp(-((b - y) ** 2) / (2 * s)) - exp(-((b + y) ** 2) / (2 * s))
                ) / sqrt(2 * pi * s)

            top = b + 14 * sqrt(s)
            close(integrate(density, 0, top), erf(b / sqrt(2 * s)))
            close(integrate(lambda y: y * density(y), 0, top), b)
            for t in (0.5, 2, 7):
                close(
                    integrate(lambda y, t=t: erf(y / sqrt(2 * t)) * density(y), 0, top),
                    erf(b / sqrt(2 * (s + t))),
                )
                count += 1
    print("reflection and stopped first moment", 12)
    print("survival composition", count)


def constants():
    # The tent and powers of it are Lipschitz covariance kernels.
    # After z=x^2 the endpoint singularity disappears.
    from math import comb

    for p in (1, 2, 3, 4, 5):

        def k(z, p=p):
            return max(0, 1 - abs(z)) ** p

        def a(z, p=p):
            return exp(
                0.5 * sum(comb(p, m) * (-abs(z)) ** m / m for m in range(1, p + 1))
            )

        close(integrate(lambda x: k(x * x) * a(x * x), 0, 1), a(1))
        if p == 1:
            close(a(1), exp(-0.5))
        for z in (0, 0.2, 0.7, 1):
            for L in (0.5, 1, 4):
                moment = exp(0.5 * integrate(lambda w, z=z: k(z * exp(-w)) - 1, 0, L))
                close(moment, a(z) / a(z * exp(-L)))
    print("critical variance constants", 5)
    print("two-point scale moments", 60)


def brackets():
    # A finite mesh with variance kernel k((i-j)/band).
    # All arrays below have finite support and zero extension.
    def form(f, g, freq, band):
        return sum(
            x * y * cmath.exp(1j * freq * (i - j)) * max(0, 1 - abs(i - j) / band)
            for i, x in enumerate(f)
            for j, y in enumerate(g)
        )

    count = 0
    for band in (2, 4, 9, 16, 30):
        for offset in range(1, 6):
            freq = pi / offset
            f = [(1 + (j**2 + 3 * j) % 7) / 8 for j in range(20)]
            g = [0] * offset + f
            f = f + [0] * offset
            h = [x - y for x, y in zip(f, g)]
            q = form(f, f, freq, band)
            close(form(g, g, freq, band), q)
            assert q.real >= -1e-9 and abs(q.imag) < 1e-9
            assert (
                abs(form(f, g, freq, band) + q)
                <= 2 * offset * sum(x * x for x in f) + 1e-8
            )
            assert (
                4 * abs(q)
                <= band * sum(x * x for x in h)
                + 4 * offset * sum(x * x for x in f)
                + 1e-8
            )
            cc = sum(
                x * y * cmath.exp(1j * freq * (i + j)) * max(0, 1 - abs(i - j) / band)
                for i, x in enumerate(f)
                for j, y in enumerate(f)
            )
            assert abs(cc) <= q.real + 1e-9
            close(cmath.exp(1j * freq * offset), -1)
            assert abs(cmath.exp(2j * freq * offset) + 1) > 1
            count += 1
    print("bracket and half-period bounds", count)
    print("full-period controls", count)


if __name__ == "__main__":
    reflection()
    constants()
    brackets()
