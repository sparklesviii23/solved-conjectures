"""Exercise the seed order, growth rule and separator counts on small graphs."""

from random import Random


def sample(rng, n, k):
    graph = [set() for _ in range(n)]
    bags, parent, depth, edges = [], [], [], []
    for v in range(n):
        p = rng.randrange(v) if v else -1
        parent.append(p)
        depth.append(depth[p] + 1 if v else 0)
        carry = list(bags[p]) if v else []
        if len(carry) > k:
            carry.pop(rng.randrange(len(carry)))
        bags.append([v] + carry)
        edges.extend((v, u) for u in carry)
    # Retain an edge only when the old distance is at least six.
    rng.shuffle(edges)
    for v, u in edges:
        ball = {v}
        for _ in range(5):
            ball |= {y for x in ball for y in graph[x]}
        if u not in ball:
            graph[v].add(u)
            graph[u].add(v)
    # Check the running intersection condition and edge coverage.
    for v in range(n):
        assert len(bags[v]) <= k + 1
        for u in bags[v][1:]:
            assert u < v and u in bags[parent[v]]
        for u in graph[v]:
            assert min(u, v) in bags[max(u, v)]
    return graph, bags, parent, depth


def check(graph, bags, parent, depth, rng):
    n = len(graph)
    order = sorted(range(n), key=lambda v: (depth[v], rng.random()))
    color, rounds, seeds = {}, [], []
    for x in order:
        if x in color:
            continue
        old = set(color)
        seen = {color[v] for v in graph[x] & old}
        assert len(seen) <= 1
        a = 1 - next(iter(seen)) if seen else rng.randrange(2)
        current = {x}
        color[x] = a
        while True:
            moves = [
                v
                for v in order
                if v not in color
                and graph[v] & current
                and any(color[w] != a for w in graph[v] & old)
            ]
            if not moves:
                break
            v = rng.choice(moves)
            assert all(color[w] != a for w in graph[v] & old)
            color[v] = a
            current.add(v)
        rounds.append(current)
        seeds.append(x)
        assert all(
            len({color[u] for u in graph[v] if u in color}) <= 1
            for v in order
            if v not in color
        )
        # Here each node of the decomposition introduces exactly one vertex.
        below = {x}
        for v in range(x + 1, n):
            if parent[v] in below:
                below.add(v)
        below.remove(x)
        boundary = set(bags[x])
        assert current <= boundary | below
        assert not below.intersection(seeds)
        assert all(graph[v] <= boundary | below for v in below)
        hits = 0
        b = s = len(boundary)
        for group in rounds:
            if group & below:
                assert group & boundary
                hits += 1
                count = len(group & below)
                assert count <= s * b + b * b
                b += count
        assert hits <= s
    for group in rounds:
        v = min(group)
        component = {v}
        todo = [v]
        while todo:
            u = todo.pop()
            for w in graph[u]:
                if color[w] == color[v] and w not in component:
                    component.add(w)
                    todo.append(w)
        assert component == group
    return max(map(len, rounds)), n - len(rounds)


rng = Random(263)
sizes = [check(*sample(rng, 60, k), rng) for k in (1, 3, 5, 9, 15) for _ in range(60)]
print("Graphs checked:", len(sizes))
print("Nonseed additions:", sum(b for _, b in sizes))
print("Largest observed component:", max(a for a, _ in sizes))
