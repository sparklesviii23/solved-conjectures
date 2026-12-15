"""Build the graph using integer residue classes and check the escape bounds."""

from itertools import combinations, product


def graph(k, q, distinct=True):
    assert q > 2 * (k - 1) and all(q % p for p in range(2, q))
    vertices = list(product(range(k), range(q), range(q)))
    adj = {x: set() for x in vertices}
    for x, y in combinations(vertices, 2):
        i, a, b = x
        j, s, t = y
        lam = i + j + 1 if distinct else 1
        if i == j or (b + t - lam * (a - s) ** 2) % q == 0:
            adj[x].add(y)
            adj[y].add(x)
    return adj


def check(k, q):
    adj = graph(k, q)
    reached = set()
    todo = [next(iter(adj))]
    while todo:
        x = todo.pop()
        if x not in reached:
            reached.add(x)
            todo.extend(adj[x] - reached)
    assert reached == set(adj)
    tested = 0
    peak = 0
    for j in range(k):
        clique = [x for x in adj if x[0] == j]
        assert len(clique) == q * q
        assert all(y in adj[x] for x, y in combinations(clique, 2))
        masks = [
            sum(1 << l for l, y in enumerate(clique) if y in adj[x])
            for x in adj
            if x[0] != j
        ]
        assert all(v.bit_count() == q for v in masks)
        for a, b in combinations(masks, 2):
            peak = max(peak, (a & b).bit_count())
            tested += 1
    assert (k - 1) * q < q * q
    assert peak <= 2 and (k - 1) * peak < q
    print(k, q, len(adj), tested, peak)


if __name__ == "__main__":
    print("k, q, vertices, outside pairs across all cliques, maximum overlap")
    for args in [(2, 3), (3, 5), (4, 7), (5, 11), (6, 13)]:
        check(*args)
    # Mutating all leading coefficients to 1 repeats neighborhoods.
    bad = graph(3, 5, False)
    assert sum(1 for v in bad[1, 0, 0] & bad[2, 0, 0] if v[0] == 0) == 5
    print("Repeated-coefficient control violates the two-neighbor bound")
