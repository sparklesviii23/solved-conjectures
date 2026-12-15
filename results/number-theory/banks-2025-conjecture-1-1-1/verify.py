"""Examples with one and two orbits for the index-two subgroup."""

from itertools import permutations


def odd(g):
    return sum(a > b for i, a in enumerate(g) for b in g[i + 1:]) % 2


def check(pairs, n):
    counts = [[], []]
    for g, coset in pairs:
        counts[coset].append(sum(i == x for i, x in enumerate(g)))
    h, other = counts
    assert len(h) == len(other) and sum(h) + sum(other) == 2 * len(h)
    assert sum(other) <= len(other)
    if n % 2 == 0:
        assert 0 in other and any(k % 2 == 0 for k in other)
    print(n, len(h) + len(other), sum(h) // len(h), other.count(0))
    return other


print("degree, group order, subgroup orbits, outside derangements")
for n in (2, 4, 6, 8):
    check(((g, odd(g)) for g in permutations(range(n))), n)
    check(((tuple((x + a) % n for x in range(n)), a % 2) for a in range(n)), n)
    # A nonfaithful transitive action on n points.
    check(((tuple((x + a) % n for x in range(n)), b) for a in range(n) for b in (0, 1)), n)

assert set(check(((g, odd(g)) for g in permutations(range(3))), 3)) == {1}
print("Odd control: every transposition in S3 fixes one point.")
