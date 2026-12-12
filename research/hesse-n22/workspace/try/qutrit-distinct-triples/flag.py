"""Exact flag-slice polynomial and basis tests, standard library only."""

from fractions import Fraction as F
from itertools import permutations, product, combinations_with_replacement
from math import comb

Z = [
    19774066,
    -50954777,
    -20330214,
    -100000000,
    -12198523,
    -100000000,
    -100000000,
    100000000,
    100000000,
    42646408,
    18642734,
    -100000000,
    23734290,
    -78059182,
    100000000,
    61672556,
    -36368477,
    53890923,
    -18074997,
    10387643,
    21328446,
    30668649,
    -44440239,
    65857269,
    -20977214,
    -20570523,
    -86529244,
    100000000,
    84145881,
]
I = [[int(i == j) for j in range(3)] for i in range(3)]


def outer(v):
    return [[a * b for b in v] for a in v]


def mul(A, B):
    return [[sum(x * y for x, y in zip(r, c)) for c in zip(*B)] for r in A]


def tr(A, B):
    return sum(A[i][j] * B[j][i] for i, j in product(range(3), repeat=2))


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def mix(a, A, b, B):
    return [[a * x + b * y for x, y in zip(r, s)] for r, s in zip(A, B)]


def setup(u):
    u = F(u)
    d = 1 / (1 + u * u)
    P = [outer([0, 0, 1])] + [mix(d, outer([1, t, 0]), 0, I) for t in (u, -u)]
    O = mix(0, I, 0, I)
    Y = [[outer([1, 0, 0]), outer([0, 1, 0]), O, O]]
    for t in (u, -u):
        Y.append([O, O, mix(d, outer([t, -1, 0]), 0, I), P[0]])
    return P, Y


def objective(u):
    P, Y = setup(u)
    tot = [0] * 4
    for i, j, k in permutations(range(3)):
        A, B, C = P[i], P[j], P[k]
        x = tr(A, B)
        L = mix(1, C, F(1, 7), mix(1, mix(1, A, 1, B), -3, I))
        scal = [tr(f, L) for f in (A, B, mul(A, B))]
        ops = [L, mul(B, L), mul(mul(B, A), L)]
        for t, y in enumerate(Y[i]):
            if not any(map(any, y)):
                continue
            base = [tr(y, M) * s for M in (I, B) for s in scal] + [
                tr(y, M) for M in ops
            ]
            row = [tr(I, y) * (x - F(1, 4)), tr(y, B) - tr(y, I) * F(3, 8)]
            vals = [b * (2 * x - 1) ** p for p in range(3) for b in base] + row
            tot[t] += dot(Z, vals) / F(10**8)
    return tot


def test(u, idx, v=F(3001, 4000)):
    # normal n, two in-plane labels i,j at orthogonal directions
    n, i, j, a, b = idx
    P, Y = setup(u)
    if n == 3:
        # x=i/1000, y=j/1000, w=a/b
        x, y, w = F(i, 1000), F(j, 1000), F(a, b)
        assert x >= 0 and y >= 0 and x + y <= 1 and w * w <= (1 - x) * (1 - y)
        ef = [[x, 0, 0], [0, y, 0], [0, 0, 1 - x - y]]
        ep = [[1 - x, w, 0], [w, 1 - y, 0], [0, 0, x + y]]
        return [
            tr(A, ef) + tr(B, ep) - (1 - v) / 3 * (tr(A, I) + 2 * tr(B, I))
            for A, B in zip(Y[0], Y[1])
        ]
    R = mix(F(1, a * a + b * b), outer([a, b, 0]), 0, I)
    S = mix(1, mix(1, I, -1, P[0]), -1, R)
    return [
        tr(A, P[0])
        + tr(B, R)
        + tr(C, S)
        - (1 - v) / 3 * (tr(A, I) + tr(B, I) + tr(C, I))
        for A, B, C in zip(Y[n], Y[i], Y[j])
    ]


def poly(values):
    # Newton forward interpolation at integers 0..degree
    co = [0] * len(values)
    basis = [1]
    a = values
    for i in range(len(values)):
        for j, f in enumerate(basis):
            co[j] += f * a[0]
        a = [y - x for x, y in zip(a, a[1:])]
        basis = [F(y - i * x, i + 1) for x, y in zip(basis + [0], [0] + basis)]
    return co


def polynomials():
    data = [[v * (1 + t * t) ** 9 for v in objective(t)] for t in range(19)]
    return [poly(col) for col in zip(*data)]


def bernstein(p, l, h):
    n = len(p) - 1
    a = [
        sum(p[j] * comb(j, i) * l ** (j - i) for j in range(i, n + 1)) * (h - l) ** i
        for i in range(n + 1)
    ]
    return [
        sum(a[i] * F(comb(k, i), comb(n, i)) for i in range(k + 1))
        for k in range(n + 1)
    ]


def net(P, l, h, weights):
    co = [p.copy() for p in P]
    for idx, weight in weights:
        assert (
            weight >= 0
            and len(idx) == 5
            and (idx[0] == 3 or all(0 <= i <= 2 for i in idx[:3]))
        )
        data = [[v * (1 + t * t) for v in test(t, idx)] for t in range(3)]
        for p, col in zip(co, zip(*data)):
            for j, c in enumerate(poly(col)):
                for k in range(9):
                    p[j + 2 * k] -= weight * c * comb(8, k)
    return [min(bernstein(p, l, h)) for p in co]
