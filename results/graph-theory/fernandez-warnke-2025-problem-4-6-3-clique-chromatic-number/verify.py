"""Finite exact exponent tests and small enumeration for the two exposures."""

from fractions import Fraction as Q
from itertools import combinations
from math import comb

count = 0


def check(r, k, tau):
    global count
    tau = Q(tau)
    m = k * r / 2 + tau / (k - 1)
    assert Q(1, 2) <= m < 1 - tau
    assert 1 - r - m > 0
    for i in range(2, k + 1):
        save = (i - 1) * m - r * comb(i, 2) - tau
        assert save == (k - i) * ((i - 1) * r / 2 - tau / (k - 1)) >= 0
        count += 1
    for j in range(k - 1, k + 3):
        if j * r < 1:
            continue
        t = tau if j == k else (Q(j - 1) * r / 2 if j * r == 1 else 0)
        assert j * r / 2 + t / (j - 1) >= m
        for i in range(1, j + 1):
            power = (j - i) * (r + m) - r * (comb(j, 2) - comb(i, 2)) - t
            assert power <= (j - i) * (3 - i) * r / 2 - Q(i - 1, j - 1) * t
            if i >= 2:
                assert power <= r * (j - 1) - r / 2
            count += 1


for K in range(4, 31):
    r = Q(1, K)
    for h in range(20):
        check(r, K, r * (K - 1) * h / 40)
    check(r, K + 1, 0)
    for j in range(1, 10):
        check(Q(10, 10 * K - j), K, 0)
print(count, "overlap exponents tested at and between reciprocal powers")
# Every internal clique with no outside common neighbor extends inside W.
edges = list(combinations(range(5), 2))
cert = 0
for mask in range(1 << len(edges)):
    adj = {i: set() for i in range(5)}
    for j, (x, y) in enumerate(edges):
        if (mask >> j) & 1:
            adj[x].add(y)
            adj[y].add(x)
    for i in range(2, 6):
        for W in combinations(range(5), i):
            for x, y in combinations(W, 2):
                if y not in adj[x] or (adj[x] & adj[y]) - set(W):
                    continue
                clique = {x, y}
                while more := set.intersection(*(adj[z] for z in clique)):
                    clique.add(min(more))
                assert clique <= set(W)
                cert += 1
print(cert, "extensions from pairs in all 1024 labelled five-vertex graphs")
