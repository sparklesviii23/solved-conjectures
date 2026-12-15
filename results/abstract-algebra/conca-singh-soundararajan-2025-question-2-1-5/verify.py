"""Exact small examples of the Jacobian-minor criterion.

Sparse integer arithmetic with primitive row reductions over Q. Use
homogeneous polynomial division for the same pivot sets as in the paper.
"""

from fractions import Fraction
from functools import cache
from itertools import combinations
from math import gcd, lcm


def add(p, q, a=1, b=1):
    out = {m: a * c for m, c in p.items()}
    for m, c in q.items():
        out[m] = out.get(m, 0) + b * c
    return {m: c for m, c in out.items() if c}


def primitive(p):
    d = gcd(*p.values())
    if not d:
        return {}
    if p[max(p)] < 0:
        d = -d
    return {m: c // d for m, c in p.items()}


def times(p, q):
    out = {}
    for m, c in p.items():
        for u, v in q.items():
            w = tuple(i + j for i, j in zip(m, u))
            out[w] = out.get(w, 0) + c * v
    return {m: c for m, c in out.items() if c}


def divides(m, u):
    return all(i <= j for i, j in zip(m, u))


def shift(p, m, u):
    return times(p, {tuple(j - i for i, j in zip(m, u)): 1})


def remainder(p, basis):
    # Each step changes p by a nonzero scalar modulo the ideal.
    while True:
        pair = next(
            (
                (u, m)
                for u in sorted(p, key=lambda a: a[::-1])
                for m in basis
                if divides(m, u)
            ),
            None,
        )
        if pair is None:
            return primitive(p)
        u, m = pair
        q = basis[m]
        p = primitive(add(p, shift(q, m, u), q[m], -p[u]))


def standard_basis(gens):
    todo = gens.copy()
    basis = {}
    while todo:
        todo.sort(key=lambda p: sum(next(iter(p), ())), reverse=True)
        p = remainder(todo.pop(), basis)
        if not p:
            continue
        m = min(p, key=lambda a: a[::-1])
        for t, q in basis.items():
            h = tuple(map(max, m, t))
            if sum(h) < sum(m) + sum(t):
                todo.append(add(shift(p, m, h), shift(q, t, h), q[t], -p[m]))
        basis[m] = p
    return basis


def hilbert(n, basis):
    # Inclusion and exclusion, combining equal lcms at every step.
    coeff = {(0,) * n: 1}
    for t in basis:
        old = coeff.copy()
        for m, c in old.items():
            h = tuple(map(max, m, t))
            coeff[h] = coeff.get(h, 0) - c
        coeff = {m: c for m, c in coeff.items() if c}
    out = {}
    for m, c in coeff.items():
        out = add(out, {sum(m): c})
    return out


def derivative(p, i):
    return {m[:i] + (m[i] - 1,) + m[i + 1 :]: c * m[i] for m, c in p.items() if m[i]}


def determinant(n, rows, cols):
    if not rows:
        return {(0,) * n: 1}
    out = {}
    for k, i in enumerate(cols):
        minor = determinant(n, rows[1:], cols[:k] + cols[k + 1 :])
        out = add(out, times(rows[0][i], minor), 1, (-1) ** k)
    return out


def compositions(n, m):
    if n == 1:
        yield (m,)
    else:
        for i in range(m + 1):
            for t in compositions(n - 1, m - i):
                yield (i,) + t


def rank_test(n, A):
    gens = [{tuple(a * int(i == j) for i in range(n)): 1 for j in range(n)} for a in A]
    basis = standard_basis(gens)
    J = [[derivative(p, i) for i in range(n)] for p in gens]

    def minors():
        for r in range(min(n, len(A)), -1, -1):
            for fs in combinations(J, r):
                for cols in combinations(reversed(range(n)), r):
                    D = determinant(n, fs, cols)
                    if remainder(D, basis):
                        yield fs, D

    fs, D = next(minors())
    m = sum(max(D))
    h = hilbert(n, basis)
    expected = add(h, {j + m: -x for j, x in h.items()})
    if hilbert(n, standard_basis(gens + [D])) != expected:
        return False, "zero divisor"
    mon = [u for u in compositions(n, m) if not any(divides(t, u) for t in basis)]

    @cache
    def normal(u):
        t = next((t for t in basis if divides(t, u)), None)
        if t is None:
            return {u: Fraction(1)}
        poly = shift(basis[t], t, u)
        lc = poly.pop(u)
        out = {}
        for v, c in poly.items():
            factor = Fraction(-c, lc)
            for w, d in normal(v).items():
                out[w] = out.get(w, 0) + factor * d
        return {key: val for key, val in out.items() if val}

    pivots = {}
    for u in mon:
        w = {u: 1}
        last = [
            add(times(D, derivative(w, i)), times(w, derivative(D, i)), 1, -1)
            for i in range(n)
        ]
        vec = {}
        for cols in combinations(range(n), len(fs) + 1):
            poly = determinant(n, fs + (last,), cols)
            for v, c in poly.items():
                for monomial, d in normal(v).items():
                    key = cols + monomial
                    vec[key] = vec.get(key, 0) + c * d
        denominator = lcm(*(x.denominator for x in vec.values()))
        vec = {key: int(value * denominator) for key, value in vec.items() if value}
        while vec:
            lead = max(vec)
            if lead in pivots:
                q = pivots[lead]
            else:
                pivots[lead] = primitive(vec)
                break
            vec = primitive(add(vec, q, q[lead], -vec[lead]))
    dim = len(mon) - len(pivots)
    assert dim >= 1
    return dim == 1, "dimension " + str(dim)


def arithmetic(a, b):
    g = gcd(a, b)
    u, v = a // g, b // g
    return not (
        u % 2 == v % 2 == 1 or (u, v) == (2, 5) or ((u, v) == (1, 4) and g % 2 == 0)
    )


if __name__ == "__main__":
    samples = [
        (1, (1, 4), True),
        (1, (2, 3), False),
        (2, (1,), True),
        (2, (1, 2), False),
        (3, (3,), True),
        (3, (1, 2), False),
        (4, (1, 2, 5), True),
        (5, (1, 3), True),
    ]
    samples += [(4, (a, b), arithmetic(a, b)) for a, b in combinations(range(1, 6), 2)]
    samples += [
        (4, (2, 8), False),
        (4, (3, 6), True),
        (4, (3, 12), True),
        (4, (2, 11), True),
    ]
    for n, A, expected in samples:
        answer, detail = rank_test(n, A)
        assert answer == expected, (n, A, answer, detail)
        print(n, A, "prime" if answer else "nonprime", detail)
    print(len(samples), "exact rank tests passed")
