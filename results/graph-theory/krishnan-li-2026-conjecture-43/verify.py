"""Check small star puzzle graphs by a vertex-split maximum flow."""

from collections import deque
from itertools import permutations, combinations


def bases(n):
    edges = list(combinations(range(n), 2))
    index = {e: i for i, e in enumerate(edges)}
    seen = set()
    for mask in range(1 << len(edges)):
        if mask in seen:
            continue
        model = [e for i, e in enumerate(edges) if (mask >> i) & 1]
        for perm in permutations(range(n)):
            seen.add(
                sum(1 << index[tuple(sorted((perm[i], perm[j])))] for i, j in model)
            )
        yield model


def puzzle(n, edges):
    states = list(permutations(range(n)))
    index = {p: i for i, p in enumerate(states)}
    adj = [[] for p in states]
    for i, p in enumerate(states):
        x = p.index(0)
        for u, v in edges:
            if x in (u, v):
                q = list(p)
                q[u], q[v] = q[v], q[u]
                adj[i].append(index[tuple(q)])
    seen = {0}
    todo = [0]
    for i in todo:
        for j in adj[i]:
            if j not in seen:
                todo.append(j)
                seen.add(j)
    return states, adj if len(seen) == len(states) else None


def residual(adj):
    # Every arc has unit capacity, including the direct arc of an adjacent pair.
    graph = [set() for _ in range(2 * len(adj))]
    for i, row in enumerate(adj):
        graph[2 * i].add(2 * i + 1)
        for j in row:
            graph[2 * i + 1].add(2 * j)
    return graph


def certify(base, s, t, need):
    graph = [row.copy() for row in base]
    source, sink = 2 * s + 1, 2 * t
    for _ in range(need):
        parent = [-1] * len(graph)
        parent[source] = source
        queue = deque([source])
        while queue and parent[sink] < 0:
            i = queue.popleft()
            for j in graph[i]:
                if parent[j] < 0:
                    parent[j] = i
                    queue.append(j)
        assert parent[sink] >= 0
        j = sink
        while j != source:
            i = parent[j]
            graph[i].remove(j)
            graph[j].add(i)
            j = i


def check(n):
    count = near = far = 0
    for model in bases(n):
        states, adj = puzzle(n, model)
        if adj is None:
            continue
        count += 1
        graph = residual(adj)
        # Permuting the noncenter labels normalizes the source within each type.
        for x in range(n):
            s = next(i for i, p in enumerate(states) if p[x] == 0)
            for t in range(len(adj)):
                if s == t:
                    continue
                certify(graph, s, t, min(len(adj[s]), len(adj[t])))
                if t in adj[s]:
                    near += 1
                else:
                    far += 1
    print(
        "Order:",
        n,
        "connected puzzle graphs up to base isomorphism:",
        count,
        "adjacent tests:",
        near,
        "nonadjacent tests:",
        far,
    )
    return count, near + far


if __name__ == "__main__":
    for n in range(2, 6):
        assert check(n)[0] > 0
