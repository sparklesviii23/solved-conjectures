"""Finite checks for the proof, with a constructive coloring routine for k >= 4."""

from collections import Counter
from functools import reduce
from itertools import combinations, permutations, product
from operator import xor
from random import Random

stats = Counter()


def parity(colors):
    return reduce(xor, (1 << i for i in colors), 0)


def neighborhood(G, C, v):
    return parity(C[x] for x in G[v] if x in C)


def proper(G, C):
    return all(C[u] != C[v] for u in C for v in G[u] if v in C)


def check(G, C):
    assert set(C) == set(G)
    assert proper(G, C)
    assert all(not G[v] or neighborhood(G, C, v) for v in G)


def canonical(G, seed, order, palette):
    C = dict(seed)
    for x in order:
        remaining = palette - {C[v] for v in G[x] if v in C}
        assert len(remaining) == 1
        C[x] = next(iter(remaining))
    return C


def rooted(G, base):
    """Build the parent forest, then compute subtrees and the easy branches."""
    S, children, depth, subtree, easy = {}, {None: []}, {}, {}, {}
    sequence = []
    pos = {v: -1 for v in base}
    while len(pos) < len(G):
        x = next(
            x for x in sorted(G) if x not in pos and len(G[x] & pos.keys()) == len(base)
        )
        S[x] = G[x] & pos.keys()
        assert all(i in G[j] for i, j in combinations(S[x], 2))
        p = max(S[x], key=pos.get)
        if pos[p] < 0:
            p = None
        children[p].append(x)
        children[x] = []
        depth[x] = 0 if p is None else depth[p] + 1
        pos[x] = len(sequence)
        sequence.append(x)
    for x in reversed(sequence):
        members = {x}.union(*(subtree[y] for y in children[x]))
        subtree[x] = members
        easy[x] = any(members <= G[v] for v in S[x])
    return sequence, S, children, depth, subtree, easy


def leaders(G, root, boundary, interior, C, subset):
    """Earliest occurrences, with priority for neighbors of the root."""
    ordered = []
    for v in sorted(subset):
        hits = [x for x in interior if C[x] == C[v]]
        assert hits
        adjacent = [x for x in hits if x in G[root]]
        x = (adjacent or hits)[0]
        ordered.append((int(not adjacent), interior.index(x), v, x))
    ordered.sort()
    V = [root] + [v for _, _, v, _ in ordered]
    X = [root] + [x for _, _, _, x in ordered]
    for j in range(len(V)):
        assert V[j] not in G[X[j]]
        assert set(V[j + 1 :]) <= G[X[j]]
    return V, X


def choose_moves(G, V, X, marks):
    pending = set(marks)
    k = len(V) - 1
    chosen = []
    for j in range(k, -1, -1):
        seen = pending & G[X[j]]
        if not any(marks[v] == j for v in seen):
            if seen:
                chosen.append(j)
            pending -= seen
    if all(marks[v] != -1 for v in pending):
        return sorted(chosen)
    return None


def extend(G, exterior, S, u, order, sub, spare, offset=None):
    """Apply the first-omission argument. None denotes the permutation obstruction."""
    offset = offset or {}
    palette = set(range(len(S) + 2)) - {spare}
    orig = canonical(G, {v: exterior[v] for v in S}, order, palette)
    C = {**exterior, **orig}
    V, X = leaders(G, u, S, order, C, S)
    colors = [C[v] for v in V]

    def P(A, v):
        return neighborhood(G, A, v) ^ offset.get(v, 0)

    checks = set(S) | set(order)

    def good(A):
        assert proper(G, A)
        return all(P(A, v) for v in checks)

    marks = {}
    for v in V:
        if v == u and not set(X[1:]) <= G[u]:
            continue
        vector = P(C, v)
        marks[v] = max(
            (j for j, c in enumerate(colors) if (vector >> c) & 1), default=-1
        )
    moves = choose_moves(G, V, X, marks)
    if moves is None:
        assert P(C, u) == 0
        for j in range(1, len(V)):
            A = dict(C)
            A[X[j]] = spare
            if good(A):
                stats["single change"] += 1
                return A
        assert sorted(P(C, v) for v in S) == sorted(
            (1 << spare) ^ (1 << C[v]) for v in S
        )
        stats["obstruction"] += 1
        return None
    stats["ordered extension"] += 1
    for j in moves:
        x = X[j]
        lower = set(colors[:j])
        to_change = [x] + [z for z in order if z in sub[x] and orig[z] in lower]
        for z in to_change:
            C.pop(z)
        for z in to_change:
            available = (lower | {spare}) - {C[y] for y in G[z] if y in C}
            assert available
            C[z] = min(available)
    assert good(C)
    return C


