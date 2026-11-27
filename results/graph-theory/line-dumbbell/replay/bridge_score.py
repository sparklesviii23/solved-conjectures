"""Exact bridge decomposition for two cliques joined by a path."""
from collections import deque
from itertools import combinations
from math import comb


def clique_score(n):
    return comb(comb(n, 2), 2) + 3 * comb(n, 4)


def dumbbell_score(a, b, c):
    length = c + 1
    m, n = comb(a, 2), comb(b, 2)
    u, v = comb(a - 1, 2), comb(b - 1, 2)
    return (clique_score(a) + clique_score(b) + comb(length + 1, 3)
            + (m + n) * comb(length + 1, 2) + length * (u + v)
            + m * n * (length + 1) + n * u + m * v)


def maximum(order):
    return max((dumbbell_score(a, b, order - a - b), (a, b, order - a - b))
               for a in range(1, order) for b in range(a, order - a + 1))


def direct_score(a, b, c):
    # Build the line graph from the vertex sets of the original edges.
    path = range(a - 1, a + c + 1)
    edges = [set(e) for e in (*combinations(range(a), 2), *zip(path, path[1:]),
                              *combinations(range(a + c, a + c + b), 2))]
    neighbors = [[j for j, f in enumerate(edges) if i != j and e & f]
                 for i, e in enumerate(edges)]
    total = 0
    for i in range(len(edges)):
        d = {i: 0}
        queue = deque([i])
        while queue:
            v = queue.popleft()
            for w in neighbors[v]:
                if w not in d:
                    d[w] = d[v] + 1
                    queue.append(w)
        total += sum(d[j] for j in range(i))
    return total


if __name__ == "__main__":
    for order in range(3, 13):
        for a in range(1, order):
            for b in range(a, order - a + 1):
                c = order - a - b
                assert direct_score(a, b, c) == dumbbell_score(a, b, c)

    for order in range(3, 301):
        best, parameters = maximum(order)
        if order in (3, 7, 162) or best >= clique_score(order):
            print(order, best, parameters, clique_score(order))
        if best >= clique_score(order):
            break
