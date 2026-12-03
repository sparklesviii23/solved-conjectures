"""Exact full-dimensional simplices of rank-one contact effects in d=3,4.

Uses integer Householder products over Z[i] and a modular independence check.
Run with python3 -IS check_generic.py and assertions enabled.
"""

ZERO = (0, 0)
ONE = (1, 0)


def dot(row, col):
    """Return the bilinear dot product of two Gaussian-integer vectors."""
    re = im = 0
    for (a, b), (c, d) in zip(row, col):
        re += a*c - b*d
        im += a*d + b*c
    return re, im


def conj(row):
    return [(a, -b) for a, b in row]


def norm(row):
    return sum(a*a + b*b for a, b in row)


def reflect(row, vec, scale):
    """Numerator of row*(I-2 vec vec*/scale), with denominator scale."""
    x, y = dot(row, vec)
    return [(scale*a - 2*(x*c + y*d), scale*b - 2*(y*c - x*d))
            for (a,b), (c,d) in zip(row, vec)]


def coordinates(col):
    """Coordinates of col*col* in a real Hermitian matrix basis."""
    entries = [a*a+b*b for a,b in col]
    for i in range(len(col)):
        a,b = col[i]
        for c,d in col[:i]:
            entries.extend([a*c+b*d,b*c-a*d])
    return entries


def det_mod(square, prime):
    rows = [[x % prime for x in row] for row in square]
    det = 1
    for i in range(len(rows)):
        pivot = next((j for j in range(i, len(rows)) if rows[j][i]), None)
        if pivot is None:
            return 0
        if pivot != i:
            rows[pivot], rows[i] = rows[i], rows[pivot]
            det = -det
        lead = rows[i][i]
        det = (det * lead) % prime
        inv = pow(lead, -1, prime)
        for j in range(i+1, len(rows)):
            m = rows[j][i]*inv % prime
            rows[j] = [(x-m*y) % prime for x,y in zip(rows[j], rows[i])]
    return det


def check(d):
    n = d*d
    rows = [[ONE if j == i else ZERO for j in range(n)] for i in range(d)]
    den = 1
    for t in range(1,d+1):
        vec = [((j*j+t*j+t*t) % 7-3, (j*j*j+2*t*j+t) % 11-5)
               for j in range(n)]
        scale = norm(vec)
        assert scale > 0
        rows = [reflect(row,vec,scale) for row in rows]
        den *= scale

    # The first d rows of the rational unitary are rows/den.
    # Their column outer products E_i sum to I by exact row orthogonality.
    for i, row in enumerate(rows):
        for k, other in enumerate(rows):
            expected = den*den if i==k else 0
            assert dot(row,conj(other)) == (expected,0)
    cols = list(zip(*rows))
    assert all(norm(col)>0 for col in cols)
    ds = det_mod([coordinates(col) for col in cols], 101)
    assert ds != 0  # 101 prime, so the original integer determinant is nonzero.

    # For each column z, B=||z||² I - zz* has kernel exactly span(z).
    # Each A=B diag(1,...,d) B is Gaussian-rational, PSD, and corank one.
    # Its quadratic form is sum_j (j+1) |(B x)_j|², so checking Bz=0
    # and B acting by ||z||² on z-perp suffices. B²=||z||² B.
    for col in cols:
        n2 = norm(col)
        B = []
        for j,(a,b) in enumerate(col):
            B.append([((n2 if j==k else 0)-a*c-b*f, a*f-b*c)
                      for k,(c,f) in enumerate(col)])
        assert all(dot(row,col)==ZERO for row in B)
        assert sum(B[j][j][0] for j in range(d)) == (d-1)*n2
        for j, row in enumerate(B):
            for k in range(d):
                a,b = B[j][k]
                assert dot(row,[other[k] for other in B])==(n2*a,n2*b)
    print(f"d={d} labels={n} row denominator={den} determinant mod 101={ds}")


if __name__ == '__main__':
    for dim in (3,4):
        check(dim)
