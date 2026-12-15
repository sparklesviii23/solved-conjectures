"""Integer checks for the triangular graph, grid minor, and norm constraints."""

from itertools import combinations
from math import comb


def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def sq(a):
    return sum(x * x for x in a)


def adjacent(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1]) == 1


def check(k):
    z = {}
    edges = set()
    used = set()
    branch = {}
    weights = {}
    energy = 0
    for d in range(k):
        for i in range(1, k + 1 - d):
            j = i + d
            v = i, j
            weights[v] = 0
            branch[v] = {
                (x, y)
                for x, y in [
                    (2 * i, 2 * j),
                    (2 * i, 2 * j + 1),
                    (2 * i - 1, 2 * j),
                    (2 * i + 1, 2 * j + 1),
                ]
                if 2 <= x <= 2 * k and 2 <= y <= 2 * k
            }
            assert not (used & branch[v])
            used.update(branch[v])
            nodes = {(2 * i, 2 * j)}
            while nodes != branch[v]:
                out = {b for a in nodes for b in branch[v] - nodes if adjacent(a, b)}
                assert out
                nodes.update(out)
            if not d:
                z[v] = tuple(int(i == a) for a in range(1, k + 1))
            else:
                u = (i, j - 1)
                w = (i + 1, j)
                z[v] = tuple(-x for x in add(z[u], z[w]))
                tri = {u, v, w}
                for p in tri:
                    weights[p] += 1
                for a, b in combinations(sorted(tri), 2):
                    assert (a, b) not in edges
                    edges.add((a, b))
                    assert any(adjacent(x, y) for x in branch[a] for y in branch[b])
                    length_squared = sq(add(z[a], z[b]))
                    assert length_squared == sq(z[next(iter(tri - {a, b}))]) > 0
                    energy += length_squared
            assert sq(z[v]) == comb(2 * d, d)
            assert all((val != 0) == (i <= p <= j) for p, val in enumerate(z[v], 1))
            # The coefficient of the new Gram entry is one on the
            # diagonal and two elsewhere, all other entries are earlier.
            if i == j:
                assert z[v][i - 1] ** 2 == 1
            else:
                assert 2 * z[v][i - 1] * z[v][j - 1] == 2
    assert len(edges) == 3 * comb(k, 2)
    assert min(weights.values()) > 0
    assert energy == sum(weights[v] * sq(z[v]) for v in z)
    return len(z), len(edges)


if __name__ == "__main__":
    totals = list(map(check, range(2, 41)))
    print("Triangle arrays and grid minor models checked for k = 2 through 40.")
    print("Norm equations checked:", sum(x for x, y in totals))
    print("Signed edges checked:", sum(y for x, y in totals))
