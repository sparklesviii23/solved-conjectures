"""Finite checks for the orbit and compression arguments. Python standard library."""

from itertools import permutations, product
from math import gcd, isqrt
from random import Random


def mat(a, b):
    return tuple(
        tuple(sum(x * y for x, y in zip(row, col)) for col in zip(*b)) for row in a
    )


def unit(r):
    return tuple(tuple(int(i == j) for j in range(r)) for i in range(r))


def projective(a):
    flat = tuple(sum(a, ()))
    d = gcd(*flat)
    if next(x for x in flat if x) < 0:
        d = -d
    return tuple(x // d for x in flat)


def dihedral():
    a = ((3, -3), (1, 3))
    b = ((2, 3), (1, -2))
    t = unit(2)
    group = {}
    for j in range(6):
        w = mat(b, t)
        scalar = 7 * 12**j
        assert mat(w, w) == ((scalar, 0), (0, scalar))
        assert isqrt(scalar) ** 2 != scalar
        for g in (w, t):
            group[projective(g)] = g
        t = mat(a, t)
    assert projective(t) == projective(unit(2))
    assert len(group) == 12
    for g, h in product(group.values(), repeat=2):
        assert projective(mat(g, h)) in group
    for key, g in group.items():
        if key == projective(unit(2)):
            continue
        (u, v), (x, y) = g
        disc = (u - y) ** 2 + 4 * v * x
        assert disc < 0 or isqrt(disc) ** 2 != disc
    return len(group)


def compression(r, limit):
    count = 0
    for z in product(range(limit + 1), repeat=r * r):
        P = tuple(z[i : i + r] for i in range(0, r * r, r))
        if mat(P, P) != P:
            continue
        count += 1
        L = [i for i in range(r) if P[i][i]]
        for i, j in product(L, repeat=2):
            assert P[i][j] == (i == j)
        for i in range(r):
            if i not in L:
                assert not any(P[i]) or not any(row[i] for row in P)
            for j in range(r):
                assert P[i][j] == sum(P[i][t] * P[t][j] for t in L)
    return count


def matching(r):
    count = 0
    for z in product(range(2), repeat=r * r):
        if sum(z) <= r:
            continue
        P = tuple(z[i : i + r] for i in range(0, r * r, r))
        if not any(all(P[i][p[i]] for i in range(r)) for p in permutations(range(r))):
            continue
        count += 1
        T = unit(r)
        for _ in range(6):
            T = mat(T, P)
        # Permutations on three points have order dividing six.
        assert all(T[i][i] for i in range(r))
        assert any(T[i][j] for i in range(r) for j in range(r) if i != j)
    return count


def merge(n, rng):
    # Test the sums in the cyclic group Z/n, using vertex signs modulo four.
    m = 1 + 2 * n
    a = [rng.randrange(1, n)] * m + [rng.randrange(1, n) for _ in range(4)]
    signs = [rng.randrange(2)] * m + [rng.randrange(2) for _ in range(4)]
    N = len(a)
    eta = [[0] * N for _ in a]
    plus = rng.randrange(n)
    minus = (plus + signs[0]) % 2 + 2 * rng.randrange(n // 2)
    for i in range(N):
        for j in range(i + 1, N):
            if j < m:
                eta[i][j], eta[j][i] = plus, minus
            else:
                eta[i][j] = rng.randrange(n)
                eta[j][i] = (eta[i][j] + signs[i] * signs[j]) % 2 + 2 * rng.randrange(
                    n // 2
                )
    # Equal row sums are part of the vertex color in the Ramsey step.
    a[m] = 1
    common = rng.randrange(n)
    for i in range(m):
        eta[i][m] = (eta[i][m] + common - sum(x * y for x, y in zip(eta[i], a))) % n
        eta[m][i] = (eta[i][m] + signs[i] * signs[m]) % 2 + 2 * rng.randrange(n // 2)
    old = [sum(x * y for x, y in zip(row, a)) % n for row in eta]
    assert len(set(old[:m])) == 1
    out = [sum(eta[i][j] for i in range(m)) % n for j in range(m, N)]
    assert sum(x * y for x, y in zip(out, a[m:])) % n == old[0]
    for j in range(m, N):
        into = sum(eta[j][:m]) % n
        assert (into + out[j - m]) % 2 == signs[0] * signs[j]
        assert (into * a[0] + sum(x * y for x, y in zip(eta[j][m:], a[m:]))) % n == old[
            j
        ]


if __name__ == "__main__":
    print("Projective group order and minimum line orbit:", dihedral())
    print("Idempotent count matrices (3 by 3, entries 0 to 2):", compression(3, 2))
    print("Non-permutation patterns containing a matching (size 3):", matching(3))
    rng = Random(281)
    for n in range(2, 22, 2):
        for _ in range(20):
            merge(n, rng)
    print("Checked 200 modular vertex merges.")
