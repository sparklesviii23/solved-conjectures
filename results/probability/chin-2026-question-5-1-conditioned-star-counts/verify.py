"""Small exact checks for the star count argument. No asymptotic inference."""

from collections import Counter
from itertools import combinations, permutations
from math import comb


def degrees(n, edges):
    result = [0] * n
    for i, j in edges:
        result[i] += 1
        result[j] += 1
    return result


def stars(d, r):
    return sum(comb(k, r) for k in d)


def cumulative(hist):
    out = []
    s = 0
    for x in hist:
        s += x
        out.append(s)
    return out


def exhaustive(n, r):
    # Weights are proportional to (2/3)^|E|. Keep a common denominator.
    pairs = list(combinations(range(n), 2))
    N = len(pairs)
    max_stars = n * comb(n - 1, r)
    size = max_stars + 1
    total = [0] * size
    marked = [0] * size
    incoming = [0] * size
    outgoing = [0] * size
    high = [[0] * size for _ in range(n)]
    edge_checks = 0
    for mask in range(1 << N):
        edges = {e for j, e in enumerate(pairs) if mask >> j & 1}
        d = degrees(n, edges)
        w = stars(d, r)
        wt = 2 ** len(edges) * 3 ** (N - len(edges))
        total[w] += wt
        marked[w] += len(edges) * wt
        for k in range(1, max(d) + 1):
            high[k][w] += wt
        for i, j in pairs:
            if (i, j) in edges:
                # The degree cutoff for marking is checked BEFORE adding.
                if d[i] <= r + 1 and d[j] <= r + 1:
                    incoming[w] += wt
                continue
            if max(d[i], d[j]) > r:
                continue
            dw = comb(d[i], r - 1) + comb(d[j], r - 1)
            assert stars(degrees(n, edges | {(i, j)}), r) == w + dw
            assert dw <= 2 * r
            outgoing[w] += wt
            edge_checks += 1
    assert sum(total) == 5**N
    assert 2 * sum(outgoing) == 3 * sum(incoming)
    Z = cumulative(total)
    M = cumulative(marked)
    O = cumulative(outgoing)
    I = cumulative(incoming)
    for s in range(size):
        s2 = min(max_stars, s + 2 * r)
        assert 2 * O[s] <= 3 * I[s2] <= 3 * M[s2]
    inequalities = 0
    for k in range(1, n):
        h = cumulative(high[k])
        for s in range(size):
            shift = s - comb(k, r)
            previous = Z[shift] if shift >= 0 else 0
            assert h[s] * 3**k <= n * comb(n - 1, k) * 2**k * previous
            inequalities += 1
    return edge_checks, inequalities


def hub(r):
    # Two (r+1)-cliques and k+1 isolated vertices. Create one k-star.
    k = r + 1
    n = 3 * k + 1
    edges = set(combinations(range(k), 2)) | set(combinations(range(k, 2 * k), 2))
    isolated = set(range(2 * k, n))
    old = stars(degrees(n, edges), r)
    length = (k + 1) // 2
    multiplicities = Counter()
    for removed in permutations(sorted(edges), length):
        if len(set().union(*map(set, removed))) != 2 * length:
            continue
        reduced = edges - set(removed)
        assert old - stars(degrees(n, reduced), r) == 2 * length
        for v in sorted(isolated):
            extra = {tuple(sorted((v, w))) for w in isolated - {v}}
            after = reduced | extra
            d = degrees(n, after)
            assert [i for i in range(n) if d[i] >= k] == [v]
            assert stars(d, r) == old - 2 * length + comb(k, r) <= old
            identified = {e for e in after if v in e}
            assert identified == extra
            assert (after - identified) | set(removed) == edges
            multiplicities[frozenset(after)] += 1
    assert multiplicities
    assert max(multiplicities.values()) <= 4**k * comb(n, 2) ** length
    return sum(multiplicities.values()), len(multiplicities)


for r in [2, 3, 4]:
    tests = [exhaustive(n, r) for n in range(r + 1, 7)]
    edge, inequalities = map(sum, zip(*tests))
    num = sum(2 ** comb(n, 2) for n in range(r + 1, 7))
    paths, outputs = hub(r)
    print(
        f"r={r}: {num} graphs, {edge} edge additions, {inequalities} threshold bounds"
    )
    print(f"     {paths} ordered hub constructions, {outputs} distinct outputs")
