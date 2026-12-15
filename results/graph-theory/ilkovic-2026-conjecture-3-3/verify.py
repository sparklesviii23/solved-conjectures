"""Exact finite parts and local tests for the five-vertex tournament bound."""

from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, product


def score(n):
    q, r = divmod(n, 4)
    return (4 - r) * q * (n - q) ** 2 + r * (q + 1) * (n - q - 1) ** 2


def limit(j, n):
    return j * n - ((3 * j * j + 10) // 11 if 3 * j >= 2 * n else (j * j + 3) // 4)


def bound(n):
    @lru_cache(None)
    def dp(i, d, s):
        if i == n:
            return 0
        j = i + 1
        return max(v * v + dp(j, v, s + v) for v in range(min(limit(j, n) - s, d) + 1))

    return dp(0, n - 1, 0)


def mixed(k, h, m):
    q, r = divmod(k - m, 3)
    parts = [m] + [q] * (3 - r) + [q + 1] * r
    p = sum(x * (k - x) ** 2 for x in parts)
    squares = sum(x * x for x in parts)
    ru = 2 * h * (k * k + 2 * m * (k - m)) + (3 * k + 2 * m) * h * h
    rv = 2 * h * (2 * k * k - 2 * squares + m * m) + (2 * k + 3 * m) * h * h
    return p + score(h) + max(ru, rv) // 2


def local():
    pairs = list(combinations(range(5), 2))

    def orientations(edges):
        for choices in product(range(2), repeat=len(edges)):
            yield {(a, b) if val else (b, a) for (a, b), val in zip(edges, choices)}

    regular = [
        t
        for t in orientations(pairs)
        if all(sum(a == i for a, b in t) == 2 for i in range(5))
    ]
    assert len(regular) == 24
    inside = [(a, b) for a, b in pairs if (a < 2) == (b < 2)]
    for arcs in orientations(inside):
        assert any(arcs <= t for t in regular)
    for sub in combinations(pairs, 2):
        for arcs in orientations(sub):
            assert any(arcs <= t for t in regular)
    for choices in product(range(3), repeat=4):
        arcs = {(i, 4) if j == 1 else (4, i) for i, j in enumerate(choices) if j}
        assert any(arcs <= t for t in regular) == (
            max(choices.count(1), choices.count(2)) <= 2
        )
    print("All local orientation tests passed on 24 regular tournaments.")


def main():
    local()
    c = F(2, 3)

    def integral(k, x):
        return x - k * x * x + k * k * x**3 / 3

    g, h = F(1, 2), F(6, 11)
    assert integral(g, c) + (1 - c) / 9 == F(41, 81)
    assert integral(g, c) + integral(h, 1) - integral(h, c) - c * c / 44 == F(
        5480, 9801
    )
    assert 20**2 * (F(9, 16) - F(5480, 9801)) > F(5, 4)
    assert 98 * F(25, 81) / 24 > F(5, 4)
    vals = [bound(n) for n in range(1, 20)]
    assert vals == [
        0,
        2,
        12,
        31,
        66,
        116,
        185,
        278,
        394,
        544,
        736,
        948,
        1204,
        1514,
        1861,
        2270,
        2722,
        3223,
        3796,
    ]
    assert [n for n, v in enumerate(vals, 1) if v > score(n)] == [6]
    print("Prefix maxima:", *vals)
    excess = []
    for a in combinations_with_replacement(range(6), 6):
        if all(sum(a[-j:]) <= limit(j, 6) for j in range(1, 7)) and sum(
            v * v for v in a
        ) > score(6):
            excess.append(a[::-1])
    assert excess == [(5, 5, 5, 4, 4, 3)]
    print("Only exceptional sequence:", excess[0])
    count = 0
    for n in range(5, 98):
        for k in range(max(4, (5 * n + 8) // 9), n):
            for m in range((k + 3) // 4, k - 2):
                count += 1
                assert mixed(k, n - k, m) <= score(n), (n, k, m)
    print("Four-clique size triples:", count, "violations: 0")


if __name__ == "__main__":
    main()
