"""Enumerate all labelled graphs through six vertices. No graph library required."""

from itertools import combinations
from math import comb

total = 0
classes = 0
for n in range(3, 7):
    edges = list(combinations(range(n), 2))
    N = len(edges)
    rows = {m: [0] * 6 for m in range(n, N + 1)}
    for mask in range(1 << N):
        m = mask.bit_count()
        if m < n:
            continue
        adj = [0] * n
        for bit, (i, j) in enumerate(edges):
            if (mask >> bit) & 1:
                adj[i] |= 1 << j
                adj[j] |= 1 << i
        seen = frontier = 1
        while frontier:
            first = frontier & -frontier
            frontier ^= first
            frontier |= adj[first.bit_length() - 1] & ~seen
            seen |= frontier
        if seen != (1 << n) - 1:
            continue
        if n >= 4:
            close = sum(bool(adj[i] & (adj[j] | (1 << j))) for i, j in edges)
            assert close >= 2 * n - 2
        e = bool(adj[0] & 2)
        f = bool(adj[0] & 4)
        g = n >= 4 and bool(adj[2] & 8)
        singles = ((adj[0] ^ adj[1]) & ~3).bit_count()
        D = adj[0].bit_count() - adj[1].bit_count()
        data = (1, e, e and f, e and g, singles - D**2, not e and not (adj[0] & adj[1]))
        for i, v in enumerate(data):
            rows[m][i] += v
    for m, (count, single, a, b, delta, far) in rows.items():
        assert count and single * N == count * m
        assert count * a <= single**2
        if n >= 4:
            assert count * b <= single**2
            assert delta == 2 * (n - 2) * (n - 3) * (b - a)
            assert 0 <= delta <= 2 * far
            assert delta * count <= (n - 3) * single * (count - single)
        total += count
        classes += 1
    print(n, "vertices:", sum(row[0] for row in rows.values()), "eligible graphs")
print(f"{total} connected graphs in {classes} size classes passed.")

for z in range(1, 101):
    assert z * (z + 1) <= 2 * (2**z - 1)
cases = 0
for n in range(4, 201):
    N = comb(n, 2)
    for m in range(n, N + 1):
        bound = 0 if n == 5 and m >= 8 else min(N - m, N - 2 * n + 2)
        assert 2 * bound * N <= (n - 3) * m * (N - m)
        cases += 1
print(f"{cases} numerical parameter pairs passed through n=200.")
