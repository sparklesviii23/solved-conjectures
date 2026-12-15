"""Exact bounds. Round only the final contribution from each stage."""

from fractions import Fraction as F

n, m = 24, 40
r = F(1, 16)
eta = kappa = F(1, 10**8)
bound = F(1, 10**5)
scale = 10**6
M = C = S = count = 0
rank = 0
for i in range(n):
    d = r ** (n - i)
    U = r**i
    if i < n - 1:
        v = [F(2 * m - j, 2 * m * 2**k) for k in range(4) for j in range(m)] + [r]
        p = [(z - d) / (1 - d) * (1 - eta * (1 - z)) for z in v[:-1]] + [kappa]
    else:
        v = [F(1), r]
        p = [F(1), F(0)]
    D = Mi = Si = 0
    Ci = (1 - p[-1]) * bound / r
    for a, b, y, z in zip(v, v[1:], p, p[1:]):
        assert a > b >= r and y > z >= 0
        level = U * (a - d) / (kappa**i * y)
        assert level > rank
        rank = level
        D += (a * a - b * b) / (2 * y)
        Mi += D * (y - z) / (a * b)
        Si += (D - b * (a - b) / y) * (y - z) / (a * b)
        Ci += (1 - p[-1]) * ((a - r) ** 2 - (b - r) ** 2) / (2 * r * y) + (a - b) * (
            y - p[-1]
        ) / y
        count += 1
    assert (bound + D) * p[-1] / r**2 <= bound
    M += Mi * scale // 1
    S += Si * scale // 1
    C -= (-Ci * scale) // 1
assert count == 3681 and M > S > 2 * C
assert (M, S, C) == (620393035, 617778460, 308445517)
print("Positive probability masses:", count)
print("All stage-start ranks increase strictly.")
print("Lower bounds in millionths for M-SERPT and SERPT:", M, S)
print("Upper bound in millionths for the comparison policy:", C)
print("M-SERPT minus twice this policy, lower bound in millionths:", M - 2 * C)
