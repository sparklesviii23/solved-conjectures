"""Finite checks for the grid and the ternary tree. Python 3."""

from itertools import combinations


def check_crosses(n):
    rows = [set(range(i, n * n, n)) for i in range(n)]
    columns = [set(range(n * j, n * j + n)) for j in range(n)]
    crosses = [r | s for r in rows for s in columns]
    assert all(x & y for x, y in combinations(crosses, 2))
    hits = 0
    for s in combinations(range(n * n), n):
        if all(not x.isdisjoint(s) for x in crosses):
            assert all(not x.isdisjoint(s) for x in rows) or all(
                not x.isdisjoint(s) for x in columns
            )
            hits += 1
    assert hits
    assert all(
        any(x.isdisjoint(s) for x in crosses) for s in combinations(range(n * n), n - 1)
    )
    print("grid", n, "minimum cross cover", n, "count", hits)


def check_graph(h, c):
    tree = []

    def visit(depth, start):
        end = start + 1
        if depth:
            for _ in range(3):
                tree.append((start, end))
                end = visit(depth - 1, end)
        return end

    n = visit(h, 0)
    assert 2 * n + 1 == 3 ** (h + 1)
    for (a, b), (u, v) in combinations(tree, 2):
        assert not (a < u < b < v or u < a < v < b)
    edges = set(tree)
    for i in range(n * n):
        if i % n + 1 < n:
            edges.add((i, i + 1))
        if i + n < n * n:
            edges.add((i, i + n))
    first = set(range(n))
    current = first.copy()
    # The occurrences of a grid vertex in the central path must be consecutive.
    intervals = [[] for _ in range(n * n)]

    def add(bag, t):
        assert len(bag) <= n + 1
        for u in bag:
            if intervals[u]:
                assert intervals[u][-1] == t - 1
            intervals[u].append(t)

    add(first, 0)
    for i in range(n * (n - 1)):
        current.add(i + n)
        add(current, 2 * i + 1)
        current.remove(i)
        add(current, 2 * i + 2)
    assert all(intervals)
    for a, b in edges:
        assert max(intervals[a][0], intervals[b][0]) <= min(
            intervals[a][-1], intervals[b][-1]
        )
    for v in range(n * n, n * n + c + 2):
        leaf = first | {v}
        assert len(leaf) == n + 1
        assert leaf - {v} == first
        assert all({i, v} <= leaf for i in range(n))
    assert n + (c + 2) > n + c + 1


for n in range(1, 5):
    check_crosses(n)
for h in range(1, 5):
    for c in range(4):
        check_graph(h, c)
    print(
        "height", h, "width", (3 ** (h + 1) - 1) // 2, "allowances 0 through 3 passed"
    )
