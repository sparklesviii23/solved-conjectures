"""Small cases for the induction, and the exact recurrence for small n."""

import sys
from functools import lru_cache
from itertools import combinations, pairwise, permutations, product


def edge(u, v):
    return min(u, v), max(u, v)


def path(seq):
    return frozenset(edge(i, j) for i, j in pairwise(seq))


def cycle(n):
    return path([*range(n), 0])


def adjacency(n, E):
    adj = [set() for _ in range(n)]
    for i, j in E:
        adj[i].add(j)
        adj[j].add(i)
    return adj


def theta(*lengths):
    E = frozenset()
    n = 2
    for length in lengths:
        E = E | path([0, *range(n, n + length - 1), 1])
        n += length - 1
    return n, E


C = cycle(7)
bad = [
    (4, cycle(4)),
    theta(2, 2, 2),
    (7, C),
    (7, cycle(4) | path([0, 4, 5, 6, 0])),
    (7, C | {(2, 5)}),
    (7, C | {(0, 3), (0, 4)}),
    (7, C | {(1, 5), (2, 6)}),
    (7, C | {(1, 5), (2, 6), (2, 5)}),
]


@lru_cache(None)
def bad_copies(n):
    return {
        frozenset(edge(p[a], p[b]) for a, b in E)
        for m, E in bad
        if n == m
        for p in permutations(range(n))
    }


def eligible(n, E):
    adj = adjacency(n, E)
    if min(map(len, adj)) < 2:
        return False
    remaining = set(range(n))
    while remaining:
        stack = [remaining.pop()]
        comp = []
        while stack:
            a = stack.pop()
            comp.append(a)
            for b in sorted(adj[a] & remaining):
                stack.append(b)
                remaining.remove(b)
        labels = {a: i for i, a in enumerate(comp)}
        F = frozenset(edge(labels[a], labels[b]) for a, b in E if a in labels)
        if F in bad_copies(len(comp)):
            return False
    return True


def dominating_masks(n, E):
    N = [sum(1 << x for x in S | {i}) for i, S in enumerate(adjacency(n, E))]
    return [s for s in range(1, 1 << n) if all(s & mask for mask in N)]


def bottleneck(n, E):
    ds = dominating_masks(n, E)
    for w in product(range(4), repeat=n):
        if all(5 * sum(w[i] for i in range(n) if s >> i & 1) > 2 * sum(w) for s in ds):
            return w
    raise AssertionError("no obstruction")


pairs = tuple(sum(1 << v for v in x) for x in combinations(range(5), 2))


def covers(n, E, weak=None, need=4):
    adj = adjacency(n, E)
    neighborhoods = [S | {i} for i, S in enumerate(adj)]
    order = sorted(range(n), key=lambda i: (len(neighborhoods[i]), i))
    labels = [0] * n

    def dfs(k):
        if k == n:
            return True
        i = order[k]
        for x in pairs if k else pairs[:1]:
            labels[i] = x
            for j in neighborhoods[i]:
                seen = 0
                free = 0
                for t in neighborhoods[j]:
                    seen |= labels[t]
                    free += not labels[t]
                if seen.bit_count() + 2 * free < (need if j == weak else 5):
                    break
            else:
                if dfs(k + 1):
                    return True
            labels[i] = 0
        return False

    return dfs(0)


def exceptions():
    tests = set()
    for n, E in bad:
        print(f"order {n}, edges {len(E)}, obstructing weights {bottleneck(n, E)}")
        for a in range(n):
            assert covers(n, E, a, 3 if n == 4 else 4)
        for e in combinations(range(n), 2):
            if e not in E:
                tests.add((n, E | {e}))
        adj = adjacency(n, E)
        for v, S in enumerate(adj):
            if len(S) == 2:
                tests.add((n + 1, E | {(u, n) for u in S}))
            for j in range(2, len(S) - 1):
                for left in combinations(sorted(S), j):
                    F = E
                    for u in left:
                        F = F - {edge(u, v)} | {(u, n)}
                    tests.add((n + 3, F | path([v, n + 1, n + 2, n])))
    tests.add(theta(3, 3, 4))
    tests.add(theta(2, 5, 5))
    done = 0
    for n, E in sorted(tests, key=lambda t: (t[0], sorted(t[1]))):
        if eligible(n, E):
            assert covers(n, E), (n, E)
            done += 1
    print(f"Single changes and two theta graphs, {done} eligible tests")


def paths():
    for length in (4, 5, 6):
        ends = {
            ((a & b).bit_count())
            for a in pairs[:1]
            for b in pairs
            if any(
                all((u | v | w) == 31 for u, v, w in zip(s, s[1:], s[2:]))
                for t in product(pairs, repeat=length - 1)
                for s in [(a, *t, b)]
            )
        }
        assert ends == {0, 1, 2}
    print("All endpoint intersection sizes for lengths 4, 5, 6")


def positive_coefficient(n, E, q):
    # Multiply the dominating-set polynomial. Only the support is needed.
    # A branch with a coordinate that cannot reach the target is discarded.
    masks = dominating_masks(n, E)
    steps = [tuple((s >> i) & 1 for i in range(n)) for s in masks]

    @lru_cache(None)
    def visit(t, left):
        if t == 0:
            return not any(left)
        for step in steps:
            if all(0 <= a - b < t for a, b in zip(left, step)) and visit(
                t - 1, tuple(a - b for a, b in zip(left, step))
            ):
                return True
        return False

    return visit(5 * q, (2 * q,) * n)


def exact(n):
    """Finite formula. The cost is exponential in n log n."""
    assert n >= 5
    pairs = list(combinations(range(n), 2))
    minimal = []
    for size in range(n, min(len(pairs), 2 * n) + 1):
        for edges in combinations(pairs, size):
            E = frozenset(edges)
            if eligible(n, E) and all(not eligible(n, E - {e}) for e in E):
                minimal.append(E)
    q = 1
    while not all(positive_coefficient(n, E, q) for E in minimal):
        q += 1
    return q


def paley(p):
    # The input is prime and is 3 modulo 4.
    squares = {x * x % p for x in range(1, p)}
    q = (p + 1) // 4
    rows = [{p} | {(i + x) % p for x in squares} for i in range(p)]
    all_positions = set(range(p + 1))
    signed = rows + [all_positions - row for row in rows]
    assert all(len(R) == 2 * q for R in signed)
    for i, j in combinations(range(2 * p), 2):
        assert len(signed[i] & signed[j]) == (0 if (i - j) % p == 0 else q)
    maximum = max(len(a & b & c) for a, b, c in combinations(signed, 3))
    assert 4 * maximum <= 3 * q
    print(f"Paley prime {p}, q={q}, largest triple intersection {maximum}")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        print(exact(int(sys.argv[1])))
    else:
        exceptions()
        paths()
        paley(43)
        paley(67)
        assert exact(5) == exact(6) == 1
        print("Exact recurrence: q(5) = q(6) = 1")
