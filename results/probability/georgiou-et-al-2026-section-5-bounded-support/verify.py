"""Finite exact tests of the transition change and reflection estimates."""

from fractions import Fraction as F
from collections import defaultdict


def moves(a, x):
    if not x:
        return [(-1, F(1, 2)), (1, F(1, 2))]
    s = 1 if x > 0 else -1
    p = a[abs(x)]
    return [(x - s, 1 - p)] + ([(x + s, p)] if p else [])


def operator(a, states):
    rows = []
    for x, y in states:
        row = defaultdict(F)
        row[x, y] = F(1)
        for u, p in moves(a, x):
            for v, q in moves(a, y):
                row[u, v] -= p * q
        rows.append([row[z] for z in states])
    return rows


def solve(mat, rhs):
    rows = [list(r) + [v] for r, v in zip(mat, rhs)]
    for i, r in enumerate(rows):
        p = r[i]
        assert p
        r[i:] = [x / p for x in r[i:]]
        for j, s in enumerate(rows):
            if i != j and s[i]:
                t = s[i]
                s[i:] = [x - t * y for x, y in zip(s[i:], r[i:])]
    return [r[-1] for r in rows]


def check(limit, d, shift):
    a = {i: F(1 + (2 * i + shift) % 4, 5) for i in range(1, limit)}
    a[limit] = F(0)
    weights = {0: F(1)}
    for j in range(1, limit + 1):
        weights[j] = weights[j - 1] * a.get(j - 1, F(1, 2)) / (1 - a[j])
    r = range(-limit, limit + 1)
    pi = {j: weights[abs(j)] / sum(weights[abs(k)] for k in r) for j in r}
    changed = range(2, limit, 2)
    eps = min(a[k] * pi[k] for k in changed) / 12
    b = a.copy()
    for k in changed:
        b[k] -= eps / pi[k]
    states = [(x, y) for x in r for y in r if (x + y) % 2 == 0 and x + y < 2 * d]
    old = operator(a, states)
    new = operator(b, states)
    ones = [F(1)] * len(states)
    h = defaultdict(F, zip(states, solve(old, ones)))
    t = solve(new, ones)[states.index((0, 0))]
    g = defaultdict(F, zip(states, solve(zip(*new), [F(z == (0, 0)) for z in states])))
    assert sum(g.values()) == t
    change = F(0)
    for k in changed:
        for y in r:
            if y % 2:
                continue
            for z, p in moves(a, y) + moves(b, y):
                for s in (-1, 1):
                    delta = h[s * k - 1, z] - h[s * k + 1, z]
                    assert delta >= 0
                    change += s * g[s * k, y] * p * delta / pi[k]
    assert t - h[0, 0] == eps * change
    u = {0: F(0)}
    for j in range(1, limit + 1):
        u[j] = u[j - 1] + sum(pi[i] for i in range(j, limit + 1)) / (pi[j] * (1 - a[j]))
    for j in range(1, limit + 1, 2):
        assert 2 * h[-j, -1] >= u[j]
    return len(states)


cases = [check(m, d, i) for m in (3, 4, 5) for d in (1, 2, m) for i in range(2)]
print(f"{len(cases)} reflecting chains, {sum(cases)} transient states across tests.")
print("Exact time changes, monotonicity and reflection bounds passed.")
print("The infinite-support argument is in paper.tex.")
