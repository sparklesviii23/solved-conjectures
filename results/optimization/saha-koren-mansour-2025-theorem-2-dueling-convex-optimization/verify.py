"""Exact checks of the scale and polytope steps, independent of sampling."""

from fractions import Fraction as Q
from itertools import product

tested = 0
for slopes in product(range(1, 8), repeat=3):
    a, b, c = sorted(slopes)
    for p in (1, 2, 3, 7):
        B = Q(a, 16)
        tail = Q(c, 128)
        middle = Q(b, 128)
        rad = (B / 2) ** p / 64
        for e1, e2 in product((-rad, rad), repeat=2):
            if tail**p + e1 > B**p + e2 + (B / 2) ** p / 4:
                assert 4 * tail > 4 * B
            else:
                assert B / 8 <= middle <= 2 * B
            tested += 1
# Include both branches with changes of slope larger than a factor of eight.
for ratio in (Q(1, 2), 1, Q(5, 4), 2, 8, 64):
    for p in range(1, 7):
        obs = ratio**p - 1
        for error in (-Q(1, 32), Q(1, 32)):
            if obs + error > Q(1, 4):
                assert ratio > 1
            else:
                assert ratio <= 2
            tested += 1
print(tested, "segment decisions with extreme estimation errors")
count = 0
for d in range(1, 6):
    h = Q(1, 8 * (d + 1))
    A = 64 * (1 + 1 / h)
    lam = 1 / (512 * A)
    r = Q(1, d * (d + 1))
    z = Q(1, d + 1)
    mesh = lam * r
    for x in product((Q(-2, 3), Q(1, 5), Q(5, 4)), repeat=d):
        centers = []
        for a in (lam, 2 * lam):
            center = [(1 - a) * v + a * z for v in x]
            centers.append(center)
            bottom = [v // mesh for v in center]
            for bits in product((0, 1), repeat=d):
                y = [
                    ((i + j) * mesh - (1 - a) * v) / a
                    for i, j, v in zip(bottom, bits, x)
                ]
                assert min(y) >= 0 and sum(y) <= 1
                assert (1 - a) / 128 + a * A < Q(1, 64)
                count += 1
        assert tuple(2 * t - u for t, u in zip(*centers)) == x
print(count, "grid corners in shifted simplices in dimensions one to five")
for p in range(1, 9):
    for k in range(20):
        N = 2**20
        assert sum((2 * N) // (2**j) for j in range(k + 1)) < 4 * N
        assert Q(3, 4) * 2 ** (k * p) > 8 * Q(2 ** (k * p), 64)
        assert 1 + k <= 2**k
print("160 separation and geometric budget checks")
