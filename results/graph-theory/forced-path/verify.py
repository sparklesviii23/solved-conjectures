"""Exact directed BFS checks for the proposed construction."""
from collections import deque
from math import comb


def graph(k, m):
    spine = [(i, i + 1) for i in range(k)]
    arcs = spine.copy()
    n = k + 1 + (k + 1) * m
    reservoir = range(n - m, n)
    for i in range(1, k + 1):
        for a in range(k + 1 + (i - 1) * m, k + 1 + i * m):
            arcs.extend((a, z) for z in reservoir)
            arcs.extend((a, j) for j in range(i, k + 1))
    return n, arcs


def score(n, arcs):
    out = [[] for _ in range(n)]
    for x, y in arcs:
        out[x].append(y)
    total = 0
    for x in range(n):
        d = {x: 0}
        q = deque([x])
        while q:
            y = q.popleft()
            for z in out[y]:
                if z not in d:
                    d[z] = d[y] + 1
                    q.append(z)
        total += sum(d.values())
    return total


if __name__ == "__main__":
    for k in range(3, 7):
        b = comb(k + 2, 3) - k
        n, arcs = graph(k, b + 1)
        w = score(n, arcs)
        assert w == len(arcs) + b
        print(k, n, len(arcs), w)
    n, arcs = graph(3, 1)
    best = [None, None]
    for mask in range(1 << len(arcs)):
        oriented = [e[::-1] if mask >> i & 1 else e for i, e in enumerate(arcs)]
        coherent = (mask & 7) in (0, 7)
        w = score(n, oriented)
        if best[coherent] is None or w < best[coherent]:
            best[coherent] = w
    print("k=3, M=1, masks", 1 << len(arcs), "minima (broken, coherent)", best)
