"""Exact checks for the edge criterion and the cyclic example."""

from itertools import combinations, product
from math import prod
from random import Random


def matching(r, edges):
    # For n=4, return d^r M(1) with d=2. The weights are raw edge counts.
    def rec(vertices):
        if not vertices:
            return 1
        i = vertices[0]
        rest = vertices[1:]
        return 4 * rec(rest) - sum(
            edges[i, j] * rec(tuple(k for k in rest if k != j))
            for j in rest
            if edges[i, j]
        )

    return rec(tuple(range(r)))


def certified(r, pairs, edges):
    # Each a_ij is scaled by d^2 = 4. Use min(p_ij,1).
    a = {pair: min(4, edges[pair]) for pair in pairs}
    sums = [sum(a[pair] for pair in pairs if i in pair) for i in range(r)]
    if not all(s <= 8 for s in sums):
        return False
    if not all(4 * edges[e] <= a[e] * (8 - sums[j] + a[e]) for e in pairs for j in e):
        return False
    m = matching(r, edges)
    assert m > 0 and m * m >= prod(12 - s for s in sums)
    return True


def test_weights():
    r = 4
    pairs = list(combinations(range(r), 2))
    remaining = [8] * r
    edges = {}

    def walk(k):
        if k == len(pairs):
            return int(certified(r, pairs, edges))
        i, j = pairs[k]
        count = 0
        for e in range(min(remaining[i], remaining[j]) + 1):
            edges[i, j] = e
            remaining[i] -= e
            remaining[j] -= e
            count += walk(k + 1)
            remaining[i] += e
            remaining[j] += e
        return count

    return walk(0)


def independent_count(n, r, edges):
    return sum(
        not any(
            (i, j, choice[i], choice[j]) in edges for i, j in combinations(range(r), 2)
        )
        for choice in product(range(n), repeat=r)
    )


def test_graphs():
    n = 4
    rng = Random(397)
    checked = 0
    for r in (3, 4, 5):
        pairs = list(combinations(range(r), 2))
        possible = [
            (i, j, u, v) for i, j in pairs for u, v in product(range(n), repeat=2)
        ]
        for trial in range(400):
            rng.shuffle(possible)
            counts = {e: 0 for e in pairs}
            graph = set()
            deg = [[0] * n for _ in range(r)]
            for i, j, u, v in possible:
                if max(deg[i][u], deg[j][v]) < 2 and rng.randrange(3):
                    graph.add((i, j, u, v))
                    counts[i, j] += 1
                    deg[i][u] += 1
                    deg[j][v] += 1
            it = independent_count(n, r, graph)
            assert it >= 2**r
            if certified(r, pairs, counts):
                assert it >= matching(r, counts)
                checked += 1
    return checked


def cycles():
    for r in range(3, 9):
        edges = set()
        for i in range(r):
            j = (i + 1) % r
            for u, v in product((2, 3), (0, 1)):
                edges.add((i, j, u, v) if i < j else (j, i, v, u))
        assert independent_count(4, r, edges) == 2 * 2**r


if __name__ == "__main__":
    print("Certified edge count patterns on four parts of size four:", test_weights())
    print("Sample graphs passing the specified certificate among 1200:", test_graphs())
    cycles()
    print("Cyclic examples counted directly for n=4 and r=3 through 8.")
