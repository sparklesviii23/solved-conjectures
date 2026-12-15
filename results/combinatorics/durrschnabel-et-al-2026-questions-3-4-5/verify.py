"""Finite checks for the planar construction. No external packages."""

from itertools import combinations, permutations, product
from random import Random


def piece(b):
    pos = {"a": (0, -2 * b - 2), "x1": (0, 1), "y1": (0, 0)}
    edges = [("a", f"w{b}")]
    r = 1
    for i in range(1, b + 1):
        pos[f"z{i}"] = (0, 2 * i)
        pos[f"w{i}"] = (0, -2 * i)
        edges.extend([(f"x{i}", f"z{i}"), (f"w{i}", f"y{i}")])
        if i > 1:
            r *= 4 * i
            pos[f"x{i}"] = (-2 * r, 1 - 2 * i)
            pos[f"y{i}"] = (2 * r, 2 * i - 1)
            edges.extend(
                [
                    (f"z{i - 1}", f"z{i}"),
                    (f"w{i}", f"w{i - 1}"),
                    (f"x{i}", f"w{i - 1}"),
                    (f"z{i - 1}", f"y{i}"),
                ]
            )
    return pos, edges


def geometry(b):
    pos, edges = piece(b)

    def xcoord(e, y):
        (x1, y1), (x2, y2) = map(pos.get, e)
        return x1 * (y2 - y) + x2 * (y - y1), y2 - y1

    def difference(e, f, y):
        a, b = xcoord(e, y)
        c, d = xcoord(f, y)
        return a * d - b * c

    heights = {e: (pos[e[0]][1], pos[e[1]][1]) for e in edges}
    assert all(lo < hi for lo, hi in heights.values())
    for e, f in combinations(edges, 2):
        l = max(heights[e][0], heights[f][0])
        r = min(heights[e][1], heights[f][1])
        if l > r:
            continue
        dl, dr = difference(e, f, l), difference(e, f, r)
        if set(e) & set(f):
            assert dl * dr == 0 and (l == r or dl != dr)
        else:
            assert dl * dr > 0


def construction(b, h):
    nodes = [u for k in range(h) for u in product(range(1, b + 1), repeat=k)]
    outgoing = {}
    local = {u: [] for u in nodes}
    pos, edges = piece(b)
    ends = {}
    for u in nodes:
        if u:
            ends[u, "a"] = ends[u[:-1], f"y{u[-1]}"]
        for name in pos:
            if name == "a" and u:
                continue
            typ, i = ("x", b + 1) if name == "a" else (name[0], int(name[1:]))
            length = 1
            if name.startswith("x"):
                length = b ** (h - len(u) - 1)
            if typ == "y" and len(u) == h - 1:
                length = h
            chain = [(u, typ, i, k) for k in range(length)]
            local[u].extend(chain)
            for k, v in enumerate(chain):
                outgoing[v] = chain[k + 1 : k + 2]
            ends[u, name] = chain[0], chain[-1]
        for x, y in edges:
            outgoing[ends[u, x][1]].append(ends[u, y][0])
    return local, outgoing


def realizer(b, h, local):
    vertices = [v for u in local for v in local[u]]
    colors = "xyzw"
    for order in permutations(colors):
        yield sorted(vertices, key=lambda v: order.index(v[1]))
    for c in colors:
        yield [
            v
            for t in colors
            for v in (reversed(vertices) if c == t else vertices)
            if v[1] == t
        ]

    def walk(u, rev, post):
        if not post:
            yield from local[u]
        if len(u) + 1 < h:
            for i in sorted(range(1, b + 1), reverse=rev):
                yield from walk(u + (i,), rev, post)
        if post:
            yield from local[u]

    for rev, post in product(range(2), repeat=2):
        yield list(walk((), rev, post))
    for rev in (False, True):
        yield [
            v for u in local for v in sorted(local[u], key=lambda v: v[2], reverse=rev)
        ]

    def mix(u, after):
        for i in range(1, b + 2):
            here = [v for v in local[u] if v[2] == i]
            if not after:
                yield from here
            if i <= b and len(u) + 1 < h:
                yield from mix(u + (i,), after)
            if after:
                yield from here

    for after in (False, True):
        yield list(mix((), after))


def compare(b, h, seen, full):
    local, edges = construction(b, h)
    verts = list(edges)
    index = {x: i for i, x in enumerate(verts)}
    orders = []
    for order in realizer(b, h, local):
        assert len(order) == len(verts) and set(order) == set(verts)
        rank = {x: i for i, x in enumerate(order)}
        orders.append([rank[x] for x in verts])
    assert len(orders) == 36
    reach = {}

    def successors(x):
        if x not in reach:
            val = 0
            for y in edges[x]:
                val |= successors(y) | (1 << index[y])
            reach[x] = val
        return reach[x]

    for x in verts:
        successors(x)
    rng = Random(3363)
    pairs = (
        permutations(range(len(verts)), 2)
        if full
        else (rng.sample(range(len(verts)), 2) for _ in range(50000))
    )
    count = 0
    for i, j in pairs:
        bits = tuple(row[i] < row[j] for row in orders)
        val = (reach[verts[i]] >> j) & 1
        assert seen.setdefault(bits, val) == val
        count += 1
    # Compare one representative of each chain using reachability.
    for s in product(range(1, b + 1), repeat=h):
        y = (s[:-1], "y", s[-1], 0)
        for k in range(h):
            for i in range(1, b + 1):
                x = (s[:k], "x", i, 0)
                assert ((reach[x] >> index[y]) & 1) == (s[k] != i)
                assert not (reach[y] >> index[x]) & 1
    print(f"h={h}, b={b}: {len(verts)} vertices, {count} ordered pairs checked")


def charge():
    # For height two, enumerate all possible active profiles. For a
    # fixed profile the positive part is maximal over all leaf subsets.
    b = 4
    profiles = 0
    for choices in product(range(b + 1), repeat=b + 1):
        excess = sum(
            max(0, (choices[0] == i) + (choices[i] == j) - 1)
            for i in range(1, b + 1)
            for j in range(1, b + 1)
        )
        mass = b * (choices[0] > 0) + sum(x > 0 for x in choices[1:])
        assert b * excess <= 2 * mass
        profiles += 1
    print(f"{profiles} active profiles checked at h=2, b=4")


if __name__ == "__main__":
    for b in range(2, 26):
        geometry(b)
    print("Upward segments and intersections checked for 2 <= b <= 25")
    charge()
    seen = {}
    compare(4, 2, seen, True)
    compare(3, 3, seen, True)
    compare(9, 3, seen, False)
    print(f"{len(seen)} observed Boolean patterns with consistent answers")
