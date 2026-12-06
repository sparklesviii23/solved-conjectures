"""Exact replay of the 15-vertex middle-graph witness, Python 3 stdlib."""
from itertools import combinations


def check():
    edges = [(i, i + 5) for i in range(5)] + list(combinations(range(5), 2))
    n = len(edges)
    adj = [[i != j and bool(set(e) & set(f)) for j, f in enumerate(edges)]
           for i, e in enumerate(edges)]
    degrees = [sum(row) for row in adj]
    assert degrees == [4] * 5 + [8] * 10
    for v in range(n):
        leaves = [i for i in range(n) if adj[v][i]]
        assert all(any(adj[a][b] for a, b in combinations(triple, 2))
                   for triple in combinations(leaves, 3))
    d = [[0 if i == j else 1 if adj[i][j] else n for j in range(n)]
         for i in range(n)]
    for k in range(n):
        for i in range(n):
            for j in range(n):
                d[i][j] = min(d[i][j], d[i][k] + d[k][j])
    assert max(map(max, d)) == 2
    triameter = max(d[i][j] + d[j][k] + d[k][i]
                    for i, j, k in combinations(range(n), 3))
    cover = [{j for j, e in enumerate(edges) if i in e} for i in range(5)]
    assert set.union(*cover) == set(range(n))
    assert all(adj[a][b] for clique in cover for a, b in combinations(clique, 2))
    independent = range(5)
    assert not any(adj[a][b] for a, b in combinations(independent, 2))
    assert len(cover) == len(independent) == 5 and triameter == 6
    bits = [int(adj[i][j]) for j in range(n) for i in range(j)]
    bits += [0] * (-len(bits) % 6)
    graph6 = chr(63 + n) + ''.join(
        chr(63 + sum(bits[i+j] << (5-j) for j in range(6)))
        for i in range(0, len(bits), 6))
    assert graph6 == 'N?BDKmNXaihfKuIlbLw'
    print(f'{n} vertices, {sum(degrees)//2} edges; cover = 5, triameter = 6; {graph6}')


if __name__ == '__main__':
    check()
