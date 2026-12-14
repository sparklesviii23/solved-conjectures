"""Computational part of the proof. A graph is a tuple of adjacency row masks."""

from itertools import combinations, combinations_with_replacement, permutations, product

if not __debug__:
    raise RuntimeError("Run the checker with assertions enabled")
PAIRS = [
    ((0, 112, 104, 84, 106, 86, 62), (26, 29, 26, 23, 111, 16, 16)),
    ((2, 49, 56, 4, 38, 22), (62, 1, 9, 5, 33, 17)),
    ((2, 53, 50, 48, 14, 14, 0), (26, 125, 2, 3, 3, 2, 2)),
    ((4, 12, 3, 34, 0, 8), (56, 4, 2, 1, 1, 1)),
    ((6, 57, 57, 38, 38, 30, 0), (48, 48, 48, 48, 47, 95, 32)),
    ((6, 97, 25, 116, 108, 90, 58), (98, 69, 74, 84, 104, 81, 63)),
    ((10, 5, 10, 5, 0), (16, 16, 16, 16, 15)),
    ((14, 1, 1, 49, 8, 8), (24, 4, 2, 33, 33, 24)),
    ((18, 21, 10, 36, 35, 24, 0), (2, 5, 98, 64, 32, 84, 44)),
    ((20, 0, 17, 48, 45, 24), (56, 4, 2, 33, 33, 25)),
    ((22, 37, 11, 20, 9, 2, 0), (96, 32, 32, 64, 64, 71, 57)),
    ((24, 0, 0, 33, 33, 24), (32, 32, 32, 32, 0, 15)),
    ((24, 0, 120, 5, 5, 4, 4), (2, 5, 122, 4, 4, 4, 4)),
    ((24, 0, 120, 69, 37, 20, 12), (44, 4, 35, 49, 8, 77, 32)),
    ((24, 120, 16, 19, 15, 2, 2), (26, 121, 32, 3, 3, 6, 2)),
    ((26, 25, 0, 67, 35, 16, 8), (0, 4, 122, 68, 36, 20, 12)),
    ((36, 36, 19, 0, 36, 19, 0), (64, 64, 64, 64, 64, 64, 63)),
    ((54, 29, 3, 18, 43, 17, 0), (30, 77, 11, 39, 1, 8, 2)),
    ((54, 37, 43, 20, 9, 7, 0), (26, 21, 26, 21, 15, 64, 32)),
    ((126, 13, 11, 7, 33, 17, 1), (14, 45, 43, 7, 64, 70, 48)),
]


def spectral_trace(G):
    n = len(G)
    assert all(0 <= g < 2**n and not (g >> i & 1) for i, g in enumerate(G))
    assert all(
        (g >> j & 1) == (h >> i & 1) for i, g in enumerate(G) for j, h in enumerate(G)
    )
    W = [[int(i == j) for j in range(n)] for i in range(n)]
    t = []
    for r in range(n):
        W = [
            [sum(W[k][j] for k in range(n) if g >> k & 1) for j in range(n)] for g in G
        ]
        t.append(sum(W[i][i] for i in range(n)))
    return t


def patterns(G, n):
    # All labelled induced n-vertex graphs in G, encoded by upper triangles.
    pairs = list(combinations(range(n), 2))
    return {
        sum(((G[p[i]] >> p[j]) & 1) << k for k, (i, j) in enumerate(pairs))
        for p in permutations(range(len(G)), n)
    }


def small():
    for G, H in PAIRS:
        assert spectral_trace(G) == spectral_trace(H)
    for n in range(3, 6):
        bad = set().union(*(patterns(G, n) ^ patterns(H, n) for G, H in PAIRS))
        full = (1 << (n * (n - 1) // 2)) - 1
        left = sorted(set(range(full + 1)) - bad)
        print(n, "remaining", left)
        if n == 3:
            assert left == [3, 5, 6, 7]
        elif n == 4:
            assert not left
        else:
            assert left == [full]


def exclude(D):
    # Minimum degree, missing degree, simultaneous switches.
    n = len(D)
    high = D[0]
    if D[-1] >= 3:
        return True
    if high >= 3 and high - 1 not in D:
        return True
    return any(min(D[h] * 2, D[h] + h) < high for h in range(1, high - 1))


def seq(n):
    # Use one degree orientation per complementary pair. Test every graph
    # of this degree sequence and both orientations in solve().
    for A in combinations_with_replacement(range(n), n):
        if sum(A) % 2:
            continue
        D = A[::-1]
        C = tuple(n - 1 - d for d in A)
        if D > C or exclude(D) or exclude(C):
            continue
        if n >= 8 and min(D[-1], C[-1]) > 0 and max(D[-1], C[-1]) == 2:
            continue
        yield D


def realize(D):
    # Choose every possible set of later neighbours of the next vertex.
    n = len(D)
    M = [0] * n

    def rec(i):
        if i == n:
            yield tuple(M)
            return
        need = D[i] - M[i].bit_count()
        if need < 0:
            return
        can = [j for j in range(i + 1, n) if D[j] > M[j].bit_count()]
        for B in combinations(can, need):
            for j in B:
                M[j] ^= 1 << i
                M[i] ^= 1 << j
            yield from rec(i + 1)
            for j in B:
                M[j] ^= 1 << i
                M[i] ^= 1 << j

    yield from rec(0)


def comp(G):
    return tuple(((1 << len(G)) - 1) ^ (1 << i) ^ g for i, g in enumerate(G))


def sig(G, T):
    return sorted((G[i] & T).bit_count() for i in range(len(G)) if T >> i & 1)


def survives(G, d, N):
    n = len(G)

    # Isomorphism implies the same ordered list of neighbor degree multisets.
    def code(G, N):
        return sorted(
            tuple(
                sorted(
                    (G[j] & N).bit_count() for j in range(len(G)) if G[i] & N & (1 << j)
                )
            )
            for i in range(len(G))
            if N >> i & 1
        )

    target = code(G, (1 << n) - 1)
    for omit in combinations(range(len(N)), len(N) - n):
        T = (1 << len(N)) - 1 - sum(1 << j for j in omit)
        if sig(N, T) == d and code(N, T) == target:
            return True
    return False


def solve(G):
    # A successful switch rules out all vertex deletions by an invariant.
    n = len(G)
    for H in (G, comp(G)):
        d = sorted(g.bit_count() for g in H)
        for v in range(n):
            B = [w for w in range(n) if H[v] >> w & 1]
            if len(B) < 3:
                continue
            for f in product(range(3), repeat=len(B)):
                if f[0] != 0 or 2 not in f or 1 not in f or f.index(2) < f.index(1):
                    continue
                N = [g & ~(1 << v) for g in H] + [0] * 3
                for w, c in zip(B, f):
                    for i in range(3):
                        if i != c:
                            N[n + i] |= 1 << w
                            N[w] |= 1 << (n + i)
                if not survives(H, d, N):
                    return True
    return False


small()
for n in range(6, 11):
    t = 0
    for d in seq(n):
        for G in realize(d):
            assert solve(G)
            t += 1
    print(n, "sorted realizations checked", t, flush=True)
