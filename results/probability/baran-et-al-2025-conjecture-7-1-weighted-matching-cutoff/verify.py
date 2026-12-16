"""Exact finite checks for the chain observed at matching times. Python 3.10+."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product

count = Counter()


def inverse(A):
    n = len(A)
    B = [list(map(F, row)) + [F(i == j) for j in range(n)] for i, row in enumerate(A)]
    for i in range(n):
        pivot = B[i][i]
        assert pivot
        B[i] = [x / pivot for x in B[i]]
        for j in range(n):
            if i != j:
                f = B[j][i]
                B[j] = [y - f * x for x, y in zip(B[i], B[j])]
    return [row[n:] for row in B]


def matchings(V):
    if not V:
        yield {}
        return
    i = min(V)
    for j in sorted(V - {i}):
        for p in matchings(V - {i, j}):
            yield {i: j, j: i, **p}


def build(n, edges, e):
    V = range(n)
    nbr = [set() for i in V]
    for i, j in edges:
        nbr[i].add(j)
        nbr[j].add(i)
    deg = list(map(len, nbr))
    A = [[(deg[i] + e if i == j else -int(j in nbr[i])) for j in V] for i in V]
    K = [[e * z for z in row] for row in inverse(A)]
    mean = [sum(row[j] * (deg[j] + e) for j in V) / e for row in K]
    assert sum(mean) * e == sum(deg) + n * e
    for i in V:
        assert sum(K[i]) == 1
        assert mean[i] == 1 + sum(mean[k] for k in nbr[i]) / (deg[i] + e)
        for j in V:
            assert K[i][j] == K[j][i] > 0
            assert (deg[i] + e) * K[i][j] == e * (i == j) + sum(K[k][j] for k in nbr[i])
            for k in V:
                assert K[i][j] >= K[i][k] * K[k][j]
    count["kernels"] += 1
    return K


def step(v, K):
    return [sum(a * b for a, b in zip(v, col)) for col in zip(*K)]


def jump(v, M):
    return [v[j] for j in M]


def stop(K, M, x, m, threshold):
    n = len(M)
    p = [F(i == x) for i in range(n)]
    nu = [F(0)] * n
    exposed = set()
    unrestricted = p.copy()
    for _ in range(m):
        p = step(p, K)
        for i, v in enumerate(p):
            if v <= threshold:
                nu[i] += v
                p[i] = F(0)
            else:
                exposed.update((i, M[i]))
        p = jump(p, M)
        unrestricted = jump(step(unrestricted, K), M)
        assert all(u <= v for u, v in zip(p, unrestricted))
        assert sum(p) + sum(nu) == 1
    assert len(exposed) <= 2 * m / threshold
    assert max(nu) <= m * threshold
    count["explorations"] += 1
    return tuple(nu), tuple(sorted((i, M[i]) for i in exposed))


def evaluate(K, M, nu, l):
    b = list(nu)
    p = jump(nu, M)
    for _ in range(l):
        p = step(p, K)
        b = [a + c for a, c in zip(p, b)]
        p = jump(p, M)
    assert sum(p) == sum(nu)
    assert sum(b) == (l + 1) * sum(nu)
    assert max(b) <= (l + 1) * max(nu)
    return p, b


def verify_matching(n, K):
    V = range(n)
    mats = [tuple(p[i] for i in V) for p in matchings(set(V))]
    for M in mats:
        for x in V:
            nu, pairs = stop(K, M, x, 2, F(1, n))
            for M2 in mats:
                if all(M2[i] == j for i, j in pairs):
                    assert stop(K, M2, x, 2, F(1, n)) == (nu, pairs)
        count["matchings"] += 1
    # Probability of entering the changed set bounds differences for all events.
    nu = [F(2 * i + 1, n * n) for i in V]
    laws = {M: evaluate(K, M, nu, 3) for M in mats}
    for M, (p, b) in laws.items():
        squared = F(0)
        for i, j in combinations(V, 2):
            s = list(V)
            s[i], s[j] = s[j], s[i]
            M2 = tuple(s[M[s[y]]] for y in V)
            p2, _ = laws[M2]
            tv = sum(abs(a - c) for a, c in zip(p, p2)) / 2
            assert tv <= sum(b[y] for y in {i, j, M[i], M[j]})
            squared += tv**2
            count["transpositions"] += 1
        assert squared <= 16 * n * sum(y * y for y in b)


def tree_test(K):
    # Expanding all walks of four port selections on a homogeneous tree with
    # entry label 0. Keys record the node and the current label.
    n = len(K)
    rho = max(map(max, K))
    r = rho / (1 - rho)
    assert r < 1
    W = []
    for i in range(n):
        p = [F(i == j) for j in range(n)]
        w = [F(0)] * n
        for t in range(4):
            p = step(p, K)
            w = [a + r**t * b for a, b in zip(w, p)]
        W.append(w)
    for destination in product(range(1, n), repeat=2):
        law = {((), 0): F(1)}
        reached = F(0)
        for _ in range(4):
            next_law = Counter()
            for (node, label), mass in law.items():
                for y, prob in enumerate(K[label]):
                    if y == 0:
                        if not node:
                            continue
                        new = (node[:-1], node[-1])
                    else:
                        new = (node + (y,), 0)
                    if new[0] == destination:
                        reached += mass * prob
                    else:
                        next_law[new] += mass * prob
            law = next_law
        i, j = destination
        assert 0 < reached <= W[0][i] * W[0][j]
        count["two-level hitting bounds"] += 1


for n in [4, 6]:
    V = range(n)
    path = [(i, i + 1) for i in range(n - 1)]
    for edges in (
        path,
        path + [(0, n - 1)],
        [(0, i) for i in range(1, n)],
        list(combinations(V, 2)),
    ):
        for e in (F(1, 32), F(1, 2)):
            K = build(n, edges, e)
            verify_matching(n, K)
            if e == F(1, 32):
                tree_test(K)
for name, value in sorted(count.items()):
    print(name, value)
