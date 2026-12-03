#!/usr/bin/env python3
from fractions import Fraction

class QI:
    __slots__ = ("re", "im")
    def __init__(self, re, im=0):
        self.re, self.im = Fraction(re), Fraction(im)
    def __add__(self, o):
        o = o if isinstance(o, QI) else QI(o)
        return QI(self.re + o.re, self.im + o.im)
    def __sub__(self, o):
        o = o if isinstance(o, QI) else QI(o)
        return QI(self.re - o.re, self.im - o.im)
    def __mul__(self, o):
        o = o if isinstance(o, QI) else QI(o)
        return QI(self.re * o.re - self.im * o.im, self.re * o.im + self.im * o.re)
    def conj(self): return QI(self.re, -self.im)
    def __eq__(self, o):
        o = o if isinstance(o, QI) else QI(o)
        return self.re == o.re and self.im == o.im

def mat_zero(): return [[QI(0) for _ in range(4)] for _ in range(4)]
def mat_eye(): return [[QI(1 if i == j else 0) for j in range(4)] for i in range(4)]
def mat_add(A, B): return [[A[i][j] + B[i][j] for j in range(4)] for i in range(4)]
def mat_sub(A, B): return [[A[i][j] - B[i][j] for j in range(4)] for i in range(4)]
def mat_scale(c, A):
    c = c if isinstance(c, QI) else QI(c)
    return [[c * A[i][j] for j in range(4)] for i in range(4)]
def mat_mul(A, B):
    C = mat_zero()
    for i in range(4):
        for j in range(4):
            s = QI(0)
            for k in range(4): s = s + A[i][k] * B[k][j]
            C[i][j] = s
    return C
def mat_tr(A):
    s = QI(0)
    for i in range(4): s = s + A[i][i]
    return s
def mat_eq(A, B): return all(A[i][j] == B[i][j] for i in range(4) for j in range(4))
def outer(u): return [[u[i] * u[j].conj() for j in range(4)] for i in range(4)]

def build_5_mubs():
    h = Fraction(1, 2)
    z, o, p, m, pi, mi = QI(0), QI(1), QI(h), QI(-h), QI(0, h), QI(0, -h)
    mubs = [
        [[o, z, z, z], [z, o, z, z], [z, z, o, z], [z, z, z, o]],
        [[p, p, p, p], [p, p, m, m], [p, m, m, p], [p, m, p, m]],
        [[p, m, mi, mi], [p, m, pi, pi], [p, p, pi, mi], [p, p, mi, pi]],
        [[p, mi, mi, m], [p, mi, pi, p], [p, pi, pi, m], [p, pi, mi, p]],
        [[p, mi, m, mi], [p, mi, p, pi], [p, pi, m, pi], [p, pi, p, mi]],
    ]
    I4 = mat_eye()
    for basis in mubs:
        tot = mat_zero()
        for i in range(4):
            tot = mat_add(tot, outer(basis[i]))
            for j in range(4):
                ip = QI(0)
                for k in range(4): ip = ip + basis[i][k].conj() * basis[j][k]
                assert ip == (o if i == j else z)
        assert mat_eq(tot, I4)
    for b1 in range(5):
        for b2 in range(b1 + 1, 5):
            for u in mubs[b1]:
                for v in mubs[b2]:
                    ip = QI(0)
                    for k in range(4): ip = ip + u[k].conj() * v[k]
                    assert ip.re * ip.re + ip.im * ip.im == Fraction(1, 4)
    return mubs

def herm_basis_16():
    basis = []
    for i in range(4):
        M = mat_zero(); M[i][i] = QI(1); basis.append(M)
    for i in range(4):
        for j in range(i + 1, 4):
            M_re = mat_zero(); M_re[i][j] = M_re[j][i] = QI(1); basis.append(M_re)
            M_im = mat_zero(); M_im[i][j] = QI(0, 1); M_im[j][i] = QI(0, -1); basis.append(M_im)
    return basis

def main():
    mubs, I4, basis16 = build_5_mubs(), mat_eye(), herm_basis_16()
    pairs = []
    for basis in mubs:
        for (i1, i2), (j1, j2) in [((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2))]:
            P = mat_add(outer(basis[i1]), outer(basis[i2]))
            Pp = mat_add(outer(basis[j1]), outer(basis[j2]))
            assert mat_eq(mat_mul(P, P), P) and mat_tr(P) == QI(2)
            assert mat_eq(mat_mul(Pp, Pp), Pp) and mat_tr(Pp) == QI(2)
            assert mat_eq(mat_add(P, Pp), I4)
            pairs.append((P, Pp))

    for X in basis16:
        trX = mat_tr(X)
        pinch, deph = mat_zero(), mat_zero()
        for P, Pp in pairs:
            pinch = mat_add(pinch, mat_add(mat_mul(mat_mul(P, X), P), mat_mul(mat_mul(Pp, X), Pp)))
            deph = mat_add(deph, mat_add(
                mat_scale(mat_tr(mat_mul(P, X)) * QI(Fraction(1, 2)), P),
                mat_scale(mat_tr(mat_mul(Pp, X)) * QI(Fraction(1, 2)), Pp),
            ))
        assert mat_eq(mat_scale(Fraction(1, 15), pinch),
                      mat_add(mat_scale(Fraction(7, 15), X), mat_scale(QI(Fraction(2, 15)) * trX, I4)))
        assert mat_eq(mat_scale(Fraction(1, 15), deph),
                      mat_add(mat_scale(Fraction(1, 15), X), mat_scale(QI(Fraction(7, 30)) * trX, I4)))

    states20 = [u for basis in mubs for u in basis]
    for X in basis16:
        trX = mat_tr(X)
        pinch31, deph31 = mat_zero(), mat_zero()
        for u in states20:
            P1 = outer(u); P3 = mat_sub(I4, P1)
            pinch31 = mat_add(pinch31, mat_add(mat_mul(mat_mul(P1, X), P1), mat_mul(mat_mul(P3, X), P3)))
            deph31 = mat_add(deph31, mat_add(
                mat_scale(mat_tr(mat_mul(P1, X)), P1),
                mat_scale(mat_tr(mat_mul(P3, X)) * QI(Fraction(1, 3)), P3),
            ))
        assert mat_eq(mat_scale(Fraction(1, 20), pinch31),
                      mat_add(mat_scale(Fraction(9, 15), X), mat_scale(QI(Fraction(1, 10)) * trX, I4)))
        assert mat_eq(mat_scale(Fraction(1, 20), deph31),
                      mat_add(mat_scale(Fraction(1, 15), X), mat_scale(QI(Fraction(7, 30)) * trX, I4)))

    print("ALL EXACT Q(i) IDENTITIES VERIFIED ON ALL 16 BASIS ELEMENTS OF Herm(C^4).")
    print("Certified universal lower bound: v_4 >= (1 + 2*sqrt(6))/15 ~ 0.3932653159.")

if __name__ == "__main__":
    main()

