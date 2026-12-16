"""Independent checks for determinant sums and trace signatures. Standard library."""

from itertools import combinations, pairwise, product
from random import Random


def det(columns, b=None):
    """Fraction-free elimination, with the input transposed."""
    n = len(columns)
    if b is None:
        b = [0] * n
    a = [[x - y for x, y in zip(v, b)] for v in columns]
    old = 1
    sign = 1
    for i in range(n - 1):
        for j in range(i, n):
            if a[j][i]:
                break
        else:
            return 0
        if j != i:
            a[i], a[j] = a[j], a[i]
            sign = -sign
        for row in a[i + 1 :]:
            for col in range(i + 1, n):
                row[col] = (row[col] * a[i][i] - row[i] * a[i][col]) // old
        old = a[i][i]
    return sign * a[-1][-1]


def neg(v):
    return tuple(-t for t in v)


def facets(V, symmetric):
    d = len(V[0])
    for F in combinations(range(len(V)), d):
        signs = product((-1, 1), repeat=d) if symmetric else [(1,) * d]
        for word in signs:
            W = [V[i] if s == 1 else neg(V[i]) for i, s in zip(F, word)]
            D = det(W)
            assert D
            other = [V[i] for i in range(len(V)) if i not in F]
            if symmetric:
                other.extend([neg(x) for x in other])
            side = D if symmetric else det(W, other[0])
            assert side
            for b in other:
                val = det(W, b)
                assert val
                if val * side < 0:
                    break
            else:
                yield W, side


def placing(V, symmetric):
    """Insert one point or one opposite pair at a time."""
    d = len(V[0])
    if symmetric:
        start = d
        total = 2**d
    else:
        start = d + 1
        total = abs(det(V[:d], V[d]))
    for j in range(start, len(V)):
        for W, side in facets(V[:j], symmetric):
            val = det(W, V[j])
            if val * side < 0:
                total += abs(val) * (2 if symmetric else 1)
    return total


def test_volumes():
    rng = Random(3231)
    count = 0
    for d, k in [(2, 1), (3, 2), (4, 3), (5, 3), (5, 4)]:
        for i in range(3):
            V = [tuple(int(i == j) for j in range(d)) for i in range(d)]
            V += [
                tuple(rng.randrange(-(10**6), 10**6) for j in range(d))
                for _ in range(k)
            ]
            for symmetric in (False, True):
                apex = None if symmetric else V[0]
                value = sum(abs(det(W, apex)) for W, _ in facets(V, symmetric))
                assert value == placing(V, symmetric) > 0
                count += 1
    print("Normalized volumes checked by two decompositions:", count)


def test_trace():
    # For A=R[x]/(x^3-x), the roots are -1,0,1. Compute the trace
    # form from multiplication, then use the characteristic coefficients.
    count = 0
    for a, b, c in product(range(-4, 5), repeat=3):

        def power(r):
            return 3 if r == 0 else 2 if r % 2 == 0 else 0

        def term(r, a=a, b=b, c=c):
            return a * power(r) + b * power(r + 1) + c * power(r + 2)

        H = [[term(i + j) for j in range(3)] for i in range(3)]
        coeff = [
            1,
            -sum(H[i][i] for i in range(3)),
            sum(H[i][i] * H[j][j] - H[i][j] ** 2 for i, j in combinations(range(3), 2)),
            -det(H),
        ]

        def var(L):
            v = [x for x in L if x]
            return sum(x * y < 0 for x, y in pairwise(v))

        sig = var(coeff) - var([x * (-1) ** i for i, x in enumerate(coeff)])
        vals = [a + b * x + c * x * x for x in (-1, 0, 1)]
        assert sig == sum((v > 0) - (v < 0) for v in vals)
        count += 1
    print("Trace signatures for quadratic weights:", count)


if __name__ == "__main__":
    test_volumes()
    test_trace()
