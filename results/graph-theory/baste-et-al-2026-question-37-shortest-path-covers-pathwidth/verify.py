"""Exercise deletion and the path partition on small permutation models."""

from collections import Counter, deque
from random import Random


def cycles(p):
    seen = set()
    for x in range(len(p)):
        if x not in seen:
            row = []
            while x not in seen:
                row.append(x)
                seen.add(x)
                x = p[x]
            assert x == row[0]
            yield row


def check(n, r, g, seed):
    rng = Random(seed)
    P = [rng.sample(range(n), n) for _ in range(r)]
    edge = lambda x, y: (min(x, y), max(x, y))
    edges = Counter(edge(i, j) for p in P for i, j in enumerate(p))
    adj = [set() for _ in range(n)]
    deleted = set()
    for (x, y), m in edges.items():
        if x == y or m >= 2:
            deleted.update((x, y))
        if x != y:
            adj[x].add(y)
            adj[y].add(x)

    def visit(path):
        start = path[0]
        if len(path) >= 3 and start in adj[path[-1]]:
            deleted.update(path)
        if len(path) < g:
            for v in adj[path[-1]]:
                if v > start and v not in path:
                    visit(path + [v])

    for i in range(n):
        visit([i])

    for v in range(n):
        adj[v].difference_update(deleted)
    H = Counter({e: m for e, m in edges.items() if not deleted.intersection(e)})
    assert H and max(H.values()) == 1
    L = g // 2
    pieces = []
    for p in P:
        for cyc in cycles(p):
            touched = [i for i, v in enumerate(cyc) if v in deleted]
            if not touched:
                assert len(cyc) > g
                walk = cyc + [cyc[0]]
            else:
                i = touched[0]
                walk = cyc[i:] + cyc[:i]
            run = []
            for v in walk + [None]:
                if v is None or v in deleted:
                    for j in range(0, len(run) - 1, L):
                        pieces.append(run[j : j + L + 1])
                    run = []
                else:
                    run.append(v)
    used = Counter(edge(a, b) for path in pieces for a, b in zip(path, path[1:]))
    assert H == used
    assert len(pieces) <= r * n / L + r * n / (g + 1) + r * len(deleted)
    for path in pieces:
        dist = {path[0]: 0}
        count = {path[0]: 1}
        queue = deque([path[0]])
        while queue:
            u = queue.popleft()
            if dist[u] == len(path) - 1:
                break
            for v in adj[u]:
                if v not in dist:
                    dist[v] = dist[u] + 1
                    count[v] = 0
                    queue.append(v)
                if dist[v] == dist[u] + 1:
                    count[v] += count[u]
        assert dist[path[-1]] == len(path) - 1 and count[path[-1]] == 1
    return len(H), len(pieces)


if __name__ == "__main__":
    results = [check(1800, 2, g, seed) for g in (4, 5, 6) for seed in range(4)]
    print("Small models with two permutations:", len(results))
    print("Surviving simple edges:", sum(m for m, t in results))
    print(
        "Unique shortest paths checked by breadth-first search:",
        sum(t for m, t in results),
    )
    # Integer arithmetic for the displayed large-size estimates.
    for g in range(6, 101):
        n = 3 * 64 ** (3 * g)
        assert 32 * n <= 64 * (n - g)
        assert sum(64**i for i in range(1, g + 1)) ** 3 <= 8 * n
        assert (g * 12) ** 2 < n
    print("Size inequalities checked for 95 choices of g.")
