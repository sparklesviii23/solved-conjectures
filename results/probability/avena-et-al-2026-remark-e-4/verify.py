"""Enumerate small matchings and their switches with exact integer counts."""

from collections import Counter
from itertools import combinations
from math import prod, lcm


def matchings(ends):
    if not ends:
        yield ()
        return
    for i in range(1, len(ends)):
        for more in matchings(ends[1:i] + ends[i + 1 :]):
            yield ((ends[0], ends[i]),) + more


def partition(edges, n):
    part = [{i} for i in range(n)]
    for a, b in edges:
        c = part[a // 2] | part[b // 2]
        for j in c:
            part[j] = c
    return set(map(frozenset, part))


def key(edges):
    return tuple(sorted(tuple(sorted(e)) for e in edges))


total = 0
transitions = 0
for n in range(2, 6):
    ms = list(matchings(tuple(range(2 * n))))
    assert len(ms) == prod(range(1, 2 * n, 2))
    total += len(ms)
    hist = Counter()
    incoming = Counter()
    scale = lcm(*range(1, n + 1))
    for edges in ms:
        old = partition(edges, n)
        hist[len(next(c for c in old if 0 in c))] += 1
        for i, j in combinations(range(n), 2):
            a, b = edges[i]
            c, d = edges[j]
            A = next(x for x in old if a // 2 in x)
            B = next(x for x in old if c // 2 in x)
            rest = tuple(e for pos, e in enumerate(edges) if pos not in (i, j))
            for pairs in (((a, c), (b, d)), ((a, d), (b, c))):
                transitions += 1
                new = rest + pairs
                incoming[key(new)] += 1
                changed = partition(new, n)
                if A != B:
                    assert changed == (old - {A, B}) | {A | B}
                else:
                    assert all(any(c <= x for x in old) for c in changed)
                # With one start at every vertex, the aggregate density is constant.
                for cell in changed:
                    assert (
                        sum(len(c) * len(c & cell) * (scale // len(c)) for c in old)
                        == len(cell) * scale
                    )
    assert incoming == Counter({e: n * (n - 1) for e in ms})
    assert all(n * hist[k] <= len(ms) for k in range(1, n // 2 + 1))
    assert hist[1] * (2 * n - 1) == len(ms)
print(total, "matchings checked for n = 2 through 5.")
print(
    transitions, "switches checked for stationarity, cycle changes and mass averaging."
)
