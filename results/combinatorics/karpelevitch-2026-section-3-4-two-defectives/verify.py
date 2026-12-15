"""Audit the input and rebuild the first four levels without the C++ search."""

import ast
import re
from itertools import product
from math import comb
from pathlib import Path

D = 10**8
s = Path("bound.cpp").read_text()
a = s.split("int tab[9][60] = ", 1)[1].split(";", 1)[0]
tab = ast.literal_eval(a.replace("{", "[").replace("}", "]"))
assert len(tab) == 9
assert sum(len(row) - 1 for row in tab[1:]) == 130
for k, row in enumerate(tab):
    assert row[0] == 0 and row[1] == 2**k
    assert row[1:] == sorted(row[1:], reverse=True)
    assert all(n >= m and n * m <= 3**k for m, n in enumerate(row))


def rect(n, m):
    return (max(n, m), min(n, m)) if n * m else (0, 0)


def branches(pair, old):
    n, m = pair
    for a, b in product(range(n + 1), range(m + 1)):
        sub = (rect(a, b), rect(n - a, m - b), rect(n - a, b), rect(a, m - b))
        if all(t in old for t in sub):
            x, y, z, t = (old[i] for i in sub)
            if all(p + q <= D for p, q in zip(z, t)):
                yield x, y, z, t


def row_value(k, pair, opts, r, triples):
    n, m = pair
    if r == 0:
        return D * n * m // (3**k)
    if r < 0:
        h = [
            sum(comb(k, b) for b in range(j, k + 1))
            for j in range(k + 1)
            for _ in range(1 if j == 0 else 2 ** (j - 1))
        ]
        return D * m * max(n + r, 0) // sum(max(e + r, 0) for e in h)
    return min(
        D + 1,
        min(
            sum(p * (a[i] + b[i]) + 2 * q * (c[i] + e[i]) for i, p, q in triples)
            for a, b, c, e in opts
        )
        // (2 * D),
    )


transcript = Path("verified-upper.txt").read_text().splitlines()
assert len(transcript) == 14
src = iter(Path("costs.txt").read_text().splitlines())
prev = 1
old = {(0, 0): [0], (1, 1): [D]}
total = 0
for k in range(1, 10):
    num, L = map(int, next(src).split())
    assert num == k and 1 <= L <= 10000
    total += L
    rows = []
    for j in range(L):
        r, *data = map(int, next(src).split())
        assert len(data) == 3 * max(r, 0) and -(2**k) < r <= 10000
        triples = list(zip(data[0::3], data[1::3], data[2::3]))
        assert all(0 <= i < prev and min(p, q) >= 0 for i, p, q in triples)
        assert sum(p + q for i, p, q in triples) <= D
        rows.append((r, triples))
    prev = L
    assert re.fullmatch(
        f"Level {k}: [0-9]+ rectangle types and {L} costs", transcript[k]
    )
    if k <= 4:
        cur = {(0, 0): [0] * L}
        for m, nmax in enumerate(tab[k]):
            if not m:
                continue
            for n in range(m, nmax + 1):
                pair = n, m
                opts = list(branches(pair, old))
                assert opts
                cur[pair] = [row_value(k, pair, opts, r, T) for r, T in rows]
                assert max(cur[pair]) <= D
        assert int(transcript[k].split()[2]) == len(cur) - 1
        old = cur
assert next(src, None) is None
assert transcript[10] == "Survivors of the cost bounds: 155"
assert transcript[12:] == [
    "Survivors of pass 2: 0",
    "All first tests on 331 items are excluded.",
]
print("130 source boundary entries checked for shape and size.")
print(f"{total} input rows checked. Levels 1 through 4 rebuilt in Python.")
print("The full 331-item rejection requires sh replay.sh.")
