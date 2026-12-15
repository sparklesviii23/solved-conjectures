"""Exact tests of the convexity estimate, slices and circle identities."""

from fractions import Fraction as F
from itertools import product


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def sq(a):
    return dot(a, a)


def main():
    # 2 sqrt(lambda) sqrt(2) < 1 on the containing cylinder.
    assert 4 * 2 < 16
    vec = list(product(range(-1, 2), repeat=2))
    n = 0
    for u, w, a, b in product(vec, repeat=4):
        # 16 times the quadratic coefficient for z -> z+ta, w -> w+tb.
        q = (16 + sq(w)) * sq(a) + sq(u) * sq(b) - 4 * dot(u, a) * dot(w, b)
        assert q >= 0
        assert q > 0 or sq(a) + sq(u) * sq(b) == 0
        n += 1
    print(n, "directions and base points in the quadratic test")
    for j in range(1001):
        r = F(j, 1001)
        assert r * r + (1 - r) ** 2 / 16 < 1
    print("1001 vertical discs of radius one")
    for j in range(-500, 501):
        t = F(j, 37)
        x, y = (1 - t * t) / (1 + t * t), 2 * t / (1 + t * t)
        # For z=x+iy on the circle, -(1-z)^2 = z |1-z|^2.
        d2 = (1 - x) ** 2 + y * y
        assert x * x + y * y == 1
        assert (y * y - (1 - x) ** 2, 2 * y * (1 - x)) == (x * d2, y * d2)
        if d2:
            for v in (F(1, 3), F(1), 1 + d2 / 16):
                p = v * (d2 / 16 + 2 * max(v - 1, 0))
                assert min(1, 16 * p / d2) == min(1, v)
    print("1001 points on the circle and 3000 modulus comparisons")


if __name__ == "__main__":
    main()
