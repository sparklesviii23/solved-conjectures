"""Exact finite checks of the occupation comparison and the fixed point."""

from fractions import Fraction as F
from itertools import product


def solve(matrix):
    n = len(matrix)
    for k in range(n):
        t = next(i for i in range(k, n) if matrix[i][k])
        matrix[t], matrix[k] = matrix[k], matrix[t]
        scale = matrix[k][k]
        matrix[k] = [v / scale for v in matrix[k]]
        for i in range(n):
            if k != i and (v := matrix[i][k]):
                matrix[i] = [a - v * b for a, b in zip(matrix[i], matrix[k])]
    return [row[-1] for row in matrix]


def test(N, x, y, gamma):
    states = [(k - j, j) for k in range(1, N + 1) for j in range(k + 1)]
    e = (1, 0)
    zero = (0, 0)

    def transitions(state):
        i, j = state
        if i + j < N:
            yield (i + 1, j), i * x + j * y
        if i:
            yield (i - 1, j + 1), i * gamma
            yield (i - 1, j), i
        if j:
            yield (i, j - 1), j

    pos = {s: i for i, s in enumerate(states)}
    matrix = [[F(0)] * (len(states) + 1) for _ in states]
    matrix[pos[e]][-1] = F(1)
    for a in states:
        for b, rate in transitions(a):
            matrix[pos[a]][pos[a]] += rate
            if b != zero:
                matrix[pos[b]][pos[a]] -= rate
    m = dict(zip(states, solve(matrix)))
    assert min(m.values()) >= 0
    B = sum(i * w for (i, j), w in m.items())
    C = sum(j * w for (i, j), w in m.items())
    assert C == gamma * B
    A = F(0)
    for k in range(1, N + 1):
        b = sum(i * w for (i, j), w in m.items() if i + j == k)
        c = sum(j * w for (i, j), w in m.items() if i + j == k)
        A += gamma * b - c
        assert A * (y - x) >= 0
        if x == y:
            assert A == 0
        assert b + c == (1 if k == 1 else upward)
        upward = x * b + y * c
    gx = sum(x**i for i in range(N))
    gy = sum(y**i for i in range(N))
    assert B / gx + C / gy >= 1
    l1 = F(101, 100) / gx
    l2 = F(103, 100) / gy
    R = l1 * B + l2 * C
    assert R > 1
    u0 = 1 / R
    u = {s: w * (1 - u0) / sum(m.values()) for s, w in m.items()}
    assert 0 < u0 < 1 and sum(u.values()) + u0 == 1
    flux = u0 * sum((l1 * i + l2 * j) * w for (i, j), w in u.items())
    residual = {s: F(0) for s in states}
    residual[zero] = -flux
    residual[e] = flux
    for a in states:
        for b, rate in transitions(a):
            residual[a] -= u[a] * rate
            residual[b] += u[a] * rate
    assert all(v == 0 for v in residual.values())


grid = list(map(F, [0, "1/3", 1, 3]))
count = 0
for args in product(range(1, 7), grid, grid, grid):
    test(*args)
    count += 1
print(f"{count} exact checks of the comparison and all balance equations passed.")
print("Capacities 1 through 6. Internal and conversion rates in {0, 1/3, 1, 3}.")
