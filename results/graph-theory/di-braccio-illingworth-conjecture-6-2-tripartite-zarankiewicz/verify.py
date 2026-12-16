"""Finite checks for the two neighbourhood tests and the dense argument."""

from fractions import Fraction as F
from itertools import product


def exponents(limit):
    pairs = 0
    exact = 0
    for s in range(2, limit + 1):
        split = 1 - F(1, s)
        one = max(F(1, 3), split / 2)
        assert 2 * one >= split and 3 * one >= 1
        for t in range(2, s + 1):
            target = 1 - F(1, t)
            second = 1 - F(2, s) + F(2, s * s)
            surplus = max(target, second)
            assert s * second + (2 - s) * split == 1
            assert s * surplus + (2 - s) * split >= 1
            assert t * surplus + (2 - t) >= 1
            assert (surplus == target) == (s <= 2 * t - 2)
            if s == 2 * t - 1:
                assert s * target + (2 - s) * split < 1
            pairs += 1
            exact += surplus == target
    print("Exponent pairs with 2 <= t <= s <=", limit, ":", pairs)
    print("Pairs in the conjectured range:", exact)
    print("One-vertex exponent checks:", limit - 1)


def signed_differences():
    # A,B,C are cyclic. Row i of block p records the forward edges.
    cases = positive = 0
    n = 2
    for blocks in product(range(1 << (n * n)), repeat=3):

        def edge(p, i, j):
            return (blocks[p % 3] >> (n * i + j)) & 1

        f = [
            [sum(edge(p - 1, j, i) for j in range(n)) for i in range(n)]
            for p in range(3)
        ]
        g = [[sum(edge(p, i, j) for j in range(n)) for i in range(n)] for p in range(3)]
        tau = min(f[p][i] + g[p][i] for p in range(3) for i in range(n)) - n
        positive += tau > 0
        for p in range(3):
            q = (p + 1) % 3
            J = [
                (a, b)
                for a in range(n)
                for b in range(n)
                if edge(p, a, b) and f[p][a] >= f[q][b]
            ]
            diff = 0
            for c in range(n):
                for a, b in J:
                    x = edge(p - 1, c, a)
                    y = edge(q, b, c)
                    diff += x * y - (1 - x) * (1 - y)
            assert diff == sum(f[p][a] + g[q][b] - n for a, b in J)
            assert diff >= tau * len(J)
            cases += 1
        if tau > 0:
            p, b = min(product(range(3), range(n)), key=lambda v: f[v[0]][v[1]])
            a = next(i for i in range(n) if edge(p - 1, i, b))
            assert sum(edge(p, b, c) * edge(p + 1, c, a) for c in range(n)) >= tau
    print("Signed sums on labelled graphs of part size 2:", cases)
    print("Positive-surplus graphs tested at the minimum:", positive)


if __name__ == "__main__":
    exponents(256)
    signed_differences()
