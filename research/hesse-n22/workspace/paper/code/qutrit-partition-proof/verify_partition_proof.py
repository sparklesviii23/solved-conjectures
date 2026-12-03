"""Exact (rational) checks behind the obstruction verdict. Standard library only.

1. Spectrum of the triple operator B_T for Q_i = a u_i u_i^* + b (I - u_i u_i^*), a = 1 - 2 eta/3, b = eta/3,
   on the 16-dimensional space S_T of traceless Hermitian triples with zero sum, in the polar basis:
       1/(ab)              multiplicity 6
       (2/a^2 + 1/b^2)/3   multiplicity 1
       (1/a^2 + 2/b^2)/3   multiplicity 2
       (b + 2a)/(3ab^2)    multiplicity 6
       1/b^2               multiplicity 1
   so ||B_T|| = 9/eta^2 exactly (225 at eta = 1/5): the constant in Certificate.md is attained.
2. Hesse co-occurrence Laplacian under any determinant power: L = (3/4) I - J/12, Fiedler value 3/4,
   pinned inverse norm 12.
"""
from fractions import Fraction as F
from itertools import combinations

def rank(rows):
    rows = [r[:] for r in rows]; rk = 0; n = len(rows[0])
    for c in range(n):
        piv = next((i for i in range(rk, len(rows)) if rows[i][c] != 0), None)
        if piv is None: continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        for i in range(len(rows)):
            if i != rk and rows[i][c] != 0:
                f = rows[i][c] / rows[rk][c]
                rows[i] = [x - f*y for x, y in zip(rows[i], rows[rk])]
        rk += 1
    return rk

def basis_vectors():
    """Integer basis of S_T. A vector lists, for labels i = 0,1,2: 3 real diagonal entries, then for the
    pairs (0,1),(0,2),(1,2) the real and imaginary parts of the upper entry. Length 3*9 = 27."""
    vecs = []
    # diagonal sector: 3x3 real arrays h[i][p] with zero row and column sums (dimension 4)
    for (i, j) in ((0, 1), (0, 2)):
        for (p, q) in ((0, 1), (0, 2)):
            v = [F(0)]*27
            for ii, pp, s in ((i, p, 1), (i, q, -1), (j, p, -1), (j, q, 1)): v[9*ii + pp] += s
            vecs.append(v)
    # off-diagonal sector: for each entry pair and each of re/im, zero-sum 3-vectors over labels (dimension 2 each)
    for e in range(3):
        for part in range(2):
            for (i, j) in ((0, 1), (0, 2)):
                v = [F(0)]*27; v[9*i + 3 + 2*e + part] = F(1); v[9*j + 3 + 2*e + part] = F(-1); vecs.append(v)
    return vecs

def weights(a, b):
    """Diagonal quadratic form sum_i tr(H_i G_i H_i G_i) and Frobenius form in the coordinates above."""
    g = lambda i, p: (1/a if p == i else 1/b)
    w, n = [], []
    for i in range(3):
        w += [g(i, p)**2 for p in range(3)]; n += [F(1)]*3
        for (p, q) in combinations(range(3), 2):
            w += [2*g(i, p)*g(i, q)]*2; n += [F(2)]*2         # |H_pq|^2 counted for (p,q) and (q,p)
    return w, n

def check_spectrum(eta):
    a, b = 1 - 2*eta/3, eta/3
    V = basis_vectors(); assert len(V) == 16 and rank(V) == 16
    w, n = weights(a, b)
    M = [[sum(x*y*c for x, y, c in zip(u, v, w)) for v in V] for u in V]
    N = [[sum(x*y*c for x, y, c in zip(u, v, n)) for v in V] for u in V]
    claimed = {1/(a*b): 6, (2/a**2 + 1/b**2)/3: 1, (1/a**2 + 2/b**2)/3: 2, (b + 2*a)/(3*a*b*b): 6, 1/b**2: 1}
    assert len(claimed) == 5 and sum(claimed.values()) == 16
    for lam, mult in claimed.items():
        nullity = 16 - rank([[M[i][j] - lam*N[i][j] for j in range(16)] for i in range(16)])
        assert nullity == mult, (eta, lam, nullity, mult)
    assert max(claimed) == 9/eta**2 and min(claimed) == 1/(a*b)
    return max(claimed), min(claimed)

def check_hesse_laplacian():
    # affine plane F_3^2: 12 lines are the dependent triples; the law is uniform on the other 72 for any power
    pts = [(x, y) for x in range(3) for y in range(3)]
    line = lambda t: all((sum(p[k] for p in t)) % 3 == 0 for k in range(2))
    trip = [t for t in combinations(range(9), 3) if not line([pts[i] for i in t])]
    assert len(trip) == 72
    M = [[F(sum(1 for t in trip if i in t and j in t), 24) for j in range(9)] for i in range(9)]
    L = [[(1 if i == j else 0) - M[i][j]/3 for j in range(9)] for i in range(9)]
    assert all(L[i][j] == (F(3, 4) if i == j else 0) - F(1, 12) for i in range(9) for j in range(9))
    # pinned 8x8 block (3/4) I - J/12 has inverse (4/3) I + (4/3) J: check, and its norm is 4/3 + 32/3 = 12
    inv = [[F(4, 3)*(1 if i == j else 0) + F(4, 3) for j in range(8)] for i in range(8)]
    prod = [[sum(L[i][k]*inv[k][j] for k in range(8)) for j in range(8)] for i in range(8)]
    assert all(prod[i][j] == (1 if i == j else 0) for i in range(8) for j in range(8))
    assert sum(inv[0]) == 12

if __name__ == "__main__":
    for eta in (F(1, 5), F(3, 20), F(1, 10), F(1, 4), F(3, 10)):
        top, bottom = check_spectrum(eta)
        print(f"eta={eta}: B_T spectrum verified, multiplicities 6,1,2,6,1; largest {top} = 9/eta^2, smallest {bottom}")
    check_hesse_laplacian()
    print("Hesse: L = (3/4) I - J/12, Fiedler value 3/4, pinned inverse norm 12")
    print("ALL EXACT CHECKS PASSED")
