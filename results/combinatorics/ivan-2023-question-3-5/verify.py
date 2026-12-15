"""Finite consistency tests for the recurrence proof. No ergodic limit is tested."""

from itertools import combinations, product

# Coordinate order u, x, y, v, w. Each direction must fix its opponent.
A = (1, 0, 0, 1, -1)
B = (0, 1, 2, 1, 2)
for i, others, directions, exponents in [
    (0, ((1, 2), (3,), (4,)), ((1, 0), (1, -1), (2, 1)), (1, 1, 2)),
    (3, ((1, 2), (0,), (4,)), ((1, 0), (0, 1), (2, 1)), (1, 1, 3)),
    (4, ((1, 2), (0,), (3,)), ((1, 0), (0, 1), (1, -1)), (-1, 2, -3)),
]:
    assert abs(exponents[0]) == 1
    for fixed, (a, b), e in zip(others, directions, exponents):
        shifts = tuple(a * u + b * v for u, v in zip(A, B))
        assert shifts[i] == e != 0
        assert all(shifts[j] == 0 for j in fixed)
print("All nine invariance directions and target exponents agree.")


def test(z):
    # Equate exactly the symbols used in choosing the times.
    parent = {}

    def root(x):
        while parent.setdefault(x, x) != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def equate(x, y):
        parent[root(x)] = root(y)

    F = {0}
    for i, t in enumerate(z):
        for s in F:
            equate(("a", t + s), ("x", s))
            equate(("y", s - t), ("x", s))
            if i:
                equate(("x", s + t - z[i - 1]), ("y", s - z[i - 1]))
        if i:
            F |= {s + t - z[i - 1] for s in F}
    # Enumerate coefficients directly, independent of the update of F.
    terms = [z[0]] + [t - u for u, t in zip(z, z[1:])]
    assert min(terms) > 0
    count = 0
    for k in range(1, len(z) + 1):
        for a in product((1, 2), repeat=k):
            if a[0] == a[-1] == 1:
                arg = sum(v * w for v, w in zip(a, terms))
                assert root(("a", arg)) == root(("x", 0))
                count += 1
    return count


samples = list(combinations(range(1, 16), 6))
samples += [tuple(3**i for i in range(12))]
words = sum(map(test, samples))
print(f"{len(samples)} sequences of times, {words} coefficient words checked.")
pairs = set()
for n in range(1, 501):
    for h in range(1, (500 - n) // 4 + 1):
        m = n + 2 * h
        D = {n + j * h for j in range(5)}
        assert {n, m, 2 * m - n} <= D
        assert {2 * m, n + m} <= {2 * r for r in D}
        assert (n, m) not in pairs
        pairs.add((n, m))
print(f"{len(pairs)} distinct images of progressions in [1,500].")
