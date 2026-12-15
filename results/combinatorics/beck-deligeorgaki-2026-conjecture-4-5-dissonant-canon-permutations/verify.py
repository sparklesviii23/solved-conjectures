"""Finite checks for the tree orientation proof. Uses only Python's standard library."""

from collections import Counter
from itertools import pairwise, permutations, product
from math import comb


def cd(n):
    table = Counter({"": 1})
    for _ in range(1, n):
        new = Counter()
        for w, mul in table.items():
            new[w + "c"] += mul
            for i, ch in enumerate(w):
                new[w[:i] + ("d" if ch == "c" else "cd") + w[i + 1 :]] += mul
        table = new
    return table


def walk(w):
    vertices = [0]
    for j, ch in enumerate(w, 1):
        parent = vertices[-1]
        vertices.append(j)
        if ch == "d":
            vertices.append(parent)
    return vertices


def orders(w):
    # Every newly created vertex has exactly one older neighbor.
    for signs in product([-1, 1], repeat=len(w)):
        yield (0,) + tuple(i * signs[i - 1] for i in range(1, len(w) + 1))


def pattern(v):
    return tuple(int(x > y) for x, y in pairwise(v))


def patterns(n):
    actual = Counter(pattern(p) for p in permutations(range(n)))
    predicted = Counter()
    for w, mul in cd(n).items():
        v = walk(w)
        for order in orders(w):
            predicted[pattern([order[z] for z in v])] += mul
    assert actual == predicted


def extensions(m, n, mask):
    N = m * n
    prev = [0] * N
    for z in range(N):
        i, j = divmod(z, n)
        if i:
            prev[z] |= 1 << (z - n)
        if j and (i == m - 1 or mask >> (i * (n - 1) + j - 1) & 1):
            prev[z] |= 1 << (z - 1)

    def visit(seen, path):
        if len(path) == N:
            yield path
        for z in range(N):
            if not (seen >> z & 1) and not prev[z] & ~seen:
                yield from visit(seen | (1 << z), path + (z,))

    return list(visit(0, ()))


def polynomial(paths, labels):
    return Counter(sum(labels[a] > labels[b] for a, b in pairwise(w)) for w in paths)


def gamma(poly, d):
    v = poly.copy()
    g = []
    for j in range(d // 2 + 1):
        c = v[j]
        assert c >= 0
        g.append(c)
        for i in range(d - 2 * j + 1):
            v[i + j] -= c * comb(d - 2 * j, i)
    assert all(t == 0 for t in v.values())
    return g


def test_grid(m, n, mask):
    N = m * n
    paths = extensions(m, n, mask)
    direct = Counter()
    by_pattern = {}
    for p in permutations(range(n)):
        labels = [m * p[z % n] + z // n for z in range(N)]
        h = polynomial(paths, labels)
        assert by_pattern.setdefault(pattern(p), h) == h
        direct.update(h)
    total = Counter()
    for word, mul in cd(n).items():
        w = word + "c" * (m - 1)
        v = walk(w)
        on_tree = Counter()
        for order in orders(w):
            trace = [order[z] for z in v]
            labels = [(trace[z // n + z % n], z) for z in range(N)]
            steps = pattern(trace)
            h = polynomial(paths, labels)
            e = sum(steps[n - 1 :])
            base = by_pattern[steps[: n - 1]]
            assert h == Counter({i + e: c for i, c in base.items()})
            on_tree.update(h)
        gamma(on_tree, N - 1)
        total.update({i: c * mul for i, c in on_tree.items()})
    expected = Counter()
    for i, c in direct.items():
        for j in range(m):
            expected[i + j] += c * comb(m - 1, j)
    assert total == expected
    g = gamma(direct, m * (n - 1))
    if (m, n, mask) == (2, 3, 1):
        print("Example coefficients:", [direct[i] for i in range(5)], "gamma:", g)


def cut(k):
    # After fixing nonzero counts of F in k occurrences, record optional G
    # letters in the k+1 outside and intervening gaps. A common edge sign
    # governs all occurrences. Work with twice the average.
    counts = Counter()
    for bits in product([0, 1], repeat=2 * k):
        gaps = (
            (bits[0],)
            + tuple(bits[i] + bits[i + 1] for i in range(1, 2 * k - 1, 2))
            + (bits[-1],)
        )
        d = sum(bits[::2]) - sum(bits[1::2])
        for sign in [-1, 1]:
            counts[gaps, sign * d] += 1
    predicted = Counter()
    for gaps in product([0, 1], *[range(3)] * (k - 1), [0, 1]):
        p = sum(x == 1 for x in gaps[1:-1]) + int(gaps[0] != gaps[-1])
        factor = 2 if gaps[0] == gaps[-1] else 1
        for j in range(p + 1):
            predicted[gaps, 2 * j - p] = factor * comb(p, j)
    assert counts == predicted


if __name__ == "__main__":
    for n in range(1, 9):
        patterns(n)
        cut(n)
    print("Comparison words and simultaneous edge averages checked through 8.")
    count = 0
    for m, n in [
        (1, 1),
        (3, 1),
        (1, 4),
        (2, 2),
        (2, 3),
        (3, 2),
        (2, 4),
        (4, 2),
        (3, 3),
    ]:
        for mask in range(1 << ((n - 1) * (m - 1))):
            test_grid(m, n, mask)
            count += 1
    print(count, "grids checked by direct enumeration and by tree colorings.")
    print("The proof for arbitrary dimensions is in paper.tex.")
