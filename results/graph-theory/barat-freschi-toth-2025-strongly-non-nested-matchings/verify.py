"""Construction and two independent finite tests for ordered matchings."""

from itertools import combinations


def example(h, kind, n):
    assert h >= 3 and n >= 3 * h
    edges = set(combinations(range(1, 2 * h + 1), 2))
    for j in range(1, h + 1):
        for u in [*range(1, h), 2 * h]:
            edges.add((u, 2 * h + j))
    if kind == "linear":
        for j in range(1, h + 1):
            edges.add((h, 2 * h + j))
        for u in range(h + 1, 2 * h - 1):
            edges.add((u, 2 * h + 1))
        surplus = h - 2
    else:
        for i in range(h // 2):
            for j in range(1, 2 * i + 2):
                edges.add((h + 2 * i, 2 * h + j))
        surplus = (h // 2) ** 2 - h
    for v in range(3 * h + 1, n + 1):
        for u in range(1, h + 1):
            edges.add((u, v))
    assert len(edges) == h * n + surplus
    return edges


def pairings(v):
    if not v:
        yield ()
        return
    for i in range(1, len(v)):
        for t in pairings(v[1:i] + v[i + 1 :]):
            yield ((v[0], v[i]),) + t


def crosses(e, f):
    a, b = e
    c, d = f
    return a < c < b < d or c < a < d < b


def strong(p):
    # Edges are sorted by left endpoint. Exclude nesting and
    # test transitivity of the crossing relation on distinct edges.
    if any(b > d for (a, b), (c, d) in combinations(p, 2)):
        return False
    return all(
        sum(crosses(e, f) for e, f in combinations(s, 2)) != 2
        for s in combinations(p, 3)
    )


def direct():
    edges = example(3, "linear", 9)
    total = patterns = present = 0
    for points in combinations(range(1, 10), 8):
        for p in pairings(points):
            total += 1
            if strong(p):
                patterns += 1
                assert not set(p) <= edges
            if set(p) <= edges:
                present += 1
    assert (total, patterns) == (945, 72)
    weak = ((1, 4), (2, 5), (3, 8), (6, 9))
    assert set(weak) <= edges and not strong(weak)
    assert all(b < d for (a, b), (c, d) in combinations(weak, 2))
    print(
        "Nine vertices:",
        len(edges),
        "edges,",
        present,
        "of",
        total,
        "four-edge matchings present.",
    )
    print("Strong patterns present: 0 of", patterns)


def optimum(n, edges):
    # Completed blocks end before a new crossing block starts.
    # At split c all left ends of the last block lie in [1,c].
    # A two-dimensional prefix maximum gives its best increasing chain.
    f = [0] * (n + 1)
    for c in range(1, n):
        f[c] = max(f[c], f[c - 1])
        prev = [0] * (n + 1)
        for i in range(1, c + 1):
            cur = [0] * (n + 1)
            for j in range(c + 1, n + 1):
                best = max(prev[j], cur[j - 1])
                if (i, j) in edges:
                    best = max(best, max(f[i - 1], prev[j - 1]) + 1)
                cur[j] = best
                f[j] = max(f[j], best)
            prev = cur
    return max(f)


if __name__ == "__main__":
    direct()
    count = 0
    for h in range(3, 41):
        for kind in ("linear", "quadratic"):
            for n in (3 * h, 3 * h + 5):
                assert optimum(n, example(h, kind, n)) == h
                count += 1
    print(
        "Maximum strong matching size equals h on all",
        count,
        "test graphs for 3 <= h <= 40.",
    )
