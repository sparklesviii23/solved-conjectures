"""Compare elimination of endpoint marks with direct enumeration."""

from collections import defaultdict
from itertools import chain, combinations, permutations, product

N = range(4)
edges = tuple(combinations(N, 2))
marks = tuple(permutations(N, 2))
# (i,j) means the mark AT i on the edge ij. Positive is a head.
index = {x: 1 + i for i, x in enumerate(marks)}


def paths(G):
    P = defaultdict(list)
    for k in range(2, 5):
        for p in permutations(N, k):
            if all((x, y) in G for x, y in zip(p, p[1:])):
                P[p[0], p[-1]].append(p)
    return P


def independences(G, P):
    anc = {i: {i} for i in N}
    for x, y in G:
        if not G[x, y]:
            anc[y].add(x)
    for z, x in product(N, repeat=2):
        if z in anc[x]:
            anc[x] |= anc[z]
    if any(h and x in anc[y] for (x, y), h in G.items()):
        return None
    sep = []
    for x, y in edges:
        if (x, y) in G:
            continue
        tests = []
        for k in range(3):
            for S in combinations(sorted(set(N) - {x, y}), k):
                active = set().union(*(anc[i] for i in S))

                def blocked(p):
                    for a, b, c in zip(p, p[1:], p[2:]):
                        if G[b, a] and G[b, c]:
                            if b not in active:
                                return True
                        elif b in S:
                            return True
                    return False

                if all(blocked(p) for p in P[x, y]):
                    tests.append(S)
        if not tests:
            return None
        sep.append((x, y, tuple(tests)))
    return tuple(sep)


def directed(p):
    return {-index[x, y] for x, y in zip(p, p[1:])} | {
        index[y, x] for x, y in zip(p, p[1:])
    }


def clauses(G, P, tiers, table):
    for x, y in G:
        yield {-index[x, y], -index[y, x]}
        if tiers[x] > tiers[y]:
            yield {-index[x, y]}
        for p in P[x, y]:
            if len(p) > 2:
                # A head contradicting ancestry also catches a cycle.
                yield directed(p) | {index[x, y]}
    for x, y, tests in table:
        S = tests[0]
        for p in P[x, y]:
            factors = []
            for a, b, c in zip(p, p[1:], p[2:]):
                i, j = index[b, a], index[b, c]
                choices = [{i, j}] if b in S else [{-i}, {-j}]
                for s in S:
                    for q in P[b, s]:
                        choices.append({i, j} | directed(q))
                factors.append(choices)
            for block in product(*factors):
                yield set().union(*block)


def simplify(C):
    kept = set()
    for c in sorted(set(map(frozenset, C)), key=len):
        if all(-i not in c for i in c) and not any(k <= c for k in kept):
            kept.add(c)
    return kept


def project(C, variables, test):
    for i in variables:
        if i == test:
            continue
        A = [c - {i} for c in C if i in c]
        B = [c - {-i} for c in C if -i in c]
        C = simplify(chain((c for c in C if i not in c and -i not in c),
                           (a | b for a in A for b in B)))
    assert frozenset() not in C
    return {h for h in (0, 1) if frozenset({test if h else -test}) not in C}


for tiers in [(0, 0, 0, 0), (0, 0, 1, 1), (0, 1, 1, 2), (0, 1, 2, 3)]:
    groups = defaultdict(list)
    for labels in product(range(4), repeat=len(edges)):
        G = {}
        for (x, y), a in zip(edges, labels):
            if a:
                G[x, y] = a & 1
                G[y, x] = a >> 1
        if any(not h and tiers[x] > tiers[y] for (x, y), h in G.items()):
            continue
        table = independences(G, paths(G))
        if table is not None:
            groups[table].append(G)
    count = 0
    for table, gs in groups.items():
        G = gs[0]
        C = simplify(clauses(G, paths(G), tiers, table))
        variables = [index[e] for e in G]
        for e in G:
            assert project(C, variables, index[e]) == {g[e] for g in gs}
            count += 1
    print(tiers, sum(map(len, groups.values())), "MAGs,", len(groups), "classes,", count, "endpoints")
