"""Check both small graphs, including every independent deletion."""

from itertools import combinations


def check(k):
    n = (k + 1) ** 2
    C = set(range(k + 1))
    G = [set() for _ in range(n)]

    def edge(u, v):
        G[u].add(v)
        G[v].add(u)

    for u, v in combinations(C, 2):
        edge(u, v)
    bags = [C]
    tree = [set()]

    def attach(parent, bag):
        tree[parent].add(len(tree))
        tree.append({parent})
        bags.append(bag)
        return len(tree) - 1

    pieces = {}
    for v in C:
        S = C - {v, (v + 1) % (k + 1)}
        w = k + 1 + v * k
        A = set(range(w + 1, w + k))
        pieces[v] = (S, w, A)
        R = S | {w}
        p = attach(0, R | {v})
        for a in A:
            attach(p, R | {a})
        for x in A | {v}:
            for y in R:
                edge(x, y)

    def connected(H, V):
        start = next(iter(V))
        reached = {start}
        todo = [start]
        while todo:
            u = todo.pop()
            for v in (H[u] & V) - reached:
                todo.append(v)
                reached.add(v)
        return reached == V

    V = set(range(n))
    assert max(map(len, bags)) == k + 1 and min(map(len, G)) == k
    for u in V:
        seen = {i for i, B in enumerate(bags) if u in B}
        assert connected(tree, seen)
        assert G[u] <= set().union(*(bags[i] for i in seen))
    cuts = 0
    for r in range(k):
        for D in combinations(V, r):
            assert connected(G, V - set(D))
            cuts += 1

    def independent(S, allowed):
        yield S
        while allowed:
            u = allowed.pop()
            yield from independent(S | {u}, allowed - G[u])

    degrees = minors = 0
    for I in independent(set(), V.copy()):
        U = V - I
        if min(len(G[v] & U) for v in U) < k - 1:
            degrees += 1
            continue
        if C <= U:
            B = [{v} for v in C]
        else:
            (v,) = C & I
            S, w, A = pieces[v]
            a, b = sorted(A)[:2]
            B = [{s} for s in S] + [{a, w}, {b}]
        assert len(B) == k + 1
        assert all(X <= U and connected(G, X) for X in B)
        for X, Y in combinations(B, 2):
            assert X.isdisjoint(Y) and any(G[x] & Y for x in X)
        minors += 1
    print(
        "k",
        k,
        "order",
        n,
        "vertex cuts tested",
        cuts,
        "independent sets",
        degrees + minors,
        "small degree",
        degrees,
        "clique minor",
        minors,
    )


for k in (3, 4):
    check(k)
