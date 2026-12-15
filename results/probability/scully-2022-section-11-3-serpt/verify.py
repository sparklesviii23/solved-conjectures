"""Rational checks for the 64 stages. All bounds are one-sided."""

from fractions import Fraction as F

n = 64
r = F(1, 16)
eta = kappa = F(1, 10**8)
K = F(1, 10**5)
err = F(1, 1000)
assert kappa * (K + 2) / r**2 < K
assert (K + eta / (1 - eta)) / r < err
assert 2 * eta / r + 2 * kappa / r**2 < err
L = 8 * sum(F(1, 3**j * j) for j in (1, 3, 5))
assert L > F("2.77")
gap = 0
for i in range(n - 1):
    d = r ** (n - i)
    assert (1 - d / r) * (1 - eta) > F(1, 2)
    assert r / 2 > kappa
    reference = -(1 - r) * (2 + 224 * d) + (1 - 16 * d) * (1 + 14 * d) * L
    assert reference > (F(4, 5) if i < 62 else -1)
    gap += reference - 3 * err
last = K / r + 1 / r - 1
assert last < 16
gap -= 2 * last
assert gap > 0
print("64 stages checked. Load equals 1 - 2^(-256).")
print("Integer lower bound on the SERPT mean minus twice the stage mean:", gap // 1)
