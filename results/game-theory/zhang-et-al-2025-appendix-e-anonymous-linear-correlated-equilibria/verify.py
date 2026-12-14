"""Exact finite illustrations. No search over general equilibrium measures."""
from fractions import Fraction as Q
from itertools import combinations, product


def nonempty_subsets(n):
    for k in range(1, n+1):
        yield from combinations(range(n), k)


def graph_examples(m):
    pairs = list(combinations(range(m), 2))
    checks = 0
    for mask in range(1 << len(pairs)):
        absent = {edge for i, edge in enumerate(pairs) if (mask >> i) & 1}
        for S in nonempty_subsets(m):
            if any(edge in absent for edge in combinations(S, 2)):
                continue
            y = [Q(int(i in S), len(S)) for i in range(m)]
            for k in range(2, m+1):
                target = Q(1, k)
                tests = [2*v-target for v in y] + [y[i]+y[j] for i, j in absent]
                ordinary = sum(v*v for v in y)
                assert (max(tests) <= ordinary) == (len(S) >= k)
                assert (ordinary <= target) == (len(S) >= k)
                assert (1 - Q(1, 2*k))**2 >= 1-target
                checks += 1
    print(m, "vertices:", checks, "clique and threshold examples")


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def quadratic_examples():
    # Check the deviation sum for nonsymmetric as well as symmetric forms.
    count = 0
    for a, b, c, d in product(range(-2, 3), repeat=4):
        for i in range(5):
            for j in range(5-i):
                z = (Q(i, 4), Q(j, 4))
                x, y = z
                f = a*x*x + (b+c)*x*y + d*y*y
                Fz = (a*x+b*y, c*x+d*y)
                h = tuple(dot(z, Fz)*v for v in Fz)
                assert dot(z, h) == f*f
                count += 1
    print(count, "quadratic identity examples")


for n in range(2, 6):
    graph_examples(n)
quadratic_examples()
