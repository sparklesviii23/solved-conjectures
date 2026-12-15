"""Rational bounds for the strict inequality in dimension 24."""

from fractions import Fraction as F

lo, hi = F(2236, 1000), F(2237, 1000)
assert lo**2 < 5 < hi**2

# Machin's identity, with alternating Taylor bounds for arctangent.
pi_lo = 16 * (F(1, 5) - F(1, 3 * 5**3)) - 4 * F(1, 239)
assert pi_lo > F(314, 100)
s_lo = (3 + lo) / 5
s_hi = (3 + hi) / 5
r_lo = (1 + lo) / 4
area_sq_hi = 25 * (5 + hi) / 32
capacity_sq_hi = 2 * area_sq_hi * s_hi / F(314, 100) ** 2
m = 6
lhs = r_lo**4 * s_lo ** (4 * m)
assert lhs > capacity_sq_hi
print("Dimension", 4 * m)
print("Lower bound on r^4 s^24 exceeds", lhs * 1000 // 1, "/ 1000.")
print("Upper bound on c^2 is below", capacity_sq_hi * 1000 // 1 + 1, "/ 1000.")
