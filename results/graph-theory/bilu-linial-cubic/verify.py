"""Exact scalar checks for the cubic witness described in paper.tex."""
import json
from fractions import Fraction as F


def first_inverse_entry(matrix):
    """Solve Mx=e_0 by Gauss-Jordan elimination on a positive definite M."""
    size = len(matrix)
    rows = [list(row) + [F(i == 0)] for i, row in enumerate(matrix)]
    for i in range(size):
        pivot = rows[i][i]
        assert pivot > 0
        rows[i] = [value / pivot for value in rows[i]]
        for j in range(size):
            if j != i:
                scale = rows[j][i]
                rows[j] = [a - scale * b for a, b in zip(rows[j], rows[i])]
    return rows[0][-1]


def compute(params):
    # The root response of a binary tree, divided by sqrt(2).
    tree = F(1, 4)
    for _ in range(params["height"]):
        tree = 1 / (4 - 4 * tree)
    diag = [2 - tree, F(2), 2 - tree, 2 - tree]
    seed = []
    for sign in (-1, 1):
        adjacency = [[0, 1, 0, 0], [1, 0, 1, 1],
                     [0, 1, 0, sign], [0, 1, sign, 0]]
        matrix = [[2 * diag[i] * (i == j) -
                   sum(adjacency[i][k] * adjacency[k][j] / diag[k] for k in range(4))
                   for j in range(4)] for i in range(4)]
        seed.append(2 * first_inverse_entry(matrix))
    assert seed[0] == seed[1] and seed[0] > F(65, 64)
    lower = F(65, 64)
    for j in range(params["joins"]):
        assert lower < 2
        lower = 1 / (2 - lower)
        assert lower == 1 + F(1, 63-j)
    assert 3 * lower == 4
    return {"tree_over_sqrt2": str(tree), "seed_sums_over_sqrt2": list(map(str, seed)),
            "terminal_strict_lower_bound_over_sqrt2": str(lower)}


if __name__ == "__main__":
    print(json.dumps(compute({"height": 62, "joins": 61}), indent=2))
