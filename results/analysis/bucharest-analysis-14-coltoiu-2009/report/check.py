"""Checks of the scalar identities in the proof. Standard library only."""
from itertools import product
from math import cos, exp, pi

vectors = [complex(x, y) for x, y in product(range(-2, 3), repeat=2)]
pairs = 0
for T, P, L in product(vectors, repeat=3):
    def norm2(v):
        return (v * v.conjugate()).real
    levi_t = -2 * (T * L.conjugate()).real
    levi_phi = norm2(L) - 2 * (P * L.conjugate()).real
    assert levi_t + levi_phi + norm2(T + P) == norm2(T + P - L)
    pairs += 1
print("Exact Levi form scalar checks", pairs)
for mu in [0.2, 1, 2, 5]:
    b = pi / (2 * mu)
    for k in range(-99, 100):
        y = b * k / 100
        assert cos(mu * y) > 0
        for sign in (-1, 1):
            h = lambda x: exp(sign * mu * x) * cos(mu * y)
            assert abs(h(1) / h(0) - exp(sign * mu)) < 1e-12
    assert cos(mu * b * 1.01) < 0
print("Weight and critical-strip samples passed")
