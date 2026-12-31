"""Independent integer geometry checks on the construction and terminal records."""
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path
import re

base = Path(__file__).resolve().parent


def require(test, text):
    if not test:
        raise ValueError(text)


def det(p, q, r):
    return (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])


def intersects(s, t):
    a, b = s
    c, d = t
    if any(max(a[i], b[i]) < min(c[i], d[i]) or max(c[i], d[i]) < min(a[i], b[i])
           for i in range(2)):
        return False
    return det(a, b, c)*det(a, b, d) <= 0 and det(c, d, a)*det(c, d, b) <= 0


def geometry(edges, count):
    require(len(edges) == count, "Wrong move count")
    g = defaultdict(set)
    for a, b in edges:
        require(all(0 <= z < 15 for z in a + b), "Out of bounds")
        require(sum((x-y)**2 for x, y in zip(a, b)) == 5, "Illegal move")
        require(b not in g[a], "Duplicate move")
        g[a].add(b)
        g[b].add(a)
    require(Counter(map(len, g.values())) == {1: 2, 2: count-1}, "Wrong degrees")
    checked = 0
    for s, t in combinations(edges, 2):
        if set(s).isdisjoint(t):
            require(not intersects(s, t), "Intersection")
            checked += 1
    sizes = []
    unseen = set(g)
    while unseen:
        stack = [unseen.pop()]
        total = 0
        while stack:
            p = stack.pop()
            total += len(g[p])
            for q in g[p] & unseen:
                stack.append(q)
                unseen.remove(q)
        sizes.append(total//2)
    return sorted(sizes), checked


# A cell has coordinates 0..2 in each direction. Enumerate the rays
# geometrically, then determine the compatible subsets by intersection.
corners = [(0, 0), (2, 0), (2, 2), (0, 2)]
sides = [(0, 1), (2, 1), (1, 2), (1, 0)]
rays = [(v, m) for v in corners for m in sides if 5 == sum((a-b)**2 for a, b in zip(v, m))]


def local_table():
    legal = {}
    for mask in range(256):
        cell = [ray for j, ray in enumerate(rays) if mask & (1 << j)]
        if any(s[0] != t[0] and intersects(s, t) for s, t in combinations(cell, 2)):
            continue
        row = [sum(p == v for p, _ in cell) for v in corners]
        for m in sides:
            row.append(sum(1 + p[m.index(1)]//2 for p, q in cell if q == m))
        legal[tuple(row)] = cell
    require(len(legal) == 17, "Cell count")
    source = (base/'search.cpp').read_text().split('Cell tiles[17] =', 1)[1].split(';', 1)[0]
    rows = [tuple(map(int, re.findall(r'\d+', s))) or (0,)*8
            for s in re.findall(r'\{([^{}]*)\}', source)]
    require(len(rows) == 17 and set(rows) == set(legal), "Incomplete tile table")
    return dict(zip("ABCDEFGHIJKLMNOPQ", (legal[row] for row in rows)))


def unpack(labels, table):
    require(len(labels) == 4 and all(len(w) == 49 for w in labels), "Bad assembly")
    middle = defaultdict(list)
    for part, word in zip("ABDC", labels):
        for i, symbol in enumerate(word):
            def global_point(v):
                x, y = 2*(i % 7)+v[0], 2*(i//7)+v[1]
                return {'A': (x, y), 'B': (x, 28-y), 'D': (28-y, x), 'C': (28-x, 28-y)}[part]
            for a, b in table[symbol]:
                middle[global_point(b)].append(global_point(a))
    edges = []
    for m, ends in middle.items():
        require(len(ends) == 2, "Unpaired half-move")
        a, b = ends
        require(all(a[j]+b[j] == 2*m[j] for j in (0, 1)), "Bent move")
        edges.append(((a[0]//2, a[1]//2), (b[0]//2, b[1]//2)))
    return edges


def main():
    path = [tuple(map(int, l.split())) for l in (base/'path.txt').read_text().splitlines()]
    require(len(path) == len(set(path)) == 159 and all(len(p) == 2 for p in path), "Path")
    sizes, pairs = geometry(list(zip(path, path[1:])), 158)
    require(sizes == [158] and pairs == 12246, "Witness")
    print("Merson path verified. 159 distinct points, 158 moves, 12246 disjoint pairs.")
    table = local_table()
    print("All 256 ray subsets checked. Exactly 17 admissible cell types.")
    counts = Counter()
    for line in (base/'terminal.txt').read_text().splitlines():
        target, *words = line.split()
        n = int(target)
        components, _ = geometry(unpack(words, table), n)
        require((len(components) == 1) == (n == 158), "Incorrect connectivity")
        counts[n] += 1
        print("moves", n, "component edge counts", *components)
    require(counts == {159: 5, 158: 4}, "Terminal record count")


if __name__ == '__main__':
    main()
