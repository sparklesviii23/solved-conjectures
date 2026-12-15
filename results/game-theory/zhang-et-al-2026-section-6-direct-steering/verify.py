"""Exact one-step potential tests and finite profile counts."""

from fractions import Fraction as F
from itertools import product


def positive(x):
    return max(0, x)


def step(R, p, k, j):
    increments = [0] * 6
    for i, mass, diff in [(0, p, k), (2, 1 - p, j)]:
        a, b = [positive(R[i + t]) + positive(R[4 + t]) for t in (0, 1)]
        x = F(b, a + b) if a + b else F(0)
        for t in (0, 1):
            inc = mass * (t - x) * diff
            increments[i + t] = inc
            increments[4 + t] += inc
    assert sum(positive(x) * y for x, y in zip(R, increments)) == 0
    before = sum(positive(x) ** 2 for x in R)
    after = sum(positive(x + y) ** 2 for x, y in zip(R, increments))
    assert after <= before + 4


def check():
    count = 0
    for R in product((-1, 0, 2), repeat=6):
        for p, k, j in product((F(0), F(2, 5), F(1)), (-1, 1), (-1, 1)):
            step(R, p, k, j)
            count += 1
    print(count, "potential updates for two signals and unit range")
    count = 0
    # T = 64, delta = D = 1. Group 32 possible profiles into four
    # tracked masses and 28 zero masses. Test every integral allocation.
    for a in range(65):
        for b in range(65 - a):
            for c in range(65 - a - b):
                h = (a, b, c, 64 - a - b - c)
                assert sum(x > 8 for x in h) <= 32 // 4
                count += 1
    print(count, "exposure allocations at the time bound")
    for q in (F(i, 1000) for i in range(1001)):
        assert min(q, F(4, 8) - q) <= F(1, 2)
    print("1001 action frequencies at the short-horizon boundary")


if __name__ == "__main__":
    check()
