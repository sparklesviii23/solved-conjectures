"""Small deterministic checks for the Fourier reduction and localization."""

from cmath import exp, pi
from fractions import Fraction as F
from itertools import product


def check(n, p):
    def root(k):
        return exp(2j * pi * (k % n) / n)

    seq = [(7 * i * i + 3 * i + 5) % 13 - 6 for i in range(n)]
    E = [abs(sum(seq[k] * root(k * j) for k in range(n))) ** 2 / n for j in range(n)]
    for i, j in product(range(p), repeat=2):
        actual = sum(seq[(k - i) % n] * seq[(k - j) % n] for k in range(n))
        predicted = sum(E[h] * root(h * (i - j)) for h in range(n))
        assert abs(actual - predicted) < 1e-8
    q = max(1, n // 6)
    w = [
        1 if k < p or p + 2 * q >= n else max(0, 1 - min(k - p + 1, n - k) / q)
        for k in range(n)
    ]
    S = sum(w)
    g = [sum(root(h * k) for k in range(p)) / p for h in range(n)]
    G = [sum(w[k] * root(h * k) for k in range(n)) / S for h in range(n)]
    assert (
        abs(
            sum(abs(x - y) ** 2 for x, y in zip(g, G))
            - n * sum(((k < p) / p - w[k] / S) ** 2 for k in range(n))
        )
        < 1e-8
    )
    for j in range(n):
        actual = (
            sum(
                abs(sum(seq[(k - i) % n] * root(i * j) for i in range(p))) ** 2
                for k in range(n)
            )
            / p**2
        )
        predicted = sum(E[h] * abs(g[(h - j) % n]) ** 2 for h in range(n))
        assert abs(actual - predicted) < 1e-8
    for L in range(1, n // 2 + 1):
        for h in range(n):
            count = sum((h + i) % n < L for i in range(L))
            assert count == max(0, L - min(h, n - h))
    return n


centers = sum(check(n, p) for n in range(3, 22) for p in range(1, n + 1))
print(
    "Fourier, Parseval and sliding interval identities passed for 3 <= n <= 21, 1 <= p <= n."
)
print(centers, "Fourier test values agreed within 1e-8.")
checks = 0
for a in range(1, 20):
    for r in range(a):
        for i in range(41):
            t = F(i, 40)
            assert a + 2 * r * t - (a - r) * t * t <= a + F(r * r, a - r)
            checks += 1
print(checks, "exact rational checks of the rank-one perturbation bound.")
