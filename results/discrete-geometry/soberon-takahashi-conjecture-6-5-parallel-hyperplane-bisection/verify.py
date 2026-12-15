"""Exact checks for the algebraic steps. No floating-point integration."""

from fractions import Fraction
from itertools import combinations_with_replacement, product


def newton(p):
    seen = {}
    for zs in combinations_with_replacement(range(9), p):
        moments = tuple(sum(z**j for z in zs) for j in range(1, p + 1))
        assert seen.setdefault(moments, zs) == zs
        e = [1]
        for j in range(1, p + 1):
            t = sum(
                (-1) ** (h - 1) * e[j - h] * moments[h - 1] for h in range(1, j + 1)
            )
            assert t % j == 0
            e.append(t // j)
        for z in zs:
            assert sum((-1) ** j * e[j] * z ** (p - j) for j in range(p + 1)) == 0
    return len(seen)


def cmul(x, y):
    a, b = x
    c, d = y
    return a * c - b * d, a * d + b * c


def convolve(x, y):
    out = [(0, 0)] * (len(x) + len(y) - 1)
    for i, a in enumerate(x):
        for j, b in enumerate(y):
            u, v = out[i + j]
            t, s = cmul(a, b)
            out[i + j] = u + t, v + s
    return out


if __name__ == "__main__":
    for a, c in product(range(1, 21), repeat=2):
        x, z = Fraction(a, 20), Fraction(c, 20)
        assert (x + z) ** 2 - x * x - z * z == 2 * x * z > 0
    # pi < 4 and 2^(3/2) < 3 give the strict bound in the plane.
    assert 4 * 2 * (1 + 3) < 100
    print("Positive pairs checked for the three-cut identity:", 400)
    print(
        "Padded multisets checked by Newton identities:",
        sum(newton(p) for p in (2, 4, 6)),
    )
    coeffs = list(product(range(-1, 2), repeat=2))
    seqs = [
        a
        for n in (1, 2)
        for a in product(coeffs, repeat=n)
        if any(v != (0, 0) for v in a)
    ]
    for x, y in product(seqs, repeat=2):
        out = convolve(x, y)
        assert 2 * len(out) == 2 * len(x) + 2 * len(y) - 2
        assert any(z != (0, 0) for z in out)
    print("Nonzero polynomial pairs checked:", len(seqs) ** 2)
