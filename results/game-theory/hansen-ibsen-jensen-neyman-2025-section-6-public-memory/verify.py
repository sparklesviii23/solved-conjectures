"""Finite exact checks. The stochastic convergence proof is in paper.tex."""

from fractions import Fraction as F
from itertools import product

ratio = F(21, 20)
q = ratio**2
eta = q - 1
scale = F(1, 1000)
K = 2 / (1 - 1 / ratio)
levels = list(range(31))
phi = [scale / ratio**i for i in levels]  # a = 1/2
x = [u * u for u in phi]
H = [F(0)]
for j in levels[1:]:
    H.append(H[-1] + (phi[j - 1] - phi[j]) / x[j - 1])

tests = 0
grid = [F(i, 8) for i in range(9)]
for cap in [1, 2, 4, 8, 15, 30]:
    for i, reward, value in product(range(cap + 1), grid, grid):
        D = reward - value + eta
        j = i
        if D > 0 and i < cap:
            j += 1
        if D < 0 and i > 0:
            j -= 1
        prob = -x[i] * D / (phi[j] - phi[i]) if j != i else 0
        assert 0 <= prob <= K * phi[i] <= 1
        mean_phi = prob * (phi[j] - phi[i])
        mean_H = prob * (H[j] - H[i])
        assert mean_phi <= -x[i] * D + 2 * x[cap] * (i == cap)
        assert mean_H <= D + eta + (i == 0)
        assert prob * (H[j] - H[i]) ** 2 <= K / phi[i]
        if i != j:
            assert mean_phi == -x[i] * D
            assert mean_H == (D if i < j else D / q)
        tests += 1
print(f"{tests} update cases, including both boundaries, passed.")

# Big Match. Stopping pays j forever. Continuing pays 1-j this round.
for u, column in product(x, range(2)):
    stop = u / (1 + 2 * u)
    reward = stop * column + (1 - stop) * (1 - column)
    successor = stop * column + (1 - stop) / 2
    assert (u * reward + successor) / (1 + u) == F(1, 2)
print(f"Discounted value verified against both columns at {len(x)} levels.")
