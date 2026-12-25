"""Arithmetic checks for the two inequalities of §1, using exact rationals."""
from fractions import Fraction
from math import comb

pairs = 0
for n in range(7, 151):
    w = {j: comb(n + j - 1, n) for j in range(1, n - 1)}
    assert 2 * (n // 2) >= n - 1
    assert Fraction(n, n + 1) > Fraction(n - 1, n + 1)
    for p in range(1, n - 2):
        for d in range(p + 1, n - 1):
            pairs += 1
            g = d - p
            e = Fraction(w[d], w[p]) - 1 - g
            assert e > 0
            if g >= 2:
                assert e > 1
            if p == 1:
                assert e >= n - 1 and (e == n - 1) == (d == 2)
            elif g == 1:
                assert e == Fraction(n, p) - 1
                assert e >= Fraction(3, n - 3)
    for m in range(1, n):
        if Fraction(3 * m, n - 3) <= Fraction(n - 1, n + 1):
            assert 2 * m < n
print("Exact integer and rational inequalities passed")
print("Dimension range 7 through 150")
print("Number of pivot and target degree pairs", pairs)
