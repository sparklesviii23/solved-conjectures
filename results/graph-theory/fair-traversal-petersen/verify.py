#!/usr/bin/env python3
"""Standard-library-only replay of the expanded Petersen certificate."""
from collections import Counter
from itertools import combinations
from json import loads
from math import gcd
from pathlib import Path

LABELS = tuple(map(frozenset, combinations(range(5), 2)))
INDEX = {pair: j for j, pair in enumerate(LABELS)}
VERTICES = {(i, j) for i in range(10) for j in range(10)
            if not LABELS[i] & LABELS[j]}


def edge(a, b):
    return tuple(sorted((a, b)))


def adjacent(a, b):
    return a != b and (a[0] == b[0] or a == b[::-1])


def act(path, perm):
    ind = [INDEX[frozenset(perm[i] for i in pair)] for pair in LABELS]
    return tuple((ind[a], ind[b]) for a, b in path)


def main():
    cert = loads(Path(__file__).with_name("certificate.json").read_text())
    edges = {edge(a, b) for a, b in combinations(sorted(VERTICES), 2) if adjacent(a, b)}
    assert len(VERTICES) == 30 and len(edges) == 45
    all_paths = set()
    counts = Counter()
    endpoints = Counter()
    for name, crossings in (("P9", 9), ("P10", 10)):
        path = tuple(tuple(map(int, x)) for x in cert[name].split())
        assert sum(a[0] != b[0] for a, b in zip(path, path[1:])) == crossings
        for seed in cert[name + "_permutations"]:
            p = tuple(map(int, seed))
            assert sorted(p) == list(range(5))
            for k in range(5):
                q = act(path, tuple((x+k) % 5 for x in p))
                assert len(q) == 30 and set(q) == VERTICES
                assert all(adjacent(a, b) for a, b in zip(q, q[1:]))
                unoriented = min(q, q[::-1])
                assert unoriented not in all_paths
                all_paths.add(unoriented)
                counts.update(edge(a, b) for a, b in zip(q, q[1:]))
                endpoints.update((q[0], q[-1]))
    assert len(all_paths) == 45
    assert counts == Counter({e: 29 for e in edges})
    assert endpoints == Counter({v: 3 for v in VERTICES})
    assert gcd(29, 45) == 1
    print("30 vertices; 45 edges; 45 distinct Hamiltonian paths up to reversal.")
    print("All 45 edges occur 29 times; every vertex is an endpoint 3 times.")
    print("Optimal: 45 divides the size of any nonempty fair collection.")


if __name__ == "__main__":
    main()
