"""Exact finite checks for the resolvent and collision identities."""

from fractions import Fraction as F
from itertools import product


def solve(a, b):
    rows = [r + [v] for r, v in zip(a, b)]
    for i, row in enumerate(rows):
        pivot = row[i]
        assert pivot > 0
        row[:] = [x / pivot for x in row]
        for j, other in enumerate(rows):
            if i != j and other[i]:
                z = other[i]
                other[:] = [x - z * y for x, y in zip(other, row)]
    return [r[-1] for r in rows]


def check(heights, s):
    v = [(i, h) for i, height in enumerate(heights) for h in range(height + 1)]
    n = len(v)
    adj = [
        [
            j
            for j, (b, k) in enumerate(v)
            if (a == b and abs(h - k) == 1) or (h == k == 0 and abs(a - b) == 1)
        ]
        for a, h in v
    ]
    d = list(map(len, adj))
    base = [i for i in range(n) if v[i][1] == 0]
    A = [[F(d[i] * (i == j)) - s * (j in adj[i]) for j in range(n)] for i in range(n)]
    G = [solve(A, [F(j == i) for j in range(n)]) for i in range(n)]
    assert all(G[i][j] == G[j][i] for i in range(n) for j in range(n))
    for i in base:
        g = G[i]
        mass = sum(d[j] * x for j, x in enumerate(g))
        assert mass == 1 / (1 - s)
        energy = s * sum((g[j] - g[k]) ** 2 for j in range(n) for k in adj[j] if j < k)
        energy += (1 - s) * sum(d[j] * x**2 for j, x in enumerate(g))
        assert energy == g[i]
        for j in base:
            assert s * (g[i] - g[j]) ** 2 <= abs(v[i][0] - v[j][0]) * g[i]
            for k in base:
                if i <= j <= k or k <= j <= i:
                    assert G[i][k] * G[j][j] == G[i][j] * G[j][k]
                    assert g[k] <= g[j]
    # Compare independent one-walk marginals with a pair recursion. The
    # latter tracks probability, first moment and second moment by location.
    T = 6
    m = {i: [F(i == j) for j in range(n)] for i in base}
    moments = {i: [F(0)] for i in base}
    start = base[1]
    states = {(start, start): (F(1), F(0), F(0))}
    for t in range(T + 1):
        for i in base:
            moments[i].append(moments[i][-1] + s**t * sum(m[i][j] ** 2 for j in base))
        updates = {}
        for (i, j), (p, z, zz) in states.items():
            w = s**t if i == j and i in base else F(0)
            for x, y in product(adj[i], adj[j]):
                out = updates.setdefault((x, y), [F(0)] * 3)
                for k, value in enumerate((p, z + p * w, zz + 2 * w * z + w * w * p)):
                    out[k] += value / (d[i] * d[j])
        states = updates
        for i, vec in m.items():
            m[i] = [sum(vec[j] / d[j] for j in adj[k]) for k in range(n)]
        first = sum(row[1] for row in states.values())
        second = sum(row[2] for row in states.values())
        assert moments[start][-1] == first
        assert first**2 <= second <= 2 * first * max(x[-1] for x in moments.values())


for heights in product(range(3), repeat=3):
    for discount in [F(1, 2), F(7, 8)]:
        check(heights, discount)
print(
    "27 finite combs at two discounts. Resolvent symmetry, mass, energy and base path inequalities passed."
)
print(
    "378 checks of first and second collision moments with exact rational arithmetic passed."
)
