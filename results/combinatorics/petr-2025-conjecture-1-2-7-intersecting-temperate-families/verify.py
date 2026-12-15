"""Exact finite checks of identities in the proof. No asymptotic inference."""

from fractions import Fraction as Q
from itertools import combinations
from math import comb
from random import Random


def subsets(n, k):
    return [sum(1 << j for j in c) for c in combinations(range(n), k)]


def pairs(n):
    return [((1 << i) | (1 << j)) for i in range(n) for j in range(i)]


def lightning(k):
    n = 2 * k
    F = set()
    for r in range(k, k + 3):
        F.update(x for x in subsets(n, r) if (r == k + 1 or (r == k) == bool(x & 1)))
    assert len(F) == comb(n, k) // 2 + comb(n, k + 1) + comb(n - 1, k + 2)
    for x in F:
        if x.bit_count() == k:
            assert x & 1
        assert all(x & y for y in F)
        assert sum(x & y == y for y in F) <= x.bit_count() + 1
    return len(F)


def spectral(k):
    a = Q(k, k + 2)
    lam = 2 * a - 1
    c = lam * Q(k * k, (k - 1) ** 2)
    for i in range(k + 1):
        m = i * (2 * k + 1 - i)
        sigma = 1 - Q(m, k * (k + 1))
        value = sigma * (1 - Q(m, (k + 2) * (k - 1)))
        if i == 0:
            assert value == 1
        elif i == 1:
            assert value == lam
        else:
            assert 0 <= value <= lam
        if i:
            assert lam - value >= c * Q(m - 2 * k, k * k) ** 2
    assert 4 * (k - 1) <= k * (k + 1)


def disjoint(n):
    edges = pairs(n)
    N = len(edges)
    total = N * comb(n - 2, 2)
    for bits in range(1 << N):
        marked = [e for i, e in enumerate(edges) if bits >> i & 1]
        m = len(marked)
        deg = [sum(e >> i & 1 for e in marked) for i in range(n)]
        count = sum(1 for e in marked for g in marked if not e & g)
        assert count == m * m + m - sum(x * x for x in deg)
        assert count * N * N <= m * m * total + m * N * (N - m)
        one = two = 0
        for e in marked:
            z = sum(deg[i] >= 2 for i in range(n) if e >> i & 1)
            one += z == 1
            two += z == 2
        assert one <= sum(x == 1 for x in deg)
        assert not two or m >= 2


def moments(k, random):
    n = 2 * k
    full = (1 << n) - 1
    lower = subsets(n, k)
    upper = subsets(n, k + 2)
    choices = [[x for x in lower if x & u == x] for u in upper]
    a = Q(k, k + 2)
    lam = 2 * a - 1

    def mean(vec):
        return sum(vec, Q()) / len(vec)

    for _ in range(18):
        F = set()
        for d in lower:
            if d < full ^ d:
                choice = random.randrange(3)
                if choice:
                    F.add(d if choice == 1 else full ^ d)
        s = Q(len(F), len(lower))
        G = [Q(sum(d in F for d in S), len(S)) for S in choices]
        R = [
            Q(sum(d not in F and (full ^ d) not in F for d in S), len(S))
            for S in choices
        ]
        T = a * s - mean([g * g for g in G])
        assert T >= Q(2, k + 2) * s * (1 - 2 * s)
        assert 4 * T == mean([r * (1 - r) for r in R]) + lam * 2 * s - mean(
            [(2 * g + r - 1) ** 2 for g, r in zip(G, R)]
        )
        H = [random.randrange(2) for _ in upper]
        cost = mean([(g - a * (1 - h)) ** 2 for g, h in zip(G, H)])
        assert (
            a * a * (mean(H) - 1 + s / a)
            == 2 * a * mean([h * g for h, g in zip(H, G)]) - T - cost
        )
        sq = Q()
        for d in F:
            E = full ^ d
            b = Q(
                sum(
                    (E ^ i ^ j) in F
                    for i in (1 << z for z in range(n) if E >> z & 1)
                    for j in (1 << z for z in range(n) if d >> z & 1)
                ),
                k * k,
            )
            sq += max(0, b - Q(1, k)) ** 2
        assert (
            T
            >= 2 * lam * Q(k * k, (k - 1) ** 2) * sq / len(lower)
            + mean([r * (1 - r) for r in R]) / 4
        )


if __name__ == "__main__":
    print("Lightning sizes at k = 2 through 6:", [lightning(k) for k in range(2, 7)])
    for k in range(2, 161):
        spectral(k)
    for n in range(4, 7):
        disjoint(n)
    rng = Random(62025)
    for k in range(2, 7):
        moments(k, rng)
    print("Exact spectral factors checked through k = 160.")
    print("All pair graphs on 4, 5 and 6 vertices checked.")
    print("90 complementary-pair samples checked for the moment identities.")
    print("The quantifiers in the theorems use the written proof.")
