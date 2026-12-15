"""Exact finite checks of the steps in the paper. Uses Python 3.10+."""

from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, pairwise
from math import lcm
from random import Random

counts = Counter()


def avg(C):
    return Fraction(sum(C), len(C))


def test(X):
    n = len(X)
    assert list(X) == sorted(set(X))
    scale = lcm(*range(1, n + 1))

    @lru_cache(None)
    def cost(C):
        if not C:
            return 0
        return sum(x * x for x in C) * scale - sum(C) ** 2 * (scale // len(C))

    def vec(C):
        return tuple(sorted(C))

    def total(P):
        return sum(cost(c) for c in P)

    def save(A, x):
        return cost(A) - cost(vec(set(A) - {x}))

    def add(B, x):
        return cost(vec(B + (x,))) - cost(B)

    def move(P, i, j, x):
        assert i != j and x in P[i] and len(P[i]) > 1
        old = total(P)
        P[i] = vec(set(P[i]) - {x})
        P[j] = vec(P[j] + (x,))
        assert total(P) < old
        counts["strict transfers"] += 1

    def intervals(P):
        return all(P) and sum(P, ()) == X

    def edge(i, j):
        return (
            cost(X[i : j + 1])
            - cost(X[i + 1 : j + 1])
            - cost(X[i:j])
            + cost(X[i + 1 : j])
        )

    edges = {(i, j): edge(i, j) for i in range(n) for j in range(i + 1, n)}
    assert all(v > 0 for v in edges.values())
    pieces = {e: [] for e in edges}
    paths = []
    for i in range(n):
        incoming = [p for j in reversed(range(i)) for p in pieces[j, i]]
        for j in range(i + 1, n):
            rem = edges[i, j]
            while rem:
                if not incoming:
                    incoming.append(((i,), rem))
                nodes, w = incoming.pop(0)
                amount = min(rem, w)
                pieces[i, j].append((nodes + (j,), amount))
                if w > amount:
                    incoming.insert(0, (nodes, w - amount))
                rem -= amount
        paths.extend(incoming)
    assert len(paths) <= n * n
    check = Counter()
    for path, w in paths:
        for i, j in pairwise(path):
            check[i, j] += w
    assert check == edges

    def inside(P):
        a = {x: i for i, C in enumerate(P) for x in C}
        values = [
            sum(a[X[i]] == a[X[j]] for i, j in pairwise(path)) for path, _ in paths
        ]
        assert total(P) == sum(v * w for v, (_, w) in zip(values, paths))
        return values

    def ordinary(P, i, j):
        assert abs(i - j) == 1
        prev = inside(P)
        move(P, i, j, P[i][-1 if i < j else 0])
        assert intervals(P)
        new = inside(P)
        assert sum(prev) > sum(new) and all(a >= b for a, b in zip(prev, new))
        counts["ordinary steps"] += 1

    H = []
    for i in range(n):
        for j in range(i + 2, n + 1):
            d = 8 * n * n * (X[j - 1] - X[i])
            if (i == 0 or X[i] - X[i - 1] > d) and (j == n or X[j] - X[j - 1] > d):
                H.append(frozenset(X[i:j]))
    H.sort(key=lambda h: -len(h))
    assert all(h <= g or g <= h or g.isdisjoint(h) for h, g in combinations(H, 2))

    def meet(P, h):
        return [i for i, C in enumerate(P) if not h.isdisjoint(C)]

    def normal(P, h):
        m = meet(P, h)
        return len(m) == 1 or all(h.issuperset(P[i]) for i in m)

    def q(P):
        return {h: len(meet(P, h)) for h in H}

    def restrict(P, h):
        return sum(cost(vec(h.intersection(c))) for c in P)

    def fix(P, h):
        before = q(P)
        m = meet(P, h)
        assert not normal(P, h)
        pure = [i for i in m if h.issuperset(P[i])]
        if pure:
            counts["absorb corrections"] += 1
            mixed = [i for i in m if i not in pure]
            pairs = [(i, i + 1 if i < pure[0] else i - 1) for i in mixed]
        else:
            counts["two mixed corrections"] += 1
            assert len(m) == 2
            mid = Fraction(min(h) + max(h), 2)
            i, j = sorted(m, key=lambda t: -abs(avg(P[t]) - mid))
            pairs = [(i, j)]
        for i, j in pairs:
            while not h.isdisjoint(P[i]):
                ordinary(P, i, j)
        assert normal(P, h)
        assert all(v <= before[g] for g, v in q(P).items())

    def normalize(P, old=None):
        if old is not None:
            fresh = [h for h, r in q(P).items() if r > 1 and old[h] == 1]
            if fresh:
                counts["priority corrections"] += 1
                fix(P, fresh[0])
        for h in H:
            if not normal(P, h):
                fix(P, h)
        assert all(normal(P, h) for h in H)

    def simulate(P):
        assert intervals(P)
        normalize(P)
        while True:
            counts["normal states"] += 1
            old = q(P)
            costs = {h: restrict(P, h) for h in H}
            choices = []
            ordinary_steps = []
            for i, A in enumerate(P):
                if len(A) < 2:
                    continue
                for j, B in enumerate(P):
                    if i == j:
                        continue
                    good = [x for x in A if save(A, x) > add(B, x)]
                    if not good:
                        continue
                    boundary = A[-1 if j > i else 0]
                    if abs(j - i) == 1 and boundary in good:
                        ordinary_steps.append((i, j))
                    endpoints = set(good) & {A[0], A[-1]}
                    assert endpoints
                    choices.extend((abs(i - j), i, j, x) for x in sorted(endpoints))
            if not choices:
                break
            charge = None
            if ordinary_steps:
                ordinary(P, *ordinary_steps[0])
            else:
                _, i, j, x = min(choices)
                charge = next(h for h in reversed(H) if x in h and h.issuperset(P[j]))
                direction = 1 if i < j else -1
                t = j - direction
                B = P[j]
                S = save(P[i], x)
                original = total(P)
                move(P, i, j, x)
                C = P[t]
                assert len(C) > len(B)
                assert add(C, x) >= S > add(B, x)
                assert sum((y - x) ** 2 * scale < 2 * S for y in X) >= 4
                for y in sorted(B, reverse=(direction == 1)):
                    move(P, j, t, y)
                P.sort()
                assert intervals(P) and 2 * (original - total(P)) > S
                counts["blocks"] += 1
                counts["adjacent far-end blocks" if abs(i - j) == 1 else "skips"] += 1
            normalize(P, old)
            for h, r in q(P).items():
                assert r <= old[h]
                if r == old[h] and r >= 2:
                    assert restrict(P, h) <= costs[h]
                if h == charge:
                    assert r == old[h] and 2 * (costs[h] - restrict(P, h)) > S
        counts["local optima"] += 1

    for mask in range(1 << (n - 1)):
        cuts = [0] + [j for j in range(1, n) if mask >> (j - 1) & 1] + [n]
        simulate([X[i:j] for i, j in pairwise(cuts)])

    ranks = {x: i for i, x in enumerate(X)}

    def span(C):
        return ranks[max(C)] - ranks[min(C)]

    for mask in range(1, (1 << n) - 1):
        P = [tuple(x for j, x in enumerate(X) if (mask >> j) & 1 == d) for d in [0, 1]]
        P.sort(key=avg)
        if max(P[0]) < min(P[1]):
            continue
        old = sum(map(span, P))
        while max(P[0]) > min(P[1]):
            u, v = map(avg, P)
            assert u <= v
            if (u == v and len(P[0]) > 1) or (u < v and 2 * max(P[0]) >= u + v):
                move(P, 0, 1, max(P[0]))
            else:
                move(P, 1, 0, min(P[1]))
        assert sum(map(span, P)) < old
        counts["overlapping pairs"] += 1


rng = Random(309)
samples = [
    (0, 1000, 1001, 1002, 1003, 1004, 1005, 1006, 1250),
    (0, 10000, 10001, 10002, 11000),
    (0, 10, 19, 20, 21),
    (0, 100, 190, 191, 195),
    (0, 100, 101, 110),
    (0, 100, 101, 102, 103, 105, 106),
    (0, 100, 190, 191, 195, 10**6, 10**6 + 1),
    (0, 1, 10**5, 10**5 + 1, 10**11, 10**11 + 1, 10**11 + 10**5, 10**11 + 10**5 + 1),
]
samples += [tuple(-x for x in reversed(X)) for X in samples]
samples += [tuple(sorted(rng.sample(range(60), 7))) for _ in range(20)]
for X in samples:
    test(X)
assert counts["blocks"] and counts["skips"] and counts["adjacent far-end blocks"]
assert counts["absorb corrections"] and counts["two mixed corrections"]
print("Inputs", len(samples))
for name, v in sorted(counts.items()):
    print(name, v)
