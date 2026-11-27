"""Check the path-packing score against Fitch on singleton/doubleton characters."""

from collections import defaultdict
from itertools import combinations

from eight_leaf_boundary import EDGES, TREES, fitch
from four_state_boundary import partitions
from six_leaf_census import trees, topology


def tree_paths(edges, n):
    neighbors = defaultdict(list)
    for a, b in edges:
        neighbors[a].append(b)
        neighbors[b].append(a)
    parent = {0: None}
    depth = {0: 0}
    stack = [0]
    while stack:
        v = stack.pop()
        for w in neighbors[v]:
            if w not in parent:
                parent[w], depth[w] = v, depth[v] + 1
                stack.append(w)

    def ancestors(v):
        chain = []
        while v is not None:
            chain.append(v)
            v = parent[v]
        return chain

    paths = {}
    for a, b in combinations(range(n), 2):
        left, right = ancestors(a), ancestors(b)
        top = next(v for v in left if v in right)
        vertices = set(left[:left.index(top)] + right[:right.index(top)] + [top])
        paths[a, b] = depth[top], top, vertices
    return paths


def packing(paths):
    chosen = []
    hits = set()
    for _, top, vertices in sorted(paths, key=lambda item: -item[0]):
        if vertices.isdisjoint(hits):
            assert all(vertices.isdisjoint(old) for old in chosen)
            chosen.append(vertices)
            hits.add(top)
    assert all(vertices & hits for _, _, vertices in paths)
    return len(chosen)


def check(edges, tree, chars):
    paths = tree_paths(edges, len(chars[0]))
    for c in chars:
        family = [paths[a, b] for a, b in paths if c[a] == c[b]]
        assert fitch(c, tree)[1] == len(c) - 1 - packing(family)


def characters(n):
    return [c for c, r in partitions(n, n) if all(c.count(i) <= 2 for i in range(r))]


if __name__ == "__main__":
    six, eight = characters(6), characters(8)
    for edges in trees():
        check(edges, topology(edges), six)
    for edges, tree in zip(EDGES, TREES):
        check(edges, tree, eight)
    values = []
    for edges in EDGES:
        paths = tree_paths(edges, 8)
        family = [paths[a, a+1] for a in range(0, 8, 2)]
        values.append((packing(family), sorted(set.intersection(*(p[2] for p in family)))))
    assert [p for p, _ in values] == [4, 1]
    print("six-taxon checks", 105 * len(six), "eight-taxon checks", 2 * len(eight))
    print("eight-taxon witness (packing, common vertices)", values)
