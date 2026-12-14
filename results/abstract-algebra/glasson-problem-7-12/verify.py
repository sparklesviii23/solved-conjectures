"""Finite models for the two quotients and their cycle restrictions."""

from collections import defaultdict
from itertools import product, combinations


def data(w, k):
    if w is None or any(w.count(x) > 5 for x in (0, 1)):
        return None
    if len(w) < 10:
        return w
    x, y = ([i for i, t in enumerate(w) if t == a] for a in (0, 1))
    meet = x[k] < y[k + 1] and y[k] < x[k + 1]
    return tuple(
        x[i] < y[j] for i, j in product(range(5), repeat=2) if meet or (i, j) != (2, 2)
    )


def prefix(pairs):
    return tuple(c for a, b in pairs for c in (a, b, a, b))


for k in (0, 3):
    classes = defaultdict(list)
    for n in range(11):
        for w in product((0, 1), repeat=n):
            classes[data(w, k)].append(w)
    del classes[None]
    for C in classes.values():
        for w in C:
            for x in ((0,), (1,)):
                assert data(w + x, k) == data(C[0] + x, k)
                assert data(x + w, k) == data(x + C[0], k)
    print(
        "window",
        k + 1,
        "order including zero",
        len(classes) + 1,
        "merged pairs",
        sum(len(C) == 2 for C in classes.values()),
    )

for n in (4, 6, 8, 10):
    first = prefix([(i, i + 1) for i in range(0, n, 2)])
    last = prefix([(i, (i + 1) % n) for i in range(1, n, 2)])

    def word(omit):
        seq = first + tuple((omit + h) % n for h in range(1, n)) + last
        return tuple(j for j in seq if j != omit)

    def pair(w, i, j):
        return tuple(int(h == j) for h in w if h in (i, j))

    for i, j in combinations(range(n), 2):
        ps = [pair(word(v), i, j) for v in range(n) if v not in (i, j)]
        for k in (0, 3):
            assert len({data(p, k) for p in ps}) == 1
    for i in range(n):
        j = (i + 1) % n
        k = 0 if i % 2 == 0 else 3
        w = pair(word((i + 2) % n), i, j)
        a, b = ([h for h, c in enumerate(w) if c == x][2] for x in (0, 1))
        assert a < b and data(w, k) != data(w[:a] + (1, 0) + w[b + 1 :], k)
    print("cycle", n, "deletion words agree and force every directed edge")
