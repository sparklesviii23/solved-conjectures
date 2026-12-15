"""Checks for the 37-vertex graph. Only the standard library is needed."""

from itertools import product, combinations


def build():
    edges = {}

    def add(u, v, a, b):
        assert (u, v) not in edges and (v, u) not in edges
        edges[u, v] = a, b

    add("A", "B", 0, 0)
    add("A", "C", 1, 1)
    add("B", "C", 0, 0)
    add("A", "D", 0, 0)
    for u, w, s, t in [("C", "E", 0, 0), ("B", "F", 1, 1), ("B", "G", 1, 2)]:
        add(u, w, s, 0)
        add(w, "D", 1, t)
    for u in "ABCEFG":
        v = u + "v"
        add(u, v, 2, 0)
        for i in [1, 2]:
            p, q = (u + letter + str(i) for letter in "pq")
            for w in (p, q):
                add(u, w, 2, 0)
                add(v, w, i, 1)
            add(p, q, 2, 2)
    return edges


def can_color(lists, banned):
    if not lists:
        return True
    u = min(lists, key=lambda v: len(lists[v]))
    for a in lists[u]:
        nxt = {v: l for v, l in lists.items() if v != u}
        for (x, y), (s, t) in banned.items():
            if u == x and a == s and y in nxt:
                nxt[y] = nxt[y] - {t}
            elif u == y and a == t and x in nxt:
                nxt[x] = nxt[x] - {s}
        if can_color(nxt, banned):
            return True
    return False


def check_graph():
    edges = build()
    V = {x for e in edges for x in e}
    assert (len(V), len(edges)) == (37, 76)
    order = sorted(
        V,
        key=lambda x: (
            0 if x[-1] in "12" else 1 if x[-1] == "v" else 2 if x in "EFG" else 3,
            x,
        ),
    )
    seen = set()
    for x in order:
        seen.add(x)
        assert sum(x in e and len(set(e) - seen) == 1 for e in edges) <= 3
    assert not can_color({x: {0, 1, 2} for x in V}, edges)
    lists = {x: {x + "-fresh1", x + "-fresh2"} for x in V}
    for x in "AB":
        a, b, c = (x + i for i in "abc")
        lists[x] = {a, "d"}
        lists[x + "p1"] = {a, b}
        lists[x + "v"] = {b, c}
        lists[x + "p2"] = {c, a}
    sep = {}
    for u, v in edges:
        common = lists[u] & lists[v]
        assert len(common) <= 1
        for color in common:
            sep[u, v] = (color, color)
    assert not can_color(lists, sep)
    print("37 vertices, 76 edges, deletion order and both lower bounds verified")


def check_reduction():
    # A,B,C,D use disjoint tokens. Direct bans force equality of tokens.
    # A path ban requires inequality of tokens. A missing ban is allowed.
    domains = [(0, 1), (2, 3), (4, 5), (6, 7, 8)]
    assignments = list(product(*domains))
    edges = [(0, 1), (0, 2), (1, 2), (0, 3), (2, 3), (1, 3), (1, 3)]

    def choices(i, j):
        yield (None, 0)
        for a, b in product(domains[i], domains[j]):
            yield (
                (a, b),
                sum(
                    1 << l for l, x in enumerate(assignments) if x[i] == a and x[j] == b
                ),
            )

    count = bad = 0
    full = (1 << len(assignments)) - 1
    for table in product(*(choices(i, j) for i, j in edges)):
        count += 1
        mask = 0
        for _, m in table:
            mask |= m
        if mask != full:
            continue
        bad += 1
        colors = list(range(9))
        for pair, _ in table[:4]:
            if pair:
                a, b = (colors[x] for x in pair)
                colors = [a if c == b else c for c in colors]
        collision = any(len({colors[t] for t in dom}) < len(dom) for dom in domains)
        equalpath = any(
            pair and colors[pair[0]] == colors[pair[1]] for pair, _ in table[4:]
        )
        assert collision or equalpath
    assert count == 300125 and bad
    print(count, "reduced tables,", bad, "unsatisfiable, none of those adaptable")


if __name__ == "__main__":
    check_graph()
    check_reduction()
