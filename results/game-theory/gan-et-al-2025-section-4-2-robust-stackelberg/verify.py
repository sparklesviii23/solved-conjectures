"""Rational checks of strict eligibility and the two gap constructions."""

from fractions import Fraction as F
from itertools import product, combinations


def check_rows():
    count = 0
    # Check a specific code for each small block size.
    for k in range(1, 5):
        r = 16 * k
        # A length-16 Walsh code repeated k times (enough words for k<=4).
        words = [
            tuple((a & j).bit_count() % 2 for j in range(16)) * k for a in range(2**k)
        ]
        for a, b in combinations(words, 2):
            disagree = sum(x != y for x, y in zip(a, b))
            assert disagree >= 4 * k
            assert F(disagree, 2 * r) >= F(1, 8)
            count += 1
        assert 3 ** (4 * k) * 4 ** (16 * k) < 2 ** (15 * k) * 3 ** (16 * k)
    print(count, "distinct row pairs")


def check_cutoff():
    count = 0
    for delta in (F(1, 20), F(1, 2), F(19, 20)):
        c = min(delta, 1 - delta) / 2
        for g in [F(i, 100) for i in range(-100, 101)]:
            f = 1 - delta + c * g
            assert 0 <= f <= 1
            assert (f > 1 - delta) == (g > 0)
            count += 1
    print(count, "strict response comparisons")
    count = 0
    for k in range(1, 51):
        theta = F(1, 1000 * k * 2**k)
        assert F(1, 8) - 4 * k * theta > F(1, 10)
        assert F(1, 6 * k) - (1 + 2**k) * theta > theta
        for bad in range(4):
            g = (F(bad, 2 * k) - F(1, k)) / 3
            assert (g > theta) == (bad == 3)
            count += 1
    print(count, "clause tests including the equality case")


def check_endpoint():
    # One row and two columns containing (x,x,x) and (not x,not x,not x).
    # All mass allocations on a denominator-12 grid.
    count = 0
    best = 0
    for a, b, c in product(range(13), repeat=3):
        if a + b + c > 12:
            continue
        a, b, c, d = [F(i, 12) for i in (a, b, c, 12 - a - b - c)]
        p = (a + b, c, d)
        v = min(
            (1 + sum((x - F(1, 3)) * t for x, t in zip(p, bits))) / 2
            for bits in product(range(2), repeat=3)
        )
        assert v == (1 - sum(abs(x - F(1, 3)) for x in p) / 2) / 2
        if a:
            v = min(v, (1 - c) / 2)
        if b:
            v = min(v, (1 - d) / 2)
        assert v < F(1, 2)
        best = max(best, v)
        count += 1
    print(
        count, "unit-tolerance mixtures on an inconsistent example, grid optimum", best
    )


if __name__ == "__main__":
    check_rows()
    check_cutoff()
    check_endpoint()
