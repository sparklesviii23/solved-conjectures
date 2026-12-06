"""Reproduce the 5x5 rook witness using only the Python standard library."""
from collections import deque
from itertools import combinations, product


def main():
    n = 5
    vs = list(product(range(n), repeat=2))
    nbr = {x: {y for y in vs if x != y and (x[0] == y[0] or x[1] == y[1])} for x in vs}
    assert all(len(ns) == 8 for ns in nbr.values())
    for ns in nbr.values():
        for leaves in combinations(ns, 3):
            assert any(b in nbr[a] for a, b in combinations(leaves, 2))
    dist = {}
    for x in vs:
        queue, d = deque([x]), {x: 0}
        while queue:
            u = queue.popleft()
            for v in nbr[u]:
                if v not in d:
                    d[v] = d[u] + 1
                    queue.append(v)
        assert len(d) == n*n
        dist[x] = d
    tri = max(dist[x][y] + dist[y][z] + dist[z][x] for x,y,z in combinations(vs,3))
    rows = [{v for v in vs if v[0] == r} for r in range(n)]
    assert set.union(*rows) == set(vs)
    assert all(b in nbr[a] for row in rows for a,b in combinations(row,2))
    diagonal = [(i,i) for i in range(n)]
    assert all(b not in nbr[a] for a,b in combinations(diagonal,2))
    assert len(rows) == len(diagonal) == 5 and tri == 6 and len(diagonal) + 2 > tri
    print("25 vertices, 100 edges, connected, 8-regular, claw-free; clique cover = 5, triameter = 6: 7 > 6")


if __name__ == "__main__":
    main()
