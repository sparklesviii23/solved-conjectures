"""Independent finite tests for strong 1/k-majority edge colouring."""

from collections import Counter, defaultdict
from itertools import product


def lower_k2():
    # Enumerate possible positions of ONE colour, including the empty mask.
    edges = list(product(range(4), range(5)))
    adj = [
        sum(1 << j for j, (x, y) in enumerate(edges) if (x == u) != (y == v))
        for u, v in edges
    ]
    assert all(mask.bit_count() == 7 for mask in adj)
    sizes = Counter()
    for x in range(1 << 20):
        if all((x & mask).bit_count() <= 3 for mask in adj):
            sizes[x.bit_count()] += 1
    assert max(sizes) == 6 and 3 * max(sizes) < 20
    print("K(4,5). All 2^20 single-colour placements tested.")
    print("Admissible placements by size:", sorted(sizes.items()))


def edge(x, y):
    assert x != y
    return tuple(sorted((x, y)))


def example(k, a):
    # k odd. Pairwise disjoint perfect matchings on 2*k*(k+1)+2 points.
    # Subdivide disjoint edges with one common new vertex v.
    q = k + 1
    t = 2 * k * q + 2
    v = t
    g = {}
    occupied = set()
    for i in range(k * q):
        c = i // k
        matching = [edge(t - 1, i)] + [
            edge((i + j) % (t - 1), (i - j) % (t - 1)) for j in range(1, t // 2)
        ]
        assert len({x for e in matching for x in e}) == t
        split = (k + 1 if c == a else k - 1) // 2 if i % k == 0 else 0
        for e in matching:
            assert e not in g
            if split and not occupied.intersection(e):
                occupied.update(e)
                for x in e:
                    g[edge(x, v)] = c
                split -= 1
            else:
                g[e] = c
        assert split == 0
    x = next(u for (u, w), c in g.items() if w == v and c == a)
    return g, v, x


def test_relocation(k):
    q = k + 1
    small = []
    g = {}
    for a in range(2):
        part, v, x = example(k, a)
        delta = a * (v + 1)
        g.update({edge(i + delta, j + delta): c for (i, j), c in part.items()})
        small.append((v + delta, x + delta, a))

    # Join the two destination vertices by a two-edge switch in colour 2.
    (v, x, _), (w, y, _) = small

    def other(i):
        return next(
            a + b - i
            for (a, b), c in g.items()
            if i in (a, b) and c == 2 and v not in (a, b) and w not in (a, b)
        )

    h, j = other(x), other(y)
    del g[edge(x, h)], g[edge(y, j)]
    g[edge(x, y)] = g[edge(h, j)] = 2

    def colour_degrees():
        count = defaultdict(Counter)
        for (i, j), c in g.items():
            count[i][c] += 1
            count[j][c] += 1
        return count

    before = colour_degrees()
    for i, row in before.items():
        if i not in (v, w):
            assert all(row[c] == k for c in range(q))
    for root, dest, a in small:
        assert all(before[root][c] == (k + 1 if c == a else k - 1) for c in range(q))
        assert g[edge(root, dest)] == a
        g[edge(root, dest)] = (a + 1) % q
    after = colour_degrees()
    degree = {i: sum(row.values()) for i, row in after.items()}
    assert min(degree.values()) == k * k + 1
    assert after[x][1] == after[y][2] == k + 1
    for (i, j), c in g.items():
        for b in range(q):
            assert (
                k * (after[i][b] + after[j][b] - 2 * (b == c))
                <= degree[i] + degree[j] - 2
            )
    return len(g)


def check_bounds():
    for k in range(2, 501):
        n = k * k
        bound = n * (k - 1) + k
        assert max((n + 1) * (k - 1), (n + 1) * (k - 2) + 2 * (k + 1)) <= bound
        assert (k + 1) * bound < n * (n + 1)
        for d in range(k * k + 1, k * k + 5 * k + 2):
            f, s = divmod(d - 1, k)
            assert f >= k and d <= (k + 1) * f
            assert (d == (k + 1) * f) == (f == k and s == k - 1)
            if s == 0 and d >= f + 1 + k * (f - 1):
                assert f == k and d == k * k + 1


if __name__ == "__main__":
    lower_k2()
    check_bounds()
    print("Degree and counting formulas tested for k=2 through 500.")
    for k in (3, 5, 7, 9, 11, 13):
        print(f"k={k}: two adjacent destinations, {test_relocation(k)} edges checked.")
