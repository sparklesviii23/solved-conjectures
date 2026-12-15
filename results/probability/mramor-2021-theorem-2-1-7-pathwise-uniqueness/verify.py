"""Exact inequalities used in the stopped Itô estimate."""

from fractions import Fraction as Q

radial = norm = 0
for d in (4, 6, 8, 16):
    p = 1 - Q(1, d)
    for i in range(1, 13):
        for j in range(1, i + 1):
            u, v = Q(i, 12), Q(j, 12)
            y, z = u**d, v**d
            A = u ** (d - 1) - v ** (d - 1)
            S = u ** (d - 1) + v ** (d - 1)
            assert 1 / v - 1 / u >= (1 - p) * A / (p * y)
            assert (y - z) / u <= A / p
            assert u ** (d // 2 - 1) - v ** (d // 2 - 1) <= A / u ** (d // 2)
            radial += 1
            for w in (0, Q(1, 1000), Q(1, 3), 1, 2):
                for eps in (Q(1, 10), Q(1, 10**6)):
                    V = S * w
                    H2 = A**2 + w**2
                    F2 = A**2 + V**2 + eps**2
                    assert F2 >= u ** (2 * d - 2) * H2
                    assert F2 <= 4 * (H2 + eps**2)
                    assert (eps**2 * A**2) ** 2 <= F2**3 * A**2
                    assert (V**2 * A**2) ** 2 <= F2**3 * V**2
                    assert V / y <= 2 * w / u
                    norm += 1
print(radial, "power comparisons")
print(norm, "regularized norm checks")
