"""Evaluate three-label expressions, then run the top-down coloring algorithm."""

from collections import Counter
from random import Random


class Node:
    def __init__(self, groups, children=(), join=None):
        self.groups = groups
        self.children = children
        self.join = join


def expression(n, seed):
    rng = Random(seed)
    adj = [set() for _ in range(n)]

    def build(start, end):
        if end - start == 1:
            return Node({rng.randrange(3): frozenset([start])})
        mid = rng.randrange(start + 1, end)
        left = build(start, mid)
        right = build(mid, end)
        a, b = left.groups, right.groups
        node = Node(
            {
                i: a.get(i, frozenset()) | b.get(i, frozenset())
                for i in a.keys() | b.keys()
            },
            (left, right),
        )
        for _ in range(rng.randrange(1, 6)):
            i, j = rng.sample(range(3), 2)
            if i not in node.groups:
                continue
            groups = dict(node.groups)
            if rng.randrange(3) == 0 or j not in groups:
                groups[j] = groups.pop(i) | groups.get(j, frozenset())
                node = Node(groups, (node,))
            else:
                for v in groups[i]:
                    adj[v].update(groups[j])
                for v in groups[j]:
                    adj[v].update(groups[i])
                node = Node(groups, (node,), (i, j))
        return node

    return build(0, n), adj


def color(root, adj, p):
    deepest = {}
    at = {}
    palette = set(range(p))

    def prepare(node, depth):
        for X in node.groups.values():
            if len(X) > p:
                for x in X:
                    deepest[x] = depth
                    at[x] = X
        for child in node.children:
            prepare(child, depth + 1)

    prepare(root, 0)
    assigned = {}
    source = {}
    histories = {}

    def visit(node, ancestor):
        groups = node.groups
        H = {i: set(ancestor[min(X)]) for i, X in groups.items()}
        for X in groups.values():
            colors = [assigned[x] for x in X if x in assigned]
            assert len(colors) == len(set(colors))
            if len(X) <= p:
                for x in X:
                    if x in assigned:
                        assert all(
                            len(J) <= p or J.isdisjoint(source[x])
                            for J in groups.values()
                        )
        if node.join:
            i, j = node.join
            for a, b in [(i, j), (j, i)]:
                X = groups[a]
                used = {assigned[x] for x in X if x in assigned}
                eligible = at[max(sorted(X), key=deepest.get)] if len(X) > p else X
                assert eligible <= X
                missing = palette - used - H[b]
                for x, c in zip(sorted(eligible - assigned.keys()), sorted(missing)):
                    assigned[x] = c
                    source[x] = X
                    used.add(c)
                H[b].update(used)
                if H[b] != palette:
                    assert X <= assigned.keys()
        current = {x: H[i] for i, X in groups.items() for x in X}
        if not node.children:
            histories.update(current)
        for child in node.children:
            visit(child, current)

    visit(root, {x: set() for x in range(len(adj))})
    high = 0
    for v, N in enumerate(adj):
        counts = Counter(assigned.get(w, 0) for w in N)
        assert histories[v] <= counts.keys()
        if histories[v] != palette:
            assert histories[v] == counts.keys()
            assert max(counts.values(), default=0) <= 10 * p + 4
        if len(N) > (p - 1) * (10 * p + 4):
            high += 1
            assert counts.keys() == palette
    return high


if __name__ == "__main__":
    for n in [30, 90, 240]:
        totals = [0] * 4
        for seed in range(10):
            root, adj = expression(n, seed)
            for i, p in enumerate([2, 3, 4, 5]):
                totals[i] += color(root, adj, p)
        print(
            f"n={n}, 10 expressions, counts above the degree threshold for 2 to 5 colors: {totals}"
        )
