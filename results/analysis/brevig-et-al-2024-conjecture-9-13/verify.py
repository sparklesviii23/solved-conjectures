"""Check dyadic exponents and elementary scalar bounds only."""

from fractions import Fraction as F

for j in range(1, 1001):
    p = 2 + F(j, 100)
    alpha = 2 / p
    tail = 1 / p - (p - 1) / p
    assert tail == -1 + alpha
    assert -2 - alpha + tail == -3
    assert -F(3, 2) + (1 + alpha * (p - 2)) / 2 == -alpha
    assert 0 < alpha < 1 and alpha - 1 > -1


def signed(x, k):
    return abs(x) ** (k - 1) * x


count = 0
for p in range(4, 22, 2):
    for a in range(-12, 13):
        for b in range(-12, 13):
            energy = (signed(a, p - 1) - signed(b, p - 1)) * (a - b)
            assert abs(a) ** (p - 2) * (a - b) ** 2 <= 2 ** (p - 2) * energy
            assert (signed(a, p // 2) - signed(b, p // 2)) ** 2 <= p**2 * energy
            count += 1
print("Dyadic powers checked at 1,000 rational exponents.")
print("Scalar inequalities checked at", count, "integer triples.")
