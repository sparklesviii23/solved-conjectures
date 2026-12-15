"""Rational bounds for the table in Section 3 and checks of the shell rule."""

from fractions import Fraction as F
from math import factorial


def taylor(x, offset, count):
    return sum(
        (-1) ** i * x ** (2 * i + offset) / factorial(2 * i + offset)
        for i in range(count)
    )


def sin_upper(x):
    return taylor(x, 1, 7)


def cos_lower(x):
    return taylor(x, 0, 6)


def cos_upper(x):
    return taylor(x, 0, 7)


def check_row(f, ds, r, t):
    # All arguments are between 0 and 1. Sine increases, cosine decreases.
    hi, lo = F("3.14160"), F("3.14159")
    v = hi / f
    for d in ds:
        a, b = (cos_lower(hi / d), cos_upper(lo / d)) if d else (F(1), F(1))
        rad = a * a - sin_upper(v) ** 2
        assert rad > 0 and (b / r - cos_lower(v)) ** 2 < rad
    if f != 4:
        angle = hi / 4 + v / 4
        assert 0 < sin_upper(angle) < t * cos_lower(angle)
    assert r * t < 1


check_row(4, [5, 0], F(".75"), 1)
check_row(5, [4, 0], F(".63"), F("1.38"))
check_row(7, [3], F(".45"), F("1.26"))
print("All three angular inequalities pass with rational bounds.")


def shells(d, steps):
    ring = [1] * d
    total = 0
    for _ in range(steps):
        new = []
        for i, p in enumerate(ring):
            private = d - p - 4
            assert private >= 1
            lateral = sum(p > ring[k % len(ring)] for k in (i - 1, i + 1))
            assert private + 2 + lateral >= d - 3
            new.extend([2] + [1] * private)
        total += len(ring)
        ring = new
    return total


print("Triangular shell vertices checked:", sum(shells(d, 4) for d in range(7, 18)))
