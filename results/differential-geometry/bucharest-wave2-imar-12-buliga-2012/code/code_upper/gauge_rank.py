"""Linearised gauge action on the weight-k part of a 3D contact frame.

Frame X_i = Xhat_i + sum_k eps^k R^k_i in privileged coordinates (weights x,y:1, z:2),
Xhat_1 = d_x - (y/2) d_z, Xhat_2 = d_y + (x/2) d_z (Heisenberg).
Gauge: coordinate change exp(eps^k V) with V of weight k, and frame rotation by angle eps^k w,
w a weight-k function.  To first order the weight-(k-1) correction changes by
   dR_1 = -[V, Xhat_1] + w Xhat_2 ,   dR_2 = -[V, Xhat_2] - w Xhat_1 .
(R^k in the eps-expansion is a weight-(k-1) field.)  We compute the rank of this linear map.
k=1: target = weight-0 pairs (dim 16).  k=2: target = weight-1 pairs (dim 28).
"""
import itertools
import sympy as sp

x, y, z = sp.symbols('x y z')
W = {x: 1, y: 1, z: 2}
COORD = [x, y, z]


def monomials(weight):
    out = []
    for a in range(weight + 1):
        for b in range(weight + 1):
            for c in range(weight // 2 + 1):
                if a + b + 2 * c == weight:
                    out.append(x**a * y**b * z**c)
    return out


def fields(weight):
    """basis of homogeneous vector fields of given weight: coefficient of d_j has weight weight + w_j"""
    basis = []
    for j, cj in enumerate(COORD):
        for m in monomials(weight + W[cj]) if weight + W[cj] >= 0 else []:
            v = [0, 0, 0]
            v[j] = m
            basis.append(v)
    return basis


def bracket(V, Y):
    return [sp.expand(sum(V[k] * sp.diff(Y[j], COORD[k]) - Y[k] * sp.diff(V[j], COORD[k]) for k in range(3)))
            for j in range(3)]


X1 = [1, 0, -y / 2]
X2 = [0, 1, x / 2]


def coords_in_basis(F, basis):
    """coordinates of field F in the monomial basis"""
    vec = []
    for b in basis:
        j = [i for i in range(3) if b[i] != 0][0]
        poly = sp.Poly(F[j], x, y, z)
        vec.append(poly.coeff_monomial(b[j]))
    return vec


def gauge_matrix(k):
    Vb = fields(k)
    wb = monomials(k)
    Tb = fields(k - 1)
    cols = []
    for V in Vb:
        d1 = [-c for c in bracket(V, X1)]
        d2 = [-c for c in bracket(V, X2)]
        cols.append(coords_in_basis(d1, Tb) + coords_in_basis(d2, Tb))
    for w in wb:
        d1 = [w * c for c in X2]
        d2 = [-w * c for c in X1]
        d1 = [sp.expand(c) for c in d1]
        d2 = [sp.expand(c) for c in d2]
        cols.append(coords_in_basis(d1, Tb) + coords_in_basis(d2, Tb))
    M = sp.Matrix(cols).T
    return M, len(Vb), len(wb), 2 * len(Tb)


if __name__ == '__main__':
    for k in (1, 2, 3):
        M, nV, nw, nT = gauge_matrix(k)
        r = M.rank()
        print(f"k={k}: dim V(weight {k})={nV}, dim w={nw}, domain={nV+nw}, target (weight {k-1} pairs)={nT}, "
              f"rank={r}, kernel={nV+nw-r}, cokernel={nT-r}")
    # sanity: the weight-0 Killing field (rotation) is in the kernel at k=0
    M0, nV0, nw0, nT0 = gauge_matrix(0)
    print(f"k=0 (control): domain={nV0+nw0}, rank={M0.rank()}, kernel={nV0+nw0-M0.rank()} (expect 1: rotation x d_y - y d_x with w=const)")
