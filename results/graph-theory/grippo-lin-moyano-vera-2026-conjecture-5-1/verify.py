"""Exact finite comparisons for the perfect edge domination bound."""

from itertools import combinations, product
from functools import lru_cache


@lru_cache(None)
def c(n):
    return [3, 1, 1][n] if n < 3 else c(n - 1) + c(n - 3)


@lru_cache(None)
def p(n):
    return 1 if n <= 0 else p(n - 1) + p(n - 3)


@lru_cache(None)
def best(n):
    if n == 0:
        return 1
    return max(i * best(n - i) for i in range(1, min(3, n) + 1))


def square(n):
    return 2 + max(n, n * n // 4)


def matrix(n):
    b = best(n)
    return ((b, 1, 0), (0, 0, b), (1, n, 0))


def mult(a, b):
    return tuple(
        tuple(sum(x * y for x, y in zip(row, col)) for col in zip(*b)) for row in a
    )


@lru_cache(None)
def power(m):
    if m == 0:
        return ((1, 0, 0), (0, 1, 0), (0, 0, 1))
    return mult(power(m - 1), matrix(0))


def finite():
    for a, b in product(range(3), repeat=2):
        assert p(a) * p(b) <= p(a + b + 1)
    for n in range(1, 80):
        assert n <= best(n) < p(n) and n <= p(n - 1)
        if n >= 4:
            for fun in [best, square]:
                assert fun(n) <= fun(n - 1) + fun(n - 3)
    for s, t in product(range(4), repeat=2):
        assert 2 * best(s) + 2 <= c(s + 3)
        assert best(s) * best(t) + best(s) * square(t) + best(t) * square(s) <= c(
            s + t + 4
        )
    print("Scalar base cases and triangle and square comparisons passed.")
    for k in (5, 6):
        worst = -(10**9)
        for labels in product(range(4), repeat=k):
            a = power(0)
            for s in labels:
                a = mult(a, matrix(s))
            b = power(k + sum(labels))
            if k == 5:
                d = sum(a[i][i] - b[i][i] for i in range(3))
            else:
                d = max(a[i][j] - b[i][j] for i, j in product(range(3), repeat=2))
            worst = max(worst, d)
        assert worst == 0
        print("Factors:", k, "products:", 4**k, "maximum difference:", worst)


def direct(edges):
    masks = [sum(1 << j for j, f in enumerate(edges) if set(e) & set(f)) for e in edges]
    return sum(
        all(
            sel >> i & 1 or (sel & mask).bit_count() == 1
            for i, mask in enumerate(masks)
        )
        for sel in range(1 << len(edges))
    )


def graphs(n):
    pairs = list(combinations(range(n), 2))
    total = maximum = 0
    for bitset in range(1 << len(pairs)):
        edges = [e for i, e in enumerate(pairs) if bitset >> i & 1]
        if len(edges) < n - 1:
            continue
        adj = [0] * n
        for a, b in edges:
            adj[a] |= 1 << b
            adj[b] |= 1 << a
        seen = 1
        for _ in range(n):
            for i in range(n):
                if seen >> i & 1:
                    seen |= adj[i]
        if seen + 1 != 1 << n:
            continue
        total += 1
        val = sum(
            all(
                not (row & w) or (not (w >> i & 1) and (row & ~w).bit_count() == 1)
                for i, row in enumerate(adj)
            )
            for w in range(1 << n)
        )
        if n <= 5:
            assert val == direct(edges)
        maximum = max(maximum, val)
    assert maximum == c(n)
    print("Order:", n, "connected labelled graphs:", total, "maximum:", maximum)
    return total


if __name__ == "__main__":
    finite()
    assert [graphs(n) for n in range(3, 7)] == [4, 38, 728, 26704]
