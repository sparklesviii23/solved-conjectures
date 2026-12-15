"""Exact small checks for the block game and the comparison bound."""

from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, permutations
from math import comb, factorial
from collections import defaultdict


def components(n, edges):
    parts = [{i} for i in range(n)]
    for edge in edges:
        hit = [part for part in parts if part.intersection(edge)]
        parts = [part for part in parts if part not in hit] + [set().union(*hit)]
    return sorted(tuple(sorted(part)) for part in parts)


def finite(rows, d, t, q):
    """Best average number correct for a uniform row of the integer array."""
    n = len(rows[0])
    queries = list(map(set, combinations(range(n), t)))
    winners = [row.index(max(row)) for row in rows]
    assert all(sum(row) == 0 and row.count(max(row)) == 1 for row in rows)

    @lru_cache(None)
    def solve(edges, indices, left):
        result = max(sum(winners[i] == j for i in indices) for j in range(n))
        if left == 0 or result == len(indices):
            return result
        for query in queries:
            new = tuple(e for e in edges if not query.issuperset(e))
            if new == edges:
                continue
            blocks = components(n, new)
            classes = defaultdict(list)
            for i in indices:
                classes[tuple(sum(rows[i][j] for j in b) for b in blocks)].append(i)
            option = sum(solve(new, tuple(v), left - 1) for v in classes.values())
            result = max(result, option)
        return result

    return F(
        solve(tuple(combinations(range(n), d)), tuple(range(len(rows))), q), len(rows)
    )


def order_weight(sizes):
    """Probability that the blocks first appear in this order."""
    prob = F(1)
    for i, size in enumerate(sizes):
        prob *= F(size, sum(sizes[i:]))
    return prob


@lru_cache(None)
def compare(sizes):
    """Allow arbitrary binary refinements up to n-1 blocks."""
    n = sum(sizes)
    if len(sizes) == n - 1:
        # Count orders giving each possible winner, without the error formula.
        j = sizes.index(2)
        r = n - j
        if r == 2:
            return F(1, 2)
        return max(F(r - 2, r - 1), F(1, 2 * (r - 1)))
    best = F(0)
    for i, size in enumerate(sizes):
        for a in range(1, size // 2 + 1):
            value = F(0)
            total = F(0)
            for first in (a, size - a):
                for k in range(i + 1, len(sizes) + 1):
                    new = (
                        sizes[:i]
                        + (first,)
                        + sizes[i + 1 : k]
                        + (size - first,)
                        + sizes[k:]
                    )
                    prob = order_weight(new) / order_weight(sizes)
                    value += prob * compare(new)
                    total += prob
            assert total == 1
            best = max(best, value)
    return best


def target(n):
    if n == 3:
        return F(1, 2)
    if n % 2:
        return 1 - F(n - 1, n * (n - 2))
    return 1 - F(1, n - 1)


def cuts(x):
    n = len(x)
    w = x.index(max(x))
    for k in range(1, n):
        value = F()
        for block in combinations(range(n), k):
            diff = n * sum(x[i] for i in block) - k * sum(x)
            assert diff
            if (diff > 0) == (w in block):
                value += F(1, k if diff > 0 else n - k)
        assert value / comb(n, k) >= F(1, n - 1)


def matching_error(n):
    # A random pairing on the scores -10**i, best index 0.
    lost = 0
    for p in permutations(range(n)):
        pairs = list(zip(p[::2], p[1::2]))
        worst = max(pairs, key=lambda pair: sum(10**i for i in pair))
        lost += 0 in worst
    return F(lost, factorial(n))


for n in range(3, 11):
    assert compare((n,)) == target(n)
    if 4 <= n <= 8:
        assert 1 - matching_error(n) == target(n)
    for x in (
        [-(20**i) for i in range(n)],
        [20**i for i in range(n)],
        [(-20) ** i for i in range(n)],
    ):
        cuts(x)
    print("m =", n, "comparison value =", target(n))

for n in (3, 4):
    row = tuple(n * int(i == 0) - 1 for i in range(n))
    rows = sorted(set(permutations(row)))
    assert finite(rows, 2, 2, 0) == F(1, n)
    assert finite(rows, 2, 2, n - 2) == F(1, n)
    assert finite(rows, 2, 2, comb(n, 2)) == 1
    print("pair queries, m =", n, "distinct one-peak rows =", len(rows))

rows = [tuple(5 * int(i == j) - 1 for i in range(5)) for j in range(5)]
assert finite(rows, 3, 3, 5) == F(1, 5)
assert finite(rows, 3, 3, 6) == F(2, 5)
print("five one-peak rows, triple queries, budgets 5 and 6 passed")
