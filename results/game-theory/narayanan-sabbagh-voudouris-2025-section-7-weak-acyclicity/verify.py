"""Exhaust all jumps in the three recurrent patterns and a fourth equilibrium."""

from collections import Counter, defaultdict
from fractions import Fraction

adj = defaultdict(set)


def edge(u, v):
    assert u != v and u not in adj[v]
    adj[u].add(v)
    adj[v].add(u)


edge("x", "y")
base = {}
for v, b, r in [("x", 1, 1), ("y", 5, 6), ("z", 2, 3)]:
    for color, n in [("B", b), ("R", r)]:
        for i in range(n):
            key = v + color + str(i)
            edge(v, key)
            base[key] = color
edge("xB0", "zR0")
for u, c in list(base.items()):
    if len(adj[u]) == 1:
        edge(u, u + "L")
        base[u + "L"] = "B" if c == "R" else "R"
depth = {"x": 0}
q = ["x"]
for u in q:
    for v in adj[u]:
        if v not in depth:
            q.append(v)
            depth[v] = depth[u] + 1
assert len(depth) == len(adj) == 37 and sum(map(len, adj.values())) == 72
assert [list(depth.values()).count(i) for i in range(6)] == [1, 3, 13, 12, 4, 4]


def utility(colors, u):
    others = adj[u] & colors.keys()
    return Fraction(sum(colors[u] != colors[w] for w in others), len(others) or 1)


def moves(colors):
    assert Counter(colors.values()) == {"R": 19, "B": 17}
    (vacancy,) = adj.keys() - colors.keys()
    result = []
    for u in colors:
        changed = colors.copy()
        changed[vacancy] = changed.pop(u)
        if utility(changed, vacancy) > utility(colors, u):
            result.append(u)
    return result


for hole, source in zip("zxy", "xyz"):
    colors = base | {v: "R" for v in "xyz" if v != hole}
    assert moves(colors) == [source]
    print("vacancy", hole, "sole improving source", source)
eq = {v: "R" if i % 2 else "B" for v, i in depth.items() if v != "xR0L"}
assert not moves(eq) and all(utility(eq, v) == 1 for v in eq)
print(
    "37 vertices, 36 edges, 144 jumps checked, all 36 equilibrium utilities equal one"
)
