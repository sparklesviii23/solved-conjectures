"""Exact matrix identities. All integer components are smaller than 2**53."""
from itertools import product

def block(x, u, v, R):
    n = len(x)
    a = [[0] * (n + 2) for _ in range(n + 2)]
    for i, t in enumerate(x):
        j = i + 1
        a[0][j] = R * u[i] * t
        a[j][j] = t
        a[j][-1] = R * v[i] * t
        a[0][-1] += R**2 * u[i] * v[i] * t
    return a

def multiply(a, b):
    return [[sum(s*t for s, t in zip(row, col)) for col in zip(*b)]
            for row in a]

cases = 0
for u, v in [((1, 0, 3), (-1, 0, 3)),
             ((1j, 1 + 1j, 2), (-1, 1 - 1j, 2j))]:
    assert all(a*a.conjugate() == b*b.conjugate() for a, b in zip(u, v))
    for R in [1, 7]:
        data = list(product((0, -1, 1, 1j), repeat=3))
        matrices = {x: block(x, u, v, R) for x in data}
        for x, y in product(data, repeat=2):
            xy = [a*b for a, b in zip(x, y)]
            assert multiply(matrices[x], matrices[y]) == block(xy, u, v, R)
            cases += 1
print("Exact finite block products:", cases)
