"""Shared graph tools: constructions, BFS, certificate checks.

Graphs are adjacency lists (list of lists of ints) on vertices 0..n-1.
"""
from collections import deque
import itertools
import random


def bfs(adj, s):
    n = len(adj)
    d = [-1] * n
    d[s] = 0
    q = deque([s])
    while q:
        u = q.popleft()
        for w in adj[u]:
            if d[w] < 0:
                d[w] = d[u] + 1
                q.append(w)
    return d


def apsp(adj):
    return [bfs(adj, s) for s in range(len(adj))]


def num_edges(adj):
    return sum(len(a) for a in adj) // 2


def g3(p):
    """Blob graph G_3(p). Vertex (i,j) -> i*p+j. ell_i = (i,i).
    Edges: (i,j)~(i,j') (row clique), (i,j)~(j,i) for i != j."""
    n = p * p
    adj = [set() for _ in range(n)]
    for i in range(p):
        for j in range(p):
            u = i * p + j
            for jj in range(p):
                if jj != j:
                    adj[u].add(i * p + jj)
            if i != j:
                adj[u].add(j * p + i)
    L = [i * p + i for i in range(p)]
    return [sorted(a) for a in adj], L


def complete(q):
    adj = [[w for w in range(q) if w != u] for u in range(q)]
    return adj, list(range(q))


def cartesian(G, H):
    """Cartesian product; vertex (u,v) -> u*|H|+v; L = L_G x L_H."""
    (A, LA), (B, LB) = G, H
    nb = len(B)
    adj = []
    for u in range(len(A)):
        for v in range(nb):
            nbrs = [u2 * nb + v for u2 in A[u]] + [u * nb + v2 for v2 in B[v]]
            adj.append(nbrs)
    L = [a * nb + b for a in LA for b in LB]
    return adj, L


def product_family(p, r, s):
    """G_3(p)^{box r} box K_p^{box s}."""
    G = g3(p)
    for _ in range(r - 1):
        G = cartesian(G, g3(p))
    for _ in range(s):
        G = cartesian(G, complete(p))
    return G


def cover_sets(dist, num, den):
    """C(x) = {v : den*(d(v,x)+e(x)) <= num*D} as bitmasks; ratio c = num/den."""
    n = len(dist)
    ecc = [max(r) for r in dist]
    D = max(ecc)
    sets = []
    for x in range(n):
        m = 0
        for v in range(n):
            if den * (dist[x][v] + ecc[x]) <= num * D:
                m |= 1 << v
        sets.append(m)
    return sets, ecc, D


def min_cover(sets, universe, ub=None):
    """Exact minimum set cover of bitmask `universe` by `sets` (branch and bound).
    Returns (size, chosen list)."""
    sets = [s & universe for s in sets]
    # drop dominated sets
    uniq = sorted(set(sets), key=lambda s: -bin(s).count("1"))
    keep = []
    for s in uniq:
        if s == 0:
            continue
        if any((s | t) == t for t in keep):
            continue
        keep.append(s)
    sets = keep
    maxsz = max(bin(s).count("1") for s in sets)
    # greedy upper bound
    unc, g = universe, []
    while unc:
        b = max(sets, key=lambda s: bin(s & unc).count("1"))
        g.append(b)
        unc &= ~b
    best = [len(g), g]
    if ub is not None and ub < best[0]:
        best[0] = ub
    elements = [v for v in range(universe.bit_length()) if universe >> v & 1]
    by_elem = {v: [s for s in sets if s >> v & 1] for v in elements}

    def rec(unc, chosen):
        if unc == 0:
            if len(chosen) < best[0]:
                best[0], best[1] = len(chosen), list(chosen)
            return
        cnt = bin(unc).count("1")
        if len(chosen) + -(-cnt // maxsz) >= best[0]:
            return
        # element with fewest options
        v = min((e for e in elements if unc >> e & 1), key=lambda e: len(by_elem[e]))
        opts = sorted(by_elem[v], key=lambda s: -bin(s & unc).count("1"))
        for s in opts:
            chosen.append(s)
            rec(unc & ~s, chosen)
            chosen.pop()

    rec(universe, [])
    return best[0], best[1]


def is_certificate(dist, U, num, den):
    ecc = [max(r) for r in dist]
    D = max(ecc)
    n = len(dist)
    return all(any(den * (dist[x][v] + ecc[x]) <= num * D for x in U) for v in range(n))


# ---- random / structured families for experiments ----

def connected(adj):
    return all(d >= 0 for d in bfs(adj, 0))


def gnp(n, pr, rng):
    while True:
        adj = [[] for _ in range(n)]
        for u, v in itertools.combinations(range(n), 2):
            if rng.random() < pr:
                adj[u].append(v)
                adj[v].append(u)
        if connected(adj):
            return adj


def grid(a, b):
    adj = [[] for _ in range(a * b)]
    for i in range(a):
        for j in range(b):
            u = i * b + j
            if i + 1 < a:
                adj[u].append(u + b); adj[u + b].append(u)
            if j + 1 < b:
                adj[u].append(u + 1); adj[u + 1].append(u)
    return adj


def random_tree(n, rng):
    adj = [[] for _ in range(n)]
    for v in range(1, n):
        u = rng.randrange(v)
        adj[u].append(v); adj[v].append(u)
    return adj


def cycle_chords(n, c, rng):
    adj = [set() for _ in range(n)]
    for i in range(n):
        adj[i].add((i + 1) % n); adj[(i + 1) % n].add(i)
    for _ in range(c):
        u, v = rng.sample(range(n), 2)
        adj[u].add(v); adj[v].add(u)
    return [sorted(a) for a in adj]
