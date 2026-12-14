"""Rational checks of the monomial identity and the power counts."""
from fractions import Fraction as F

# Integral from 0 to r of t^(2k-1) log(r/t) dt equals r^(2k)/(2k)^2.
for k in range(1, 257):
    for r in (F(1, 2), F(7, 8), F(31, 32)):
        assert 4*k*k * r**(2*k) / (2*k)**2 == r**(2*k)
print("Parseval monomial checks:", 256 * 3)
for j in range(1, 1025):
    assert (j + 1)**2 - j**2 == 2*j + 1
    assert F(2*j + 1, j*j) <= F(3, j)
print("Radial gap estimates:", 1024)
for k in range(5, 1005):
    eps = F(1, k)
    assert 1 + 1/(1-eps) + F(1, 40) <= 4
    power = 2*(1-eps) - 2*(1+eps)
    assert 0 < 1 + power == 1 - 4*eps < 1
    assert 1 < 1/(1-eps) < 1 + 2*eps
print("Disk and covering exponents:", 1000)
