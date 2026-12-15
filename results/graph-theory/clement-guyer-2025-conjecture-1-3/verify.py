"""Check the directed graph certificate without graph libraries."""

import csv
from itertools import combinations


def fib(i):
    a, b = 0, 1
    for _ in range(i):
        a, b = b, a + b
    return a


def check():
    with open("edges.csv", newline="") as src:
        edges = [(int(row["tail"]), int(row["head"])) for row in csv.DictReader(src)]
    n = 182
    assert len(edges) == len(set(edges)) == 273
    adj = [[] for _ in range(n + 1)]
    count = [0] * (n + 1)
    count[1] = 1
    for j, (u, v) in enumerate(edges):
        assert 1 <= u < v <= n
        adj[u].append((v, j))
        adj[v].append((u, j))
    assert all(len(a) == 3 for a in adj[1:])
    for u, v in sorted(edges):
        count[v] += count[u]
    cycle = {(i, i + 1) for i in range(1, n)} | {(1, n)}
    assert cycle <= set(edges)
    matching = sorted(set(edges) - cycle)
    assert sorted(x for e in matching for x in e) == list(range(1, n + 1))
    print("182 vertices, 273 forward edges, cubic, unique source 1 and sink 182")
    # Two colors in the crossing graph give an inside/outside drawing.
    H = {e: set() for e in matching}
    for e, f in combinations(matching, 2):
        a, b = e
        c, d = f
        if a < c < b < d:
            H[e].add(f)
            H[f].add(e)
    colors = {matching[0]: 0}
    stack = [matching[0]]
    while stack:
        e = stack.pop()
        for f in H[e]:
            if f not in colors:
                colors[f] = 1 - colors[e]
                stack.append(f)
            assert colors[f] != colors[e]
    assert len(colors) == 91 and sum(map(len, H.values())) == 180
    print("The 91 chords have a bipartite crossing tree with 90 edges.")
    tested = 0
    for i, j in combinations(range(len(edges)), 2):
        seen = [False] * (n + 1)
        seen[1] = True
        todo = [1]
        while todo:
            u = todo.pop()
            for v, h in adj[u]:
                if h != i and h != j and not seen[v]:
                    seen[v] = True
                    todo.append(v)
        assert all(seen[1:])
        tested += 1
    print(tested, "pairs of edge deletions all leave a connected graph")
    predicted = 1 + 9**10 + (21 * 81**10 - 1) // 20
    assert predicted == count[n] > fib(n // 2 + 2) + 1
    print("Source-to-sink path count", count[n])
    print("Proposed upper bound", fib(n // 2 + 2) + 1)
    print("Excess", count[n] - fib(n // 2 + 2) - 1)


if __name__ == "__main__":
    check()
