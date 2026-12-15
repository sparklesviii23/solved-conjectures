"""Exact small cases for the route description. No twin-width implementation."""

from collections import defaultdict, deque
from itertools import combinations


def distances(adj, s):
    d = [-1] * len(adj)
    d[s] = 0
    q = deque([s])
    while q:
        v = q.popleft()
        for w in adj[v]:
            if d[w] == -1:
                d[w] = d[v] + 1
                q.append(w)
    return d


def minimum(paths, n):
    table = {0: []}
    for path in paths:
        mask = sum(1 << x for x in path)
        for covered, rows in list(table.items()):
            new = covered | mask
            if new not in table or len(table[new]) > len(rows) + 1:
                table[new] = rows + [path]
    return table[(1 << n) - 1]


def formulas(paths, adj, level):
    # First describe each possible switch by a signed affine map
    # taking the coordinate on the new path back to the old one.
    tracks = [{(level[x] if level else i): x for i, x in enumerate(P)} for P in paths]
    T = defaultdict(list)
    for i, A in enumerate(tracks):
        for j, B in enumerate(tracks):
            if i == j:
                continue
            for c in (0, 1):
                pairs = sorted(
                    (u, v)
                    for u, x in A.items()
                    for v, y in B.items()
                    if (x == y if c == 0 else y in adj[x])
                )
                opts = defaultdict(set)
                for u, v in pairs:
                    sign = 1 if level or v >= pairs[0][1] else -1
                    opts[sign, u - sign * v].add(u)
                assert len(opts) <= (3 if level else 10)
                for (sg, a), S in opts.items():
                    T[i, j].append((c, sg, a, S))
    count = 0
    for start, A in enumerate(tracks):
        for s, x in A.items():
            shortest = {}

            def traverse(i, seen, sg, a, states):
                nonlocal count
                for t, y in tracks[i].items():
                    val = min(
                        length + abs(sg * t + a - z) for z, length in states.items()
                    )
                    shortest[i, t] = min(shortest.get((i, t), 10**9), val)
                    count += 1
                for j in range(len(tracks)):
                    if j in seen:
                        continue
                    for c, e, b, S in T[i, j]:
                        positions = {sg * u + a for u in S}
                        nxt = {}
                        for z, old in states.items():
                            near = {
                                max((w for w in positions if w <= z), default=None),
                                min((w for w in positions if w >= z), default=None),
                            }
                            for w in near - {None}:
                                nxt[w] = min(nxt.get(w, 10**9), old + abs(w - z) + c)
                        traverse(j, seen | {j}, sg * e, sg * b + a, nxt)

            traverse(start, {start}, 1, 0, {s: 0})
            d = distances(adj, x)
            for i, B in enumerate(tracks):
                for t, y in B.items():
                    assert shortest[i, t] == d[y]
    return count


def check(adj, D):
    # Compare shortest endpoint distances with all paths that
    # strictly increase distance from some source.
    n = len(adj)

    def walks(P):
        yield P
        for v in adj[P[-1]]:
            if v not in P:
                yield from walks(P + (v,))

    paths = [P for v in range(n) for P in walks((v,))]
    geo = [P for P in paths if D[P[0]][P[-1]] == len(P) - 1]
    oriented = [
        [P for P in paths if all(ds[x] + 1 == ds[y] for x, y in zip(P, P[1:]))]
        for ds in D
    ]
    assert set(geo) == set().union(*oriented)
    cover = minimum(geo, n)
    out = formulas(cover, adj, None)
    for s, up in enumerate(oriented):
        vert = minimum(up, n)
        assert len(vert) >= len(cover)
        out += formulas(vert, adj, D[s])
    return out


if __name__ == "__main__":
    graphs = runs = 0
    for n in range(1, 6):
        E = list(combinations(range(n), 2))
        for mask in range(1 << len(E)):
            adj = [[] for _ in range(n)]
            for i, (u, v) in enumerate(E):
                if mask >> i & 1:
                    adj[u].append(v)
                    adj[v].append(u)
            D = [distances(adj, s) for s in range(n)]
            if -1 in D[0]:
                continue
            graphs += 1
            runs += check(adj, D)
    assert graphs == 772
    print("Connected labelled graphs through five vertices:", graphs)
    print("Endpoint and switch pattern evaluations:", runs)
    print("Distances and increasing-path tests passed.")
