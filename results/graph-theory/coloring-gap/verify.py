"""Enumerate full-graph proper 3-colorings with one representative per color permutation."""
from collections import deque
from itertools import permutations


def check(multiplicity):
    k = 3
    z = 4
    anchors = 4 + multiplicity
    n = anchors + k * multiplicity
    neighbors = [set() for _ in range(n)]

    def join(u, v):
        neighbors[u].add(v)
        neighbors[v].add(u)

    for j in range(k):
        join(j, j + 1)
    for i in range(k):
        for a in range(anchors + i * multiplicity, anchors + (i + 1) * multiplicity):
            for v in (*range(i + 1, 4), *range(z, anchors)):
                join(a, v)

    m = sum(map(len, neighbors)) // 2
    colors = [-1] * n
    count = 0
    best = float('inf')
    winner = None

    def search(used):
        nonlocal count, best, winner
        free = [v for v in range(n) if colors[v] < 0]
        if free:
            def forbidden(v):
                return {colors[u] for u in neighbors[v] if colors[u] >= 0}
            v = max(free, key=lambda x: (len(forbidden(x)), len(neighbors[x]), -x))
            for c in sorted(set(range(min(used + 1, 3))) - forbidden(v)):
                colors[v] = c
                search(max(used, c + 1))
                colors[v] = -1
            return

        for order in permutations(range(3)):
            count += 1
            c = [order[t] for t in colors]
            # With three ranks, a reachable nonedge has a two-step path.
            extra = {(x, y) for v in range(n) if c[v] == 1
                     for x in neighbors[v] if c[x] == 2
                     for y in neighbors[v] if c[y] == 0 and y not in neighbors[x]}
            score = m + 2 * len(extra)
            if score < best:
                best, winner = score, c.copy()

    search(0)

    def bfs_score(out):
        total = 0
        for s in range(n):
            dist = {s: 0}
            queue = deque([s])
            while queue:
                u = queue.popleft()
                for v in out[u]:
                    if v not in dist:
                        dist[v] = dist[u] + 1
                        queue.append(v)
            total += sum(dist.values())
        return total

    assert bfs_score([[u for u in neighbors[v] if winner[v] > winner[u]]
                      for v in range(n)]) == best
    competitor = bfs_score([[u for u in neighbors[v] if
                             v >= anchors or (v < 3 and u == v + 1)]
                            for v in range(n)])
    assert competitor == m + 7
    assert best >= m + 2 * multiplicity
    print(multiplicity, n, count, competitor, best, ''.join(map(str, winner)))


for size in range(1, 5):
    check(size)
