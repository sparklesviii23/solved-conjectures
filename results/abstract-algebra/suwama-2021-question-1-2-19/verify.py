"""Small integral lifts at single primes. No number field library required."""

from random import Random
from collections import Counter

rng = Random(161)
cases = Counter()


def multiply(A, B):
    return [[sum(a * b for a, b in zip(row, col)) for col in zip(*B)] for row in A]


def tr(A):
    return sum(row[i] for i, row in enumerate(A))


def cyclic(X, p):
    # The first n powers must be independent over the residue field.
    n = len(X)
    power = [[int(i == j) for j in range(n)] for i in range(n)]
    basis = {}
    for _ in range(n):
        v = [x % p for row in power for x in row]
        for j, r in basis.items():
            v = [(x - v[j] * y) % p for x, y in zip(v, r)]
        if not any(v):
            return False
        j = next(i for i, x in enumerate(v) if x)
        basis[j] = [(x * pow(v[j], -1, p)) % p for x in v]
        power = multiply(power, X)
    return True


def test(p, n, case):
    m, d = n - 1, n - 2
    B = [[rng.randrange(2 * p) for j in range(m)] for i in range(m)]
    t, b, z, s, I = 1, 0, 0, -1, 1
    if case == "content":
        I = p
        B = [[p * x for x in row] for row in B]
    if case == "scalar reduction":
        if n % p:
            return
        I, s = p, -p
        B = [[p * x + int(i == j) for j, x in enumerate(row)] for i, row in enumerate(B)]
    if case.startswith("T1") or case.startswith("T2"):
        t = p**rng.randint(1, 2)
        if case.endswith("S"):
            for i in range(m):
                for j in range(1, m):
                    B[i][j] = int(i == j)
            if case.startswith("T1"):
                z, s = 1, 1
            else:
                z, b, s = 1 + t, 1, 1
        elif case.startswith("T1"):
            B[d - 1][-1] = 1
            s = 1
        else:
            if p == 2:
                return
            B[0][-1] = 1 - sum(row[-1] for row in B[1:d])
            s = B[-1][-1]
            b, z = 1, 2 + t * s
    delta = z * b - t * s
    C = [[0] * m for _ in range(m)]
    for i in range(d - 1):
        C[i][i + 1] = 1
    C[d - 1][0], C[d - 1][-1] = z, t
    C[-1][0], C[-1][-1] = s, b
    x, power = [], B
    for _ in range(d):
        power = multiply(C, power)
        assert tr(power) % I == 0
        x.append(-tr(power) // I)
    last = -b * tr(power) + delta * tr(B)
    assert last % (I * t) == 0
    x.append(last // (I * t))
    X = [[0] * n] + [[u] + row for u, row in zip(x, C)]
    A = [[-tr(B), I] + [0] * (m - 1)] + [[I * rng.randrange(p)] + row for row in B]
    for _ in range(n):
        assert tr(A) == 0
        A = multiply(X, A)
    assert cyclic(X, p)
    cases[case] += 1


for p in (2, 3, 5, 7):
    for n in range(3, 9):
        for case in ("unit", "content", "scalar reduction", "T1G", "T1S", "T2G", "T2S"):
            for _ in range(6):
                test(p, n, case)
print(sum(cases.values()), "integral trace and modular cyclicity checks.")
print(sorted(cases.items()))
