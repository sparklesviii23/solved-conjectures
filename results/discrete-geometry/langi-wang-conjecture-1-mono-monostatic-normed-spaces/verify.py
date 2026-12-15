"""Exact finite analogues of nested vector moments. No geometric approximation."""

from fractions import Fraction as Q
from random import Random


def solve(a, y):
    # Solve a x=y with exact row elimination.
    n = len(a)
    M = [list(map(Q, row)) + [Q(b)] for row, b in zip(a, y)]
    for j in range(n):
        i = next(i for i in range(j, n) if M[i][j])
        M[j], M[i] = M[i], M[j]
        M[j] = [x / M[j][j] for x in M[j]]
        for i in range(n):
            if i == j:
                continue
            M[i] = [x - M[i][j] * z for x, z in zip(M[i], M[j])]
    return [row[-1] for row in M]


def model(d, rng):
    # Points close to the coordinate vectors and minus their sum.
    points = [[int(i == j) for i in range(d)] for j in range(d)] + [[-1] * d]
    V = [[Q(x) + Q(rng.randint(-3, 3), 1000) for x in p] for p in points]
    weights = [
        Q(rng.randint(1, 5), 1000 ** ((d - 2) * (d + 1 - j))) for j in range(d + 1)
    ]
    b = [
        [sum(weights[j] * V[j][i] for j in range(h + 1)) for h in range(d + 1)]
        for i in range(d)
    ]
    A = b + [[1] * (d + 1)]
    interior = solve(A, [0] * d + [1])
    assert min(interior) > 0
    target = [rng.randint(-25, 25) for _ in range(d)]
    any_solution = solve(A, target + [0])
    shift = max(-x / y for x, y in zip(any_solution, interior))
    c = [x + shift * y for x, y in zip(any_solution, interior)]
    assert min(c) == 0
    assert [sum(x * y for x, y in zip(row, c)) for row in b] == target
    # Positive combinations of superlevel indicators preserve strict order.
    heights = [d - j + sum(c[j:]) for j in range(d + 1)]
    assert all(heights[i] > heights[i + 1] for i in range(d))


if __name__ == "__main__":
    rng = Random(284)
    for d in range(3, 9):
        for _ in range(30):
            model(d, rng)
    print(
        "Exact cone, moment and order checks passed in 180 finite models in dimensions 3 to 8."
    )
