"""Finite exact checks for unilateral coverage and opposite reward signs."""

from fractions import Fraction as Q
from itertools import combinations, permutations, product


def second(law):
    return [
        [sum(p * z[i] * z[j] for p, z in law) for j in range(len(law[0][1]))]
        for i in range(len(law[0][1]))
    ]


def diff(law, ref):
    return [(p * q, tuple(x - y for x, y in zip(z, w))) for p, z in law for q, w in ref]


def covers(a, b, factor=16):
    A, B = second(a), second(b)
    D = [[factor * x - y for x, y in zip(s, t)] for s, t in zip(A, B)]
    for k in range(1, len(D) + 1):
        for I in combinations(range(len(D)), k):
            det = 0
            for J in permutations(I):
                c = (-1) ** sum(s > t for s, t in combinations(J, 2))
                for i, j in zip(I, J):
                    c *= D[i][j]
                det += c
            assert det >= 0


count = 0
for j in range(1, 33):
    r = Q(j, 128)
    q = r * r
    p = (1 - q) / 2

    def z(x, y):
        return 1, int(y != 0), Q(1) if (x, y) == (0, 2) else r * x

    mu = [(a, z(0, y)) for y, a in enumerate((p, p, q))]
    assert 1 - (1 - q) ** 2 <= 2 * q
    for s in (-1, 1):
        for x, y in product((-1, 0, 1), range(3)):
            if x != s and y != 0:
                continue
            u = [(1, z(x, y))]
            covers(mu, u)
            covers(diff(mu, mu), diff(u, mu))
            count += 1
    for x, y in product((-1, 0, 1), range(3)):
        assert sum((r - s * z(x, y)[-1]) / 2 for s in (-1, 1)) == r
print(count, "unilateral profiles checked in both covariance orders")
mu = [(Q(1, 2), (1, x)) for x in (-1, 1)]
for x, y in product((-1, 1), repeat=2):
    for w in (x, y):
        covers(mu, [(1, (1, w))], 2)
    covers(diff(mu, mu), diff([(1, (1, Q(x + y, 2)))], mu), 1)
    assert sum(2 - (1 + Q(s * (x - y), 2)) for s in (-1, 1)) == 2
print("4 action pairs checked for two-stage nonidentification")