def alternatives(G, A, S, T, r, order, d, spare):
    """Permitted changes on the second branch from Lemma 2."""
    Q = S & T
    orig = canonical(G, {v: A[v] for v in T}, order, {A[v] for v in T} | {d})
    C = {**A, **orig}
    assert not neighborhood(G, C, r)
    _, X = leaders(G, r, T, order, C, Q)
    for x in X[1:]:
        yield {**C, x: spare}
    if S == T:
        return
    (z,) = T - S
    extras = [v for v in order if v != r and C[v] == d and v in G[z]]
    if extras:
        for x in X[1:]:
            if x not in G[z]:
                assert extras[0] not in G[x]
                yield {**C, x: spare, extras[0]: spare}
    else:
        F = dict(C)
        for v in order:
            if C[v] == d:
                F[v] = spare
        for x in order:
            if x in G[r] and C[x] in {A[i] for i in Q}:
                yield {**F, x: d}


def solve(G, seed):
    k = len(seed)
    assert k >= 4
    seq, S, c, depth, sub, easy = rooted(G, seed)
    full = set(range(k + 2))
    pal = full - {k + 1}
    C = canonical(G, dict(zip(sorted(seed), range(k))), seq, pal)
    fail = [v for v in sorted(G) if not neighborhood(G, C, v)]
    if not fail:
        stats["canonical"] += 1
        return C
    f = fail[0]
    clique = next(S[x] | {x} for x in seq if f == x or f in S[x])
    seed = clique - {f}
    seq, S, c, depth, sub, easy = rooted(G, seed)
    depth_max = max(depth[x] for x in seq if not easy[x])
    w = next(
        t for t, L in c.items() if any(not easy[x] and depth[x] == depth_max for x in L)
    )
    group = c[w]
    bad = [x for x in group if x in fail]
    u = bad[0] if bad else next(x for x in group if not easy[x])
    B = S[u]
    order = [x for x in seq if x in sub[u]]

    def outside(removed):
        H = {v: G[v] - removed for v in G if v not in removed}
        R = solve(H, seed)
        check(H, R)
        return R

    if len(bad) >= 2:
        r = bad[1]
        T = S[r]
        A = outside(sub[u] | sub[r])
        free = sorted(full - {A[v] for v in B | T})
        spare = free[-1]
        d = free[0] if T == B else A[next(iter(B - T))]
        second = [x for x in seq if x in sub[r]]
        for H in alternatives(G, A, B, T, r, second, d, spare):
            if any(not neighborhood(G, H, v) for v in T - B):
                continue
            R = extend(G, H, B, u, order, sub, spare)
            if R is not None:
                stats["pair"] += 1
                return R
        raise AssertionError("all second-branch trials failed")
    if w is None:
        A = {v: j for j, v in enumerate(sorted(seed))}
        A = canonical(G, A, [v for v in seq if v not in sub[u]], pal)
        spare = k + 1
        stats["top"] += 1
    else:
        A = outside(sub[w])
        a, b = sorted(full - {A[v] for v in S[w]})
        A = canonical(G, A, [v for v in seq if v in sub[w] - sub[u]], full - {b})
        (z,) = S[w] - B
        spare = b
        if not neighborhood(G, A, z):
            A[w] = b
            spare = a
            stats["parent changed"] += 1
        assert all(A[v] != spare for v in G[w] if v in A)
        stats["parent"] += 1
    R = extend(G, A, B, u, order, sub, spare)
    assert R is not None
    return R


def new_clique(n):
    return {i: set(range(n)) - {i} for i in range(n)}


def attach(G, S):
    x = len(G)
    assert all(v in G[w] for v, w in combinations(S, 2))
    G[x] = set(S)
    for v in S:
        G[v].add(x)
    return x


def branch(G, S, parents):
    """Attach a canonically failing root. Each boundary vertex is dropped once."""
    r = attach(G, S)
    L = [S | {r}]
    for v, p in zip(sorted(S), parents):
        assert v in L[p]
        T = L[p] - {v}
        x = attach(G, T)
        L.append(T | {x})
    return r


