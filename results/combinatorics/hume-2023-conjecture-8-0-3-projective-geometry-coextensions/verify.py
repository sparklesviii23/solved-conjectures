"""Finite checks for the basis hypergraph and the random-order proof."""

from collections import Counter, defaultdict
from itertools import combinations, permutations, product
from math import exp, factorial, isclose, log, prod


def projective(n, q):
    # Prime fields only. Normalize the leading nonzero coordinate to one.
    pts = [
        (0,) * j + (1,) + a
        for j in range(n)
        for a in product(range(q), repeat=n - j - 1)
    ]

    def independent(b):
        rows = [list(pts[x]) for x in b]
        for j in range(n):
            i = next((i for i in range(j, n) if rows[i][j]), None)
            if i is None:
                return False
            rows[j], rows[i] = rows[i], rows[j]
            for i in range(j + 1, n):
                f = rows[i][j] * pow(rows[j][j], -1, q)
                rows[i] = [(x - f * y) % q for x, y in zip(rows[i], rows[j])]
        return True

    bases = {b for b in combinations(range(len(pts)), n) if independent(b)}
    expected = prod(q**n - q**i for i in range(n)) // (factorial(n) * (q - 1) ** n)
    assert len(bases) == expected
    edges = [
        frozenset(combinations(c, n))
        for c in combinations(range(len(pts)), n + 1)
        if all(b in bases for b in combinations(c, n))
    ]
    deg = Counter(b for e in edges for b in e)
    assert set(deg) == bases and set(deg.values()) == {(q - 1) ** (n - 1)}
    assert (
        len({frozenset(pair) for e in edges for pair in combinations(e, 2)})
        == len(edges) * n * (n + 1) // 2
    )
    print(
        f"PG({n - 1},{q}) bases {len(bases)}, spanning circuits {len(edges)}, degree {deg.most_common(1)[0][1]}"
    )
    return edges


def orders(edges):
    """Enumerate all ordered matchings within each nonempty size."""
    k = len(edges[0])
    inds = list(range(len(edges)))
    vertices = set().union(*edges)
    for s in range(1, len(vertices) // k + 1):
        good = [
            a
            for a in combinations(inds, s)
            if len(set().union(*(edges[e] for e in a))) == s * k
        ]
        if not good:
            break
        histories = [p for a in good for p in permutations(a)]
        prefixes = {(): histories}
        b = {(): [0.0] * len(edges)}
        z = {(): {v: 0.0 for v in vertices}}
        crossed = {(): set()}
        total = 0.0
        for i in range(s):
            r = s - i
            survive = [0.0] * len(edges)
            heavy = 0.0
            nxt = defaultdict(list)
            for pre, paths in prefixes.items():
                mass = len(paths) / len(histories)
                count = Counter(p[i] for p in paths)
                q = [count[e] * r / len(paths) for e in inds]
                h = {v: sum(q[e] / r for e in inds if v in edges[e]) for v in vertices}
                m = [sum(q[f] / r for f in inds if edges[f] & edges[e]) for e in inds]
                tier = crossed[pre] | {e for e in inds if q[e] >= 1 / k}
                heavy += mass * len(tier)
                for e in inds:
                    assert (
                        abs(m[e] - sum(h[v] for v in edges[e]) + (k - 1) * q[e] / r)
                        < 1e-10
                    )
                    if all(not edges[e] & edges[f] for f in pre):
                        survive[e] += mass * exp(b[pre][e])
                    if q[e]:
                        total += mass * (q[e] / r) * log(1 / q[e])
                        child = pre + (e,)
                        b[child] = [x + y for x, y in zip(b[pre], m)]
                        z[child] = {v: z[pre][v] + h[v] for v in vertices}
                        crossed[child] = tier
                        if e not in tier:
                            assert (
                                sum(z[pre][v] for v in edges[e]) - b[pre][e]
                                <= (k - 1) / k * sum(1 / (s - j) for j in range(i))
                                + 1e-10
                            )
                for p in paths:
                    nxt[p[: i + 1]].append(p)
            assert max(survive) <= 1 + 1e-10 and heavy <= s * k + 1e-10
            prefixes = nxt
        assert isclose(total, log(len(good)), abs_tol=1e-10)
        print(f"size {s}, matchings {len(good)}, orders {len(histories)}")


if __name__ == "__main__":
    for n, q in [(2, 3), (2, 5), (3, 3), (3, 5)]:
        edges = projective(n, q)
        if n == 2:
            orders(edges)
