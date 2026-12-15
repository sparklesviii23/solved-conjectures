"""Finite tests of the two parts of the reconstruction proof."""

from itertools import product, combinations, combinations_with_replacement
from collections import Counter
from math import gcd


def check_components(n, edges):
    def le(x, y):
        return x == y or (x, y) in edges

    def components(xs, order):
        left = set(xs)
        while left:
            queue = [left.pop()]
            for x in queue:
                nxt = [y for y in left if order(x, y) or order(y, x)]
                left.difference_update(nxt)
                queue.extend(nxt)
            yield queue

    def height(xs, order):
        ranks = {}
        for x in sorted(xs):
            ranks[x] = max((v + 1 for y, v in ranks.items() if order(y, x)), default=0)
        return max(ranks.values())

    parts = list(components(range(n), le))
    hs = [height(c, le) for c in parts]
    maps = [
        f for f in product(range(n), repeat=n) if all(le(f[x], f[y]) for x, y in edges)
    ]

    def point(f, g):
        return all(le(a, b) for a, b in zip(f, g))

    found = Counter()
    for c in components(maps, point):
        h = height(c, point)
        assert h <= n * max(hs)
        if h == n * max(hs):
            choices = {
                tuple(
                    next(i for i, t in enumerate(parts) if f[s[0]] in t) for s in parts
                )
                for f in c
            }
            assert len(choices) == 1
            found.update(choices)
    indices = [i for i, h in enumerate(hs) if h == max(hs)]
    assert found == Counter(product(indices, repeat=len(parts)))


total = 0
for n in range(1, 5):
    pairs = list(combinations(range(n), 2))
    for bits in product([False, True], repeat=len(pairs)):
        edges = {p for p, t in zip(pairs, bits) if t}
        if all((a, c) in edges for a, b in edges for u, c in edges if b == u):
            check_components(n, edges)
            total += 1
print(
    f"Maximum-height assignment test passed on {total} orders in linear extension order."
)

# Six irreducibles: 2, 3, 4, a fork, its dual, and 2^(2 x 2).
# Monomials are sorted tuples of their factor indices.
weights = [1, 2, 3, 1, 1, 4]
exponents = [(), (0,), (1,), (), (), (0, 0)]


def height(x):
    return sum(weights[i] for i in x)


def key(p):
    mx = max(map(height, p))
    if not mx:
        return ("antichain", len(p) ** len(p))
    top = [x for x in p if height(x) == mx]
    terms = Counter(tuple(sorted(y + exponents[i])) for x in top for i in x for y in p)
    divisor = gcd(len(top), *terms.values())
    return (
        len(top) // divisor,
        tuple(sorted((k, v // divisor) for k, v in terms.items())),
    )


monomials = [
    m for r in range(3) for m in combinations_with_replacement(range(len(weights)), r)
]
seen = set()
for k in range(1, 5):
    for p in combinations_with_replacement(monomials, k):
        v = key(p)
        assert v not in seen
        seen.add(v)
print(
    f"{len(seen)} component multisets gave distinct invariant values, with the separate antichain rule."
)