def small_exhaustion():
    # Check all recursive first-drop orders on four named slots with
    # one new vertex per slot. Exterior parity vectors include all marks.
    k = 4
    S = set(range(k))
    derangements = [p for p in permutations(range(k)) if all(p[i] != i for i in S)]
    count = 0
    for parents in product(*(range(i + 1) for i in range(k))):
        G = new_clique(k)
        u = branch(G, S, parents)
        order, _, _, _, sub, _ = rooted(G, S)
        A = {i: i for i in S}
        pal = set(range(k + 1))
        C = canonical(G, A, order, pal)
        V, X = leaders(G, u, S, order, C, S)
        assert not neighborhood(G, C, u)
        for marks in product(range(-1, k + 1), repeat=k):
            m = dict(zip(V[1:], marks))
            m[u] = -1
            moves = choose_moves(G, V, X, m)
            if moves is None:
                assert set(marks) == set(range(1, k + 1))
                assert all(V[i] in G[X[m[V[i]]]] for i in range(1, k + 1))
            else:
                for v in V:
                    last = max((i for i in moves if v in G[X[i]]), default=-1)
                    assert last != m[v]
            count += 1
        for perm in derangements:
            want = {i: (1 << perm[i]) ^ (1 << (k + 1)) for i in S}
            offset = {v: neighborhood(G, C, v) ^ want[v] for v in S}
            result = extend(G, A, S, u, order, sub, k + 1, offset)
            if result is None:
                # The obstruction is necessary only. The routine can
                # decline an extension without asserting impossibility.
                assert all(want[i] & (1 << (k + 1)) for i in S)
            # Replace a blocked pattern by a single nonzero bit.
            # The obstruction then fails even though the marks do not change.
            offset[0] ^= 1 << (k + 1)
            assert extend(G, A, S, u, order, sub, k + 1, offset) is not None
    assert stats["single change"]
    print("Four-slot mark assignments with a failing root:", count)


def pair_checks():
    count = 0
    for k in (4, 5):
        S = set(range(k))
        T = set(range(k + 1)) - {k - 1}
        Q = sorted(S & T)
        # Exclude the parity pattern in the final, exchanged trials
        # of Lemma 2. Compare the projected permutation at every trial.
        for parents in product(*(range(i + 1) for i in range(k))):
            G = new_clique(k + 1)
            r = branch(G, T, parents)
            changes = []
            A = {i: i for i in range(k + 1)}
            order = list(range(k + 1, len(G)))
            C = canonical(G, A, order, set(range(k + 1)))
            for x in order:
                if x in G[r] and C[x] in Q:
                    changes.append(
                        tuple(
                            ((1 << C[x]) ^ (1 << (k - 1))) if v in G[x] else 0
                            for v in sorted(S)
                        )
                    )
            assert len(changes) == k - 1
            for p in permutations(sorted(S)):
                signature = tuple((1 << j) ^ t for j, t in zip(p, changes[0]))
                assert any(
                    sorted(t ^ y for t, y in zip(signature, D))
                    != [1 << i for i in sorted(S)]
                    for D in changes[1:]
                )
                count += 1
    print("Exchanged trials with a first permutation:", count)


def examples():
    gen = Random(60107)
    count = 0
    for k in range(4, 10):
        for j in range(160):
            G = new_clique(k + 1)
            base = set(range(k))
            cliques = [set(range(k + 1))]
            if j < 60:
                # A collection of branches with different drop orders.
                for t in range(1 + j % 4):
                    C = gen.choice(cliques)
                    B = C - {gen.choice(sorted(C))}
                    nodes = len(G)
                    branch(G, B, [gen.randrange(i + 1) for i in range(k)])
                    for x in range(nodes, len(G)):
                        cliques.append({v for v in G[x] if v < x} | {x})
            else:
                for _ in range(gen.randrange(1, 42)):
                    C = gen.choice(cliques)
                    S = C - {gen.choice(sorted(C))}
                    v = attach(G, S)
                    cliques.append(S | {v})
                if j % 2 == 0:
                    for _ in range(2):
                        C = gen.choice(cliques)
                        B = C - {gen.choice(sorted(C))}
                        branch(G, B, [gen.randrange(i + 1) for i in range(k)])
            C = solve(G, base)
            assert set(C.values()) <= set(range(k + 2))
            check(G, C)
            count += 1
    print("Full graphs checked with 4 <= k <= 9:", count)
    print("Routine calls:", sorted(stats.items()))
    assert all(
        stats[x] for x in ("ordered extension", "pair", "parent", "top", "obstruction")
    )


if __name__ == "__main__":
    small_exhaustion()
    pair_checks()
    examples()
