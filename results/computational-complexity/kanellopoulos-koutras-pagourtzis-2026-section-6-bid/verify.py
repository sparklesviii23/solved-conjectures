"""Small exact checks of the count constraints and modular extraction."""
from itertools import product, combinations
from math import comb, factorial

if not __debug__:
    raise RuntimeError("Run without -O.")


def lagrange(values, degree, p):
    # Coefficient in the interpolant at consecutive nodes starting at zero.
    total = 0
    for i, v in enumerate(values):
        basis = [1]
        scale = 1
        for j in range(len(values)):
            if i == j:
                continue
            scale *= i-j
            basis = [(a-j*b) % p for a, b in zip([0]+basis, basis+[0])]
        total += v*basis[degree]*pow(scale, -1, p)
    return total % p


def layer(t, terms, D, p):
    # Evaluate the degree-D layer after substituting one integer for each L.
    f = [1]+[0]*D
    for w, L in terms:
        m = (t*w) % p
        f = [sum(f[j-r]*comb(m, r)*pow(L, r, p)
                 for r in range(min(m, j)+1)) % p for j in range(D+1)]
    return f[-1]


p = 101
runs = 0
for D in range(2, 10):
    for g in range(1, 6):
        groups = [[((17*i+5*j+1) % p, (3*i+4*j+7) % p)
                   for i in range(1, 5)] for j in range(g)]
        values = [1]*(g*D+1)
        expected = 1
        for terms in groups:
            expected *= sum(w*pow(L, D, p) for w, L in terms)
            for t in range(len(values)):
                values[t] = values[t]*layer(t, terms, D, p) % p
        coefficient = lagrange(values, g, p)
        assert coefficient == expected*pow((-1)**(D-1)*pow(D, -1, p), g, p) % p
        runs += 1
print(runs, "modular interpolation and homogeneous extraction checks passed.")

tested = 0
for n in (3, 4):
    edges = list(combinations(range(1, n+1), 2))
    for mask in range(1 << len(edges)):
        directed = [(i, j) for b, (i, j) in enumerate(edges) if mask >> b & 1]
        directed += [(j, i) for i, j in directed]
        count = 0
        for (u, v), (r, s), (a, b) in product(directed, repeat=3):
            totals = [u+n-r, r+n-u, v+n-a, a+n-v, s+n-b, b+n-s]
            count += all(t == n for t in totals)
        triangles = sum(all((i, j) in directed for i, j in combinations(T, 2))
                        for T in combinations(range(1, n+1), 3))
        assert count == factorial(3)*triangles
        tested += 1
print(tested, "labeled graphs checked for the triangle coefficient.")
