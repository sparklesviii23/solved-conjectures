"""Check the graph and the exact polynomial of the example matrix."""

from itertools import combinations, permutations
from math import prod

a = [[int(i >= 3 or j >= 3) for j in range(5)] for i in range(5)]
missing = {(i, j) for i, j in combinations(range(5), 2) if a[i][j] == 0}
assert missing == set(combinations(range(3), 2))
assert len(missing) == len(a) - 2
assert all(a[i][j] == a[j][i] for i, j in permutations(range(5), 2))
print("Complement: triangle and two isolated vertices")
print("Independent block:", 3, "nonzero rows supported outside it on", 2, "columns")


def determinant(t):
    total = 0
    for pi in permutations(range(5)):
        inv = sum(pi[i] > pi[j] for i, j in combinations(range(5), 2))
        total += (-1) ** inv * prod(t * (i == j) - a[i][j] for i, j in enumerate(pi))
    return total


# Two polynomials of degree at most five agree if they agree at six points.
for t in range(6):
    assert determinant(t) == t**3 * (t * t - 2 * t - 6)
assert (-2) ** 2 - 4 * (-6) > 0 and -6 != 0
print("Characteristic polynomial: t^3 (t^2 - 2t - 6)")
print("Distinct roots: 0, 1 + sqrt(7), 1 - sqrt(7)")
