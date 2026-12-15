"""Exact finite checks for the spectral balancing and zero-one lift."""

from fractions import Fraction as F
from collections import Counter
from itertools import combinations, product
from math import comb


def balanced(values):
    pos = [x for x in values if x > 0]
    neg = [-x for x in values if x < 0]
    assert sum(pos) == sum(neg)
    cuts = set()
    for parts in (pos, neg):
        s = 0
        cuts.add(0)
        for t in parts:
            s += t
            cuts.add(s)
    cuts = sorted(cuts)
    out = []

    def split(root, pieces):
        if len(pieces) == 1:
            out.append((root, -root, 0))
            return
        pieces = sorted(pieces, reverse=True)
        a = []
        while 3 * sum(a) < abs(root):
            a.append(pieces[len(a)])
        b = pieces[len(a) :]
        sign = 1 if root > 0 else -1
        u, v = sign * sum(a), sign * sum(b)
        assert v and u + v == root
        out.append((root, -u, -v))
        if len(a) > 1:
            split(u, a)
        if len(b) > 1:
            split(v, b)

    for sign, parts in ((1, pos), (-1, neg)):
        s = 0
        for t in parts:
            pieces = [y - x for x, y in zip(cuts, cuts[1:]) if s <= x < y <= s + t]
            split(sign * t, pieces)
            s += t
    assert all(sum(a) == 0 for a in out)
    assert sum(x * x for a in out for x in a) <= 6 * sum(x * x for x in values)
    residual = Counter(x for a in out for x in a if x)
    residual.subtract(x for x in values if x)
    assert all(t >= 0 and residual[-x] == t for x, t in residual.items())


def lifting(edges):
    # Every old vertex has four independent bits, one for each possible neighbor.
    N = 80
    A = [[0] * N for _ in range(N)]
    for x, y in edges:

        def bit(z, other, word):
            return word >> (other - (other > z)) & 1

        for i, j in product(range(16), repeat=2):
            if bit(x, y, i) == bit(y, x, j):
                A[16 * x + i][16 * y + j] = A[16 * y + j][16 * x + i] = 1

    def times(a, b):
        c = [[0] * N for _ in range(N)]
        for i, row in enumerate(a):
            for k, v in enumerate(row):
                if v:
                    for j, w in enumerate(b[k]):
                        c[i][j] += v * w
        return c

    B = times(A, A)
    D = times(B, B)
    H = times(D, B)
    assert all(
        H[i][j] - 320 * D[i][j] + 16384 * B[i][j] == 0
        for i, j in product(range(N), repeat=2)
    )
    assert sum(B[i][i] for i in range(N)) == 2 * 16**2 + 8 * 8**2
    assert sum(D[i][i] for i in range(N)) == 2 * 16**4 + 8 * 8**4
    # Both matrices are bipartite, so the two signs have equal multiplicity.
    return sorted(map(sum, A))


def main():
    count = 0
    for v in product(range(-4, 5), repeat=4):
        balanced(v + (-sum(v),))
        count += 1
    print(count, "zero-sum lists split into triples with a squared-norm bound")
    for a in range(1, 7):
        S = list(combinations(range(7), a))
        p = F(a, 7)
        for i, j in product(range(7), repeat=2):
            v = sum(((i in s) - p) * ((j in s) - p) for s in S) / comb(7, a)
            assert v == (1 if i == j else -F(1, 6)) * p * (1 - p)
    print("294 exact covariance entries across six densities")
    # Weighted stars have spectra determined by their squared weight sums.
    for weights in ((1, 4, 4), (2, 2, 5)):
        assert sum(weights) == 9 and sum(z * z for z in weights) == 33
        mult = [294 * F(z, 7) * (1 - F(z, 7)) for z in weights]
        assert sum(mult) == 180 and all(m % 6 == 0 for m in mult)
        print(weights, "over 7 gives signed multiplicities", list(map(int, mult)))
    d = lifting([(0, 1), (1, 2), (2, 3), (3, 0)])
    e = lifting([(0, 1), (0, 2), (0, 3), (0, 4)])
    assert d != e
    print(
        "Two 80-vertex lifts have different degree lists and spectrum +/-16, 4 copies of +/-8 and 70 zeros."
    )


if __name__ == "__main__":
    main()
