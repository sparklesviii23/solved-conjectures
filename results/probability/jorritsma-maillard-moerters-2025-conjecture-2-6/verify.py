"""Exact comparison of the graph and threshold laws on small inputs."""

from collections import Counter
from itertools import combinations, product
from math import prod
from fractions import Fraction as F


def check(n, seed_count, style):
    vertices = range(n)
    pairs = list(combinations(vertices, 2))
    w = [[0] * n for _ in vertices]
    for i, j in pairs:
        w[i][j] = w[j][i] = [1, 1 + (i + 2 * j) % 2, 1 + (j < n // 2 + 1)][style]
    seeds = set(range(seed_count))
    total = sum(w[i][j] for i, j in pairs)
    graph = Counter()
    for mask in range(1 << len(pairs)):
        edges = [e for k, e in enumerate(pairs) if (mask >> k) & 1]
        seen = seeds.copy()
        for _ in vertices:
            for i, j in edges:
                if i in seen or j in seen:
                    seen.update((i, j))
        graph[frozenset(seen)] += prod(2 ** w[i][j] - 1 for i, j in edges)
    # An exponential threshold at multiples of log 2 has geometric bin masses.
    others = sorted(set(vertices) - seeds)
    caps = {i: sum(w[i]) for i in others}
    thresholds = Counter()
    comparisons = 0
    for levels in product(*(range(1, caps[i] + 2) for i in others)):
        need = dict(zip(others, levels))
        seen = seeds.copy()
        for _ in vertices:
            seen.update([i for i in others if sum(w[i][j] for j in seen) >= need[i]])
        thresholds[frozenset(seen)] += prod(
            2 ** max(0, caps[i] - need[i]) for i in others
        )
        # If every prefix by threshold-to-profile ratio has sufficient
        # incoming weight, all vertices below ratio one must be reached.
        f = {i: (i + 2) % n + 1 for i in others}
        test = seeds.copy()
        for i in sorted(others, key=lambda i: F(need[i], f[i])):
            if need[i] > f[i] or sum(w[i][j] for j in test) < need[i]:
                break
            test.add(i)
        assert test <= seen
        comparisons += 1
    assert sum(graph.values()) == 2**total
    assert sum(thresholds.values()) == 2 ** sum(caps.values())
    assert graph.keys() == thresholds.keys()
    for key in graph:
        assert graph[key] * 2 ** sum(caps.values()) == thresholds[key] * 2**total
    return comparisons


counts = [
    check(n, k, style) for n in range(2, 6) for k in range(1, n) for style in range(3)
]
print(
    len(counts),
    "exact law comparisons for graph exploration and exponential thresholds.",
)
print(sum(counts), "threshold vectors with the activation order check.")
