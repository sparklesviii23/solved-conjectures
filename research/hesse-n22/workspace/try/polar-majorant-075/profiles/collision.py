"""Exact low-minimum bands from a distinguished contact and collision mass."""
import json
from fractions import Fraction
from math import comb, isqrt


F = Fraction

# Visibility, last point of the archived low tail, polar cost coefficients.
CASES = (
    ("3/4", "1953/10000", "13738/100000", "18198/1000000"),
    ("147/200", "296/1250", "13519/100000", "1778/100000"),
    ("29/40", "341/1250", "13389/100000", "17374/1000000"),
    ("143/200", "777/2500", "13268/100000", "169/10000"),
)

# Original exact 3/4 rows copied from qutrit-075/tails/collision_closed.json.
ARCHIVED_075 = (
    ("0.1873", "0.19", (11725943, 7994039, -711531, -1206383)),
    ("0.19", "0.193", (11582060, 7947624, -768569, -1189809)),
    ("0.193", "0.194", (11541665, 7937835, -786749, -1185840)),
    ("0.194", "0.195", (11503484, 7929672, -804436, -1182313)),
    ("0.195", "0.1953", (11479577, 7916985, -808372, -1178566)),
)


def polynomial_on_interval(coefficients, left, right, depth=0):
    degree = len(coefficients) - 1
    width = right - left
    power = [
        width**k * sum(
            coefficients[j] * comb(j, k) * left ** (j - k)
            for j in range(k, degree + 1)
        )
        for k in range(degree + 1)
    ]
    bernstein = [
        sum(power[k] * F(comb(j, k), comb(degree, k)) for k in range(j + 1))
        for j in range(degree + 1)
    ]
    if min(bernstein) >= 0:
        return
    assert min(bernstein[0], bernstein[-1]) >= 0 and depth < 24
    midpoint = (left + right) / 2
    polynomial_on_interval(coefficients, left, midpoint, depth + 1)
    polynomial_on_interval(coefficients, midpoint, right, depth + 1)


def check_band(v, B, C, band):
    left, right, numerators = band
    lo, hi = F(left), F(right)
    lam, mu, cb, co = [F(n, 10**10) for n in numerators]
    assert 0 < lo <= hi <= 1 and cb <= 0 and co <= 0
    ratio = 3 / (1 - v) - 2

    def interval(p, q, default, depth=0):
        low = max(lo, (1 - v) / (v * (2 - 3 * p)))
        high = min(hi if default else ratio * hi, (1 + 2 * v) / (1 - v + 3 * v * p))
        if p:
            high = min(high, lo + (1 - lo) / p)
        if high < low:
            return 1
        for s in (low, high):
            x = max(p, min(q, (lam * s + mu) / (2 * s)))
            if x * x * s - lam * x * s - mu * x - (cb if default else co) < 0:
                assert depth < 24
                middle = (p + q) / 2
                return interval(p, middle, default, depth + 1) + interval(middle, q, default, depth + 1)
        return 1

    count = sum(interval(F(0), F(1, 3), default) for default in (False, True))
    moment = lam + mu + cb + 8 * co
    margin = (2 * (1 - v) - v * hi) / 3 - B - C + 3 * B * moment
    assert margin > 0
    return lo, hi, margin, count


def check_simple_tail(v, m, B, C):
    ratio = 3 / (1 - v) - 2
    scale = 10**9
    lower_numerator = isqrt(int(ratio * scale**2))
    low, high = F(lower_numerator, scale), F(lower_numerator + 1, scale)
    assert low**2 <= ratio <= high**2 and m * high < 1
    moment = (1 + m * low)**2 / (9 * m * (1 + high)**2)
    margin = (2 * (1 - v) - v * m) / 3 - B - C + 3 * B * moment
    assert margin > 0


def verify(data):
    bounds = []
    for visibility, archived, b, c in CASES:
        v, endpoint, B, C = map(F, (visibility, archived, b, c))
        assert min(B, C) > 0
        polynomial_on_interval((B, 0, C - B - F(1, 2), F(1, 2)), F(0), v)
        polynomial_on_interval((B, v * (C - F(1, 2)), v / 2 - B, 0), v, F(1))
        if v == F(3, 4):
            tail = F(1873, 10000)
            check_simple_tail(v, tail, B, C)
            for left, right, nums in ARCHIVED_075:
                lo, hi, _, _ = check_band(v, B, C, (left, right, [n * 100 for n in nums]))
                assert lo == tail < hi
                tail = hi
            assert tail == endpoint
        else:
            check_simple_tail(v, endpoint, B, C)
        for band in data[visibility]:
            lo, hi, margin, cells = check_band(v, B, C, band)
            assert lo == endpoint and hi > endpoint
            endpoint = hi
            print("Distinguished collision", v, lo, hi, "surplus", margin, "cells", cells)
        bounds.append((v, F(0), endpoint))
    return bounds


if __name__ == "__main__":
    from pathlib import Path

    assert __debug__
    for level, lo, hi in verify(json.loads(Path(__file__).with_name("collision.json").read_text())):
        print("Covered minimum-trace interval", level, lo, hi)
