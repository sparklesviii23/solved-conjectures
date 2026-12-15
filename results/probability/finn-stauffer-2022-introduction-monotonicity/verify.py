"""Rational bounds for the explicit graph. No random draws are used."""

from fractions import Fraction as F

m = 10**24
T = m**5
N = m**4
L = 1000
assert L**8 == m
a = F(1, L)
low = (F(1, m**4), F(1, m**18))
high = [(F(1, m**2), low[1]), (low[0], F(1, m**16))]
assert m**21 * low[0] * low[1] == F(1, m)
assert N + 2 <= T
assert (N + 1) * L < T // 8
assert F(T, 8) + a + F(T, 8) < F(T, 2)
assert 2 * L * T > 3 * T
for lam, rho in [low] + high:
    assert m**25 * lam * rho >= m
    if (lam, rho) != low:
        assert m**21 * lam * rho >= m
    assert (low[0] <= lam <= F(1, m**2)) and (0 < rho <= F(1, m**16))
    assert N / (2 * lam) > 3 * T
    assert lam * T >= m
q = F(6 * L, m**2)
assert 0 < q < 1
R = (
    F(2 * T, 2**L)
    + F(4, T)
    + F(4, N)
    + F(6 * T * T, m**16)
    + F(2 * L, m**2)
    + 2 * q / (1 - q)
)
r = F(2, 2**L) + (F(1, m**16) + F(4, m**2)) * L
assert 0 < r < F(1, 2)
loss = r / (1 - r)
assert loss == r + (1 - r) * loss**2
rapid = a + 216 / (m * a**3)
low_upper = R + F(L**3, m) + rapid + F(8, m)
high_lower = 1 - R - rapid - loss
assert low_upper < F(1001, 10**6) < F(1, 100)
assert high_lower > F(998999, 10**6) > F(99, 100)
print("All path, return and tree estimates passed with exact rational arithmetic.")
print("Low survival < 0.001001. Both high survival probabilities > 0.998999.")
