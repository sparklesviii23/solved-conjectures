"""Enumerate the two-terminal forests and replay every vertex deletion."""

from collections import Counter

DATA = {
    8: "0-4 0-7 1-2 1-5 2-3 2-7 3-4 4-5 5-6 6-7",
    16: "0-3 0-5 1-4 1-10 2-5 2-6 2-13 3-10 3-14 4-11 4-15 5-7 6-8 6-9 7-10 7-13 8-13 8-15 9-11 9-14 11-12 12-14 12-15",
    20: "0-6 0-16 1-4 1-11 2-7 2-11 2-15 3-5 3-7 3-15 4-9 4-16 5-6 5-8 6-19 7-13 8-9 8-19 9-14 10-11 10-17 10-18 12-15 12-16 12-18 13-17 13-18 14-17 14-19",
}
RINGS = {
    26: (8, 20),
    30: (16, 16),
    34: (16, 20),
    38: (20, 20),
    45: (16, 16, 16),
    48: (8, 8, 16, 20),
    52: (8, 16, 16, 16),
}


def forest(vertices, edges):
    parent = {v: v for v in vertices}

    def root(v):
        while parent[v] != v:
            v = parent[v]
        return v

    for a, b in edges:
        x, y = root(a), root(b)
        if x == y:
            return False
        parent[x] = y
    return True


def parity_subsets(vertices, edges):
    # A spanning tree, rooted at a remaining terminal.
    root = min(vertices)
    order = [root]
    parent = {root: None}
    tree = set()
    for v in order:
        for a, b in edges:
            if v != a and v != b:
                continue
            u = a + b - v
            if u not in parent:
                order.append(u)
                parent[u] = v
                tree.add((a, b))
    assert set(order) == vertices
    free = sorted(set(edges) - tree)
    for bits in range(1 << len(free)):
        for end_parity in range(2 if 1 in vertices and root == 0 else 1):
            chosen = [edge for i, edge in enumerate(free) if bits >> i & 1]
            deg = Counter(v for e in chosen for v in e)
            for u in reversed(order[1:]):
                parity = end_parity if u == 1 else 1
                if deg[u] % 2 != parity:
                    v = parent[u]
                    chosen.append(tuple(sorted((u, v))))
                    deg[v] += 1
                    deg[u] += 1
            yield chosen, deg


def tables(n, edges):
    counts = []
    witnesses = {}
    for removed in [None] + list(range(n)):
        vertices = set(range(n)) - {removed}
        usable = [e for e in edges if removed not in e]
        counts_here = Counter()
        for chosen, d in parity_subsets(vertices, usable):
            if len(chosen) not in (len(vertices) - 1, len(vertices) - 2):
                continue
            if any(d[t] == 0 for t in (0, 1) if t in vertices):
                continue
            sep = len(chosen) == len(vertices) - 2
            if sep and removed in (0, 1):
                continue
            if not forest(vertices, chosen + ([(0, 1)] if sep else [])):
                continue
            assert all(d[v] in (1, 3) for v in vertices - {0, 1})
            if removed is None:
                assert not sep and d[0] == d[1] == 2
            elif removed in (0, 1):
                assert d[1 - removed] == 2
            else:
                assert {d[0], d[1]} == {1, 2}
            counts_here["S" if sep else "T"] += 1
            witnesses.setdefault(removed, (chosen, sep, d))
        assert removed in witnesses, (n, removed)
        counts.append((counts_here["T"], counts_here["S"]))
    print("Fragment", n, "(trees, separated) for intact, then deletions:", counts)
    return witnesses


def glued(n, sizes, frags, wit):
    k = len(sizes)
    maps = []
    base = k
    for s, i in zip(sizes, range(k)):
        maps.append([i, (i + 1) % k] + list(range(base, base + s - 2)))
        base += s - 2
    assert base == n

    def translate(i, edges):
        return [tuple(sorted((maps[i][x], maps[i][y]))) for x, y in edges]

    graph = [e for i, s in enumerate(sizes) for e in translate(i, frags[s])]
    assert len(set(graph)) == len(graph)
    with open("edges.csv", encoding="ascii") as f:
        assert next(f).strip() == "order,u,v"
        rows = [tuple(map(int, line.split(","))) for line in f]
    assert all(m in RINGS for m, _, _ in rows)
    assert sorted(graph) == [(u, v) for m, u, v in rows if n == m]
    for v in range(n):
        deleted = [mp.index(v) if v in mp else None for mp in maps]
        if v >= k:
            i = next(i for i, t in enumerate(deleted) if t is not None)
            _, sep, d = wit[sizes[i]][deleted[i]]
            if not sep:
                if d[0] == 1:
                    deleted[(i - 1) % k] = 1
                else:
                    deleted[(i + 1) % k] = 0
        tree = [
            e for i, s in enumerate(sizes) for e in translate(i, wit[s][deleted[i]][0])
        ]
        assert len(tree) == n - 2 and set(tree) <= set(graph)
        vertices = set(range(n)) - {v}
        assert forest(vertices, tree)
        deg = Counter(z for e in tree for z in e)
        assert set(deg) == vertices and 2 not in deg.values()
    print("Order", n, "edges", len(graph), "verified deletion trees", n)


def main():
    frags = {}
    wit = {}
    for n, line in DATA.items():
        edges = [tuple(map(int, t.split("-"))) for t in line.split()]
        assert (0, 1) not in edges and len(set(edges)) == len(edges)
        assert all(0 <= a < b < n for a, b in edges)
        d = Counter(v for e in edges for v in e)
        assert d[0] == d[1] == 2 and all(2 <= d[v] <= 3 for v in range(2, n))
        frags[n] = edges
        wit[n] = tables(n, edges)
    for n, sizes in RINGS.items():
        glued(n, sizes, frags, wit)


if __name__ == "__main__":
    main()
