"""Independent power-sum checks for unicyclic graphs. Python standard library."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, combinations_with_replacement, product
from math import prod


def expansion(edges):
    n = len(edges)
    out = Counter()
    for mask in range(1 << n):
        blocks = list(range(n))
        for i, (a, b) in enumerate(edges):
            if (mask >> i) & 1:
                x, y = blocks[a], blocks[b]
                blocks = [x if j == y else j for j in blocks]
        key = tuple(sorted(Counter(blocks).values()))
        out[key] += (-1) ** mask.bit_count()
    return out


def check(c, parents):
    n = c + len(parents)
    edges = [(i, (i + 1) % c) for i in range(c)] + [
        (x, i) for i, x in enumerate(parents, c)
    ]
    d = Counter(v for e in edges for v in e)
    X = expansion(edges)
    assert abs(X[(n,)]) == c - 1
    for q in (3, 5):
        t = Fraction(q, q - 1)
        H = 1 - (1 - t) ** (c - 1)
        for k in (1, 2):
            raw = sum(
                s
                * (p.count(1) if k == 1 else p.count(1) * (p.count(1) - 1) // 2)
                * q ** (len(p) - k)
                for p, s in X.items()
                if p.count(1) >= k
            )
            if k == 2:
                edge = -sum(s * p.count(2) * q ** (len(p) - 1) for p, s in X.items())
                raw += (t - 1) * edge
            computed = raw * t**n / q ** (n - k)
            expected = sum(
                (H if min(S) >= c else 1) * t ** sum(d[v] for v in S)
                for S in combinations(range(n), k)
            )
            assert computed == expected
    if c == 3:
        for z in (-2, 1, 3):
            values = [z] * n
            for i in range(n - 1, c - 1, -1):
                values[parents[i - c]] *= 2 + values[i]
            marked = sum(
                s * 2 ** (len(p) - 1) * sum((-1) ** (k - 1) * z**k for k in p)
                for p, s in X.items()
            )
            assert marked == 2 * (prod(1 + w for w in values[:3]) - 1)


def check_splits():
    seen = {}
    for m in combinations_with_replacement(range(1, 81), 3):
        n = sum(m)
        if n % 2 == 0:
            continue
        residues = Counter(min(s, n - s) for s in m)
        key = n, tuple(sorted(i for i, v in residues.items() if v % 2))
        assert seen.setdefault(key, m) == m
    return len(seen)


if __name__ == "__main__":
    count = 0
    for n in range(3, 8):
        for c in range(3, n + 1):
            for parents in product(*(range(i) for i in range(c, n))):
                check(c, parents)
                count += 1
    print("Graph presentations checked from the edge expansion:", count)
    print("Odd-order size triples with distinct split records:", check_splits())
