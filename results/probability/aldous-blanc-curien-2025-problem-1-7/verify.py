"""A finite truncation with three internal levels and one initial atom."""

from fractions import Fraction as F
from collections import Counter
from itertools import product

weights = [F(i, 16) for i in [2, 1, 3, 5, 2, 3]]
group = [0, 1, 1, 2, 2, 2]
points = [(0, 0, 0, 0)]
mass = [weights[0]]
for i, w in enumerate(weights[1:], 1):
    for h, x, y in product(range(2), repeat=3):
        points.append((i, h, x, y))
        mass.append(w * (F(1, 3) if h else F(2, 3)) / 4)
assert sum(mass) == 1


def dist(a, b):
    if a > b:
        return dist(b, a)
    i, h, x, y = a
    j, k, u, v = b
    if i != j:
        return 64 * group[j] + 8 * k
    if h != k:
        return 32 + 2 * x
    if x != u:
        return 8 + y
    return 2 if y != v else 0


D = [[dist(a, b) for b in points] for a in points]
law = Counter()
for i, j in product(range(len(D)), repeat=2):
    assert (D[i][j] == 0) == (i == j)
    assert D[i][j] == D[j][i]
    assert all(D[i][j] <= D[i][k] + D[k][j] for k in range(len(D)))
    law[D[i][j]] += mass[i] * mass[j]

expect = Counter({0: weights[0] ** 2})
prefix = weights[0]
for g in (1, 2):
    ws = [w for w, c in zip(weights, group) if c == g]
    m, t = sum(ws), sum(w * w for w in ws)
    cross = 2 * prefix * m + m * m - t
    expect[64 * g] += cross * F(2, 3)
    expect[64 * g + 8] += cross / 3
    q = F(5, 9)
    for d in (32, 34):
        expect[d] += t * (1 - q) / 2
    for d in (8, 9, 2, 0):
        expect[d] += t * q / 4
    prefix += m
assert law == expect and sum(law.values()) == 1
print(len(points), "points;", len(D) ** 3, "ordered triangle checks.")
print("Distance law:", " ".join(f"{d}={v}" for d, v in sorted(law.items())))
