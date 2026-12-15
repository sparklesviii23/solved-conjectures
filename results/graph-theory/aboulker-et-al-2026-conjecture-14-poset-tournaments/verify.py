"""Two linear orders, with the first fixed to the natural order."""

from itertools import combinations, permutations


def check(positions, triples):
    n = len(positions)
    cover = set()
    arcs = set()
    for i, j in combinations(range(n), 2):
        if positions[i] > positions[j]:
            arcs.add((j, i))
        elif any(positions[i] < positions[k] < positions[j] for k in range(i + 1, j)):
            arcs.add((i, j))
        else:
            cover.add((i, j))
            arcs.add((j, i))
    assert cover == {(v, u) for u, v in arcs if positions[u] > positions[v]}
    paths = 0
    for i, j, k in triples:
        assert not ((i, j) in arcs and (j, k) in arcs) or (i, k) in arcs
        if (i, j) in cover and (j, k) in cover:
            paths += 1
            assert (i, k) not in cover
            assert {(j, i), (k, j), (i, k)} <= arcs
    return paths


if __name__ == "__main__":
    for n in range(1, 9):
        triples = list(combinations(range(n), 3))
        orders = paths = 0
        for perm in permutations(range(n)):
            paths += check(perm, triples)
            orders += 1
        print(f"n={n} second orders={orders}, consecutive cover paths={paths}")
