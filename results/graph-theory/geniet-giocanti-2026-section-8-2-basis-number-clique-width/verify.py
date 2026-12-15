"""Check the transfer of binary cycle spaces on labelled graphs."""

from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations, pairwise


@lru_cache(None)
def trees(lo, hi):
    if hi - lo == 1:
        return (lo,)
    return tuple(
        (a, b) for i in range(lo + 1, hi) for a in trees(lo, i) for b in trees(i, hi)
    )


def edge(a, b):
    return (min(a, b), max(a, b))


def check(n, edges, tree):
    bits = {e: 1 << i for i, e in enumerate(edges)}
    nbrs = [set() for _ in range(n)]
    for a, b in edges:
        nbrs[a].add(b)
        nbrs[b].add(a)
    links = Counter()
    squares = []
    loads = Counter()
    image = list(range(n))
    H = set()

    def visit(t):
        if type(t) == int:
            return {t}, [[t]]
        left, L = visit(t[0])
        right, R = visit(t[1])
        part = left | right
        merged = defaultdict(list)
        for A in L:
            for B in R:
                if B[0] in nbrs[A[0]]:
                    assert all(v in nbrs[u] for u in A for v in B)
                    H.add(edge(A[0], B[0]))
        for A in L + R:
            X = tuple(sorted(nbrs[A[0]] - part))
            D = merged[X]
            if D:
                a, b = D[-1], A[0]
                links.update([a, b])
                if X:
                    w = len(image)
                    image.append(X[0])
                    H.update([edge(a, w), edge(w, b)])
                for x, y in pairwise(X):
                    square = [edge(a, x), edge(x, b), edge(b, y), edge(y, a)]
                    loads.update(square)
                    squares.append(sum(bits[e] for e in square))
            D.extend(A)
        return part, list(merged.values())

    visit(tree)
    assert max(links.values(), default=0) <= 2
    assert max(loads.values(), default=0) <= 8
    preimages = Counter(edge(image[a], image[b]) for a, b in H)
    assert max(preimages.values(), default=0) <= 5

    # Store a path to the component root as its image in the original graph.
    roots = list(range(len(image)))
    path = [0] * len(image)

    def find(v):
        x = 0
        while roots[v] != v:
            x ^= path[v]
            v = roots[v]
        return v, x

    generators = squares.copy()
    for a, b in sorted(H):
        ra, x = find(a)
        rb, y = find(b)
        z = x ^ y ^ bits[edge(image[a], image[b])]
        if ra == rb:
            generators.append(z)
        else:
            roots[ra] = rb
            path[ra] = z

    # The binary incidence rank gives the cycle-space dimension independently.
    def rank(rows):
        pivots = {}
        for x in rows:
            while x:
                i = x.bit_length()
                if i not in pivots:
                    pivots[i] = x
                    break
                x ^= pivots[i]
        return len(pivots)

    incidence = [(1 << a) ^ (1 << b) for a, b in edges]
    for g in generators:
        boundary = 0
        while g:
            boundary ^= incidence[g.bit_length() - 1]
            g ^= 1 << (g.bit_length() - 1)
        assert not boundary
    assert rank(generators) == len(edges) - rank(incidence)


def main():
    for n in range(1, 7):
        pairs = list(combinations(range(n), 2))
        shapes = trees(0, n)
        if n == 6:
            shapes = shapes[:1]
        for mask in range(1 << len(pairs)):
            E = [e for i, e in enumerate(pairs) if mask >> i & 1]
            for t in shapes:
                check(n, E, t)
        print(f"n={n} graphs={1 << len(pairs)} ordered tree shapes={len(shapes)}")
    for n in [12, 26, 48]:
        tree = 0
        for i in range(1, n):
            tree = (tree, i)
        check(n, list(combinations(range(n), 2)), tree)
        check(n, [(a, b) for a, b in combinations(range(n), 2) if (a + b) % 2], tree)
        print(f"n={n} complete and balanced complete bipartite graphs")


if __name__ == "__main__":
    main()
