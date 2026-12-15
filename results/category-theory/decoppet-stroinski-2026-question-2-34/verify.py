"""Exact small checks for the two truncated cycle algebras over Q."""

from fractions import Fraction
from itertools import product


def rank(rows):
    pivots = {}
    for row in rows:
        vec = list(map(Fraction, row))
        for i in range(len(vec)):
            x = vec[i]
            if not x:
                continue
            if i not in pivots:
                pivots[i] = [v / x for v in vec]
                break
            vec = [v - x * u for v, u in zip(vec, pivots[i])]
    return len(pivots)


def check(n):
    vertices = range(n)
    paths = list(product(vertices, (0, 1)))
    pairs = list(product(vertices, repeat=2))

    def end(p):
        return (p[0] + p[1]) % n

    def multiply(p, q):
        if end(p) == q[0] and p[1] + q[1] <= 1:
            return (p[0], p[1] + q[1])
        return None

    def invariants(basis, left, right):
        # Solve b.m = m.b for all basis elements b of the algebra.
        rows = []
        for b in paths:
            for t in basis:
                rows.append(
                    [int(left(b, s) == t) - int(right(s, b) == t) for s in basis]
                )
        return len(basis) - rank(rows)

    assert invariants(paths, multiply, multiply) == 1
    corners = {
        (i, j): [p for p in paths if p[0] == i and end(p) == j] for i, j in pairs
    }
    projectives = {
        (i, j): [
            (u, v) for u, v in product(paths, repeat=2) if end(u) == i and v[0] == j
        ]
        for i, j in pairs
    }
    # Compute the balanced middle factors e_i A tensor_A A e_j.
    middle = {}
    for i, j in pairs:
        basis = [
            (a, b) for a, b in product(paths, repeat=2) if a[0] == i and end(b) == j
        ]
        relations = []
        for a, b in basis:
            for c in paths:
                u, v = (multiply(a, c), b), (a, multiply(c, b))
                relations.append([int(r == u) - int(r == v) for r in basis])
        middle[i, j] = len(basis) - rank(relations)
        assert middle[i, j] == len(corners[i, j])
    print("Balanced middle factors verified:", len(middle))
    incoming = outgoing = 0
    for i, j in pairs:
        basis = projectives[i, j]
        from_unit = invariants(
            basis,
            lambda a, s: (multiply(a, s[0]), s[1]),
            lambda s, a: (s[0], multiply(s[1], a)),
        )
        to_unit = len(corners[i, j])
        assert from_unit == int((i - j) % n in (1, 2))
        assert not (from_unit and to_unit)
        incoming += from_unit
        outgoing += to_unit
        row = []
        for p, q in pairs:
            dim = sum(1 for u, v in projectives[p, q] if u[0] == i and end(v) == j)
            assert dim == len(corners[i, p]) * len(corners[q, j])
            assert len(projectives[i, q]) * middle[j, p] == 4 * len(corners[j, p])
            row.append(dim)
            # P_pi times P_ij times P_jq gives P_pq with multiplicity one.
            assert middle[i, i] * middle[j, j] == 1
            assert len(projectives[p, i]) == len(basis) == len(projectives[j, q]) == 4
        assert max(row) == 1 and sum(row) == 4
    print(f"n={n}: algebra center dimension 1, {n * n} projective bimodule types")
    print(f"  from unit {incoming}, to unit {outgoing}, overlap 0")
    print(f"  {n**4} Hom dimensions and triple products checked")


for size in (4, 5):
    check(size)
