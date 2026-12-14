"""Build the graphs and test the explicit coalitions from vertex subsets."""
from itertools import combinations


def check(n, E, k):
    graph, sizes, initial, triangles = [], [], [], set()

    def edge(a, b):
        assert a != b and a not in graph[b]
        graph[a].add(b)
        graph[b].add(a)

    def block(size):
        vertices = list(range(len(graph), len(graph)+size))
        for _ in vertices:
            graph.append(set())
            sizes.append(size)
            initial.append(1 if size == 2 else 2)
        for a, b in zip(vertices, vertices[1:]):
            edge(a, b)
        if size > 2:
            edge(vertices[-1], vertices[0])
        if size == 3:
            triangles.add(tuple(vertices))
        return vertices

    def chain(d):
        parts = [block(3) for _ in range(d-2)]
        for a, b in zip(parts, parts[1:]):
            edge(a[-1], b[0])
        members = {v for part in parts for v in part}
        ports = [v for v in sorted(members) if len(graph[v]) == 2]
        assert len(ports) == d
        return members, ports

    m = len(E)
    D = n+m+4
    t = [D-sum(v in e for e in E) for v in range(n)]
    W = 3*(D-2)
    d = m+2*sum(t)+2
    K = 3*(d-2)+m+2*sum(t)+2
    B = K+k*W+m+1
    base, R = chain(d)
    items, ports = zip(*(chain(D) for _ in range(n)))
    other = []
    for u, v in E:
        a, b = block(2)
        edge(a, R.pop())
        edge(a, ports[u].pop())
        edge(b, ports[v].pop())
        base.add(a)
        other.append((b, v))
    for v in range(n):
        for _ in range(t[v]):
            p, q = block(2)
            edge(p, R.pop())
            edge(q, R.pop())
            edge(p, ports[v].pop())
            base.update((p, q))
    for g in block(B)[:2]:
        base.add(g)
        edge(g, R.pop())
    assert len(base) == K and not R and not any(ports)
    assert max(map(len, graph)) <= 3
    assert {tuple(sorted((x, y, z))) for x, adj in enumerate(graph)
            for y, z in combinations(adj, 2) if z in graph[y]} == triangles
    for mask in range(1 << n):
        C = {v for v in range(n) if (mask >> v) & 1}
        S = base.union(*(items[v] for v in C), {b for b, v in other if v in C})
        gain = [(len(graph[v] & S)-initial[v], sizes[v]-len(S)) for v in S]
        yes = len(C) <= k and all(u in C or v in C for u, v in E)
        assert (min(gain) > (0, 0)) == yes
        assert (min(gain) >= (0, 0) and max(gain) > (0, 0)) == yes


count = 0
for n in range(1, 5):
    pairs = list(combinations(range(n), 2))
    for mask in range(1 << len(pairs)):
        edges = [e for i, e in enumerate(pairs) if (mask >> i) & 1]
        for k in range(n+1):
            check(n, edges, k)
            count += 1
print("Graph and budget instances:", count)
