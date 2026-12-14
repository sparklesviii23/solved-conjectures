"""Exact small examples of the list recursion and the two-model bound."""

from fractions import Fraction as F
from itertools import combinations, product


def models(n):
    D = [F(i, n) for i in range(n + 1)]
    for x in D:
        yield {(x, x): (F(1), x)}
    for a, b in combinations(D, 2):
        for j in range(int(a * n * n), int(b * n * n) + 1):
            m = F(j, n * n)
            laws = []
            if m in D:
                laws.append({m: F(1)})
            for x, y in combinations(D, 2):
                if a <= x < m < y <= b:
                    laws.append({x: (y - m) / (y - x), y: (m - x) / (y - x)})
            for P, Q in product(laws, repeat=2):
                cells = {}
                for x, y in product(P, Q):
                    high = (x - a) * (y - a) / (m - a) if m > a else F(0)
                    low = (b - x) * (b - y) / (b - m) if m < b else F(0)
                    w = P[x] * Q[y] * (low + high) / (b - a)
                    if w:
                        cells[x, y] = (w, (a * low + b * high) / (low + high))
                assert sum(w for w, z in cells.values()) == 1
                assert sum(w * z for w, z in cells.values()) == m
                yield cells


def demo(n):
    # The generator uses a fixed listing order. The bounds allow any
    # consistent choice between maximizers.
    games = list(models(n))
    cells = set().union(*(g.keys() for g in games))
    S = dict.fromkeys(cells, F(1))
    R = dict.fromkeys(cells, F(1, 2))
    avg = dict.fromkeys(cells, F(0))
    T = n**5
    pay = F(0)
    worst = F(0)

    def loss(g, f):
        return sum(w * (f[c] - z) ** 2 for c, (w, z) in g.items())

    for _ in range(T):
        f = {c: R[c] / S[c] for c in cells}
        for c in cells:
            avg[c] += f[c] / T
        g = max(games, key=lambda a: loss(a, f))
        worst += loss(g, f) / T
        for c, (w, z) in g.items():
            R[c] += w * z
            S[c] += w
            pay += w * z * z
    lower = (pay - sum((R[c] - F(1, 2)) ** 2 / (S[c] - 1) for c in cells if S[c] > 1)) / T
    upper = max(loss(g, avg) for g in games)
    assert 0 <= lower <= upper <= worst
    print(n, len(games), "list members;", T, "updates; list bounds", float(lower), float(upper))


x, t = F(167324327, 10**9), F(624567073, 10**9)
m = x + t * (1 - 2 * x)
w = x * t * (1 - t) / (1 - m)
u, v = 1 - t - w, t - w
z = x + (m - x) / v
assert 0 < x < m < 1 - x < z < 1 and min(u, v, w) > 0
B = w * (1 - 2 * x) ** 2 / 2 + u * v * (x + z - 1) ** 2 / (u + v)
assert B > F("0.02337880453867")
f = (x * u + (1 - z) * v) / (u + v)
assert B == u * (f - x) ** 2 + 2 * w * (F(1, 2) - x) ** 2 + v * (1 - f - z) ** 2
print("Two-model lower bound", B)
demo(2)
demo(3)
