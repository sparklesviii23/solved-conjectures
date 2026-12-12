#!/usr/bin/env python3
"""Exact symbolic check of the dimension-four STAR chart (Lemma lem:star4).

Standard library only.  Usage (assertions must stay enabled):

    python3 -ISB ququart_star_chart.py /abs/path/verify_transfer.pyz

Optional second argument ``--corrupt``: perturb the first STAR4 coefficient
by 10^-12 in the reference construction only; the run must then fail.

The script reuses the exact chart algebra of the sibling script
qutrit141_star_chart.py (loaded by file path, not by import path) and does
the following, all in exact rational/polynomial arithmetic.

1. It builds the ququart slot effect from its definition (Centered-stars.md,
   section "Dimension four"; paper Section 40): centered factors
   f_C = (x_CU - 1/4)(x_CV - 1/4), h_0 = 1/3 + a(x_XY+x_YZ+x_ZX-3/4)
   + b(Re tr XYZ - 1/16), h = h_0 + H(f_X+f_Y+f_Z), and
   B_X = cent_X + L*Lterm + J*Jraw + K*Kraw, the operator whose traceless
   projection [B]_0 = B - tr(B)/3 Id_4 is taken with the three-space trace.
   All of B_X is supported on V = span(e0,e1,e2), so
       F'_X = Pi_V F_X Pi_V = h Pi_V + B_X - tr(B_X)/3 Pi_V   (3x3 on V),
       l_X  = h - tr(B_X)/3                                     (spare line).
   The chart is that of Lemma lem:star (y, z = (alpha, +-beta, 0, 0),
   xi = (a0, a1 e^{i theta}, a2, 0)).

2. It checks: F'_X Hermitian, tr F'_X = 3h, the spare scalars of the three
   slots sum to 3h (by building the Y and Z slots of the same draw), and the
   Gram determinant |det[xi y z]|^2 equals (1-t^2)(1-r)(1-s) = D.

3. It compares, as polynomials in (t,r,s,w), the three leading principal
   minors of F'_X with outputs d0, m2, det of the archived
   star_base.minors(par,t,r,s,w,ambient=4), and l_X - kappa D with its
   output ``spare``.  It also compares the displayed formula for l_X in
   Section 40.

4. Degree bounds (G2).  (a) For the QUQUART constants, the separate degrees
   in (t,r,s,w) of the four polynomials are printed and checked against the
   grid degrees used by certify_box(..., stars=True, ambient=4), namely
   (4n,3n,3n,n) for order n and (4,3,3,1) for the spare (order 0, n=1).
   (b) For arbitrary constants, minors(...) is run on a degree-tracking
   abstract value (an upper bound on separate degrees: sum under products,
   max under sums; constants have degree 0).  This proves, for every choice
   of the fifteen constants, the bounds diagonal (4,3,3,1), m2 (8,6,6,2),
   det (12,9,9,3), spare (3,2,2,1), each within the certify_box grid.

A mismatch raises AssertionError (nonzero exit).
"""
import importlib.util
import os
import sys
from fractions import Fraction as F
from zipfile import ZipFile

if not __debug__:
    raise RuntimeError("Enable assertions.")

_here = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location(
    "qutrit141_star_chart", os.path.join(_here, "qutrit141_star_chart.py"))
S = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(S)

P, madd, mscale, mmul, mtr, mat, IDENT = S.P, S.madd, S.mscale, S.mmul, S.mtr, S.mat, S.IDENT
X, Y, Z = S.X, S.Y, S.Z
tt, rr, ss, ww, Q4, to_trsw, conj = S.tt, S.rr, S.ss, S.ww, S.Q4, S.to_trsw, S.conj

QUARTER = F(1, 4)
THIRD = F(1, 3)
HALF = F(1, 2)


def B_and_h(par, X, Y, Z):
    """B_X (3x3 on V) and h for the dimension-four STAR, first slot X."""
    a, b, cc, e, f, g, L, H, J, K = par[:10]
    xXY, xYZ, xZX = mtr(mmul(X, Y)), mtr(mmul(Y, Z)), mtr(mmul(Z, X))
    xXZ = xZX
    retrXYZ = mtr(mmul(mmul(X, Y), Z)).real()
    h0 = THIRD + a * (xXY + xYZ + xZX - F(3, 4)) + b * (retrXYZ - F(1, 16))
    fX = (xXY - QUARTER) * (xXZ - QUARTER)
    fY = (xXY - QUARTER) * (xYZ - QUARTER)
    fZ = (xZX - QUARTER) * (xYZ - QUARTER)
    h = h0 + H * (fX + fY + fZ)

    def E(U, V, W, xVW):
        return madd(mscale(cc, U), mscale(e, madd(mmul(V, W), mmul(W, V))),
                    mscale(f * xVW, U),
                    mscale(g, madd(mmul(mmul(V, U), W), mmul(mmul(W, U), V))))

    EX = E(X, Y, Z, xYZ)
    EY = E(Y, Z, X, xZX)
    EZ = E(Z, X, Y, xXY)
    cent = madd(EX, mscale(-THIRD, madd(EX, EY, EZ)))
    Lterm = madd(mscale(xXY + xXZ, X), mscale(-1 * xYZ, madd(Y, Z)))
    Jraw = madd(mscale(fX, X), mscale(-HALF, madd(mscale(fY, Y), mscale(fZ, Z))))
    Kraw = madd(mscale(fY + fZ, X), mscale(-1 * fX, madd(Y, Z)))
    B = madd(cent, mscale(L, Lterm), mscale(J, Jraw), mscale(K, Kraw))
    return B, h


def slot4(par, X, Y, Z):
    B, h = B_and_h(par, X, Y, Z)
    trB = mtr(B)
    Fp = madd(mscale(h, IDENT), B, mscale(-THIRD * trB, IDENT))
    l = h - THIRD * trB
    return Fp, l, h


def det3(m):
    return (m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1])
            - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
            + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]))


# ------------------------------------------------ degree-tracking abstract value
class Deg:
    """Upper bound on the separate degrees of a polynomial in (t,r,s,w)
    whose coefficients are arbitrary constants."""
    __slots__ = ("d",)

    def __init__(self, d):
        self.d = tuple(d)

    @staticmethod
    def lift(o):
        return o if isinstance(o, Deg) else Deg((0, 0, 0, 0))

    def __add__(self, o):
        o = Deg.lift(o)
        return Deg(max(x, y) for x, y in zip(self.d, o.d))
    __radd__ = __add__
    __sub__ = __add__
    __rsub__ = __add__

    def __neg__(self):
        return self

    def __mul__(self, o):
        o = Deg.lift(o)
        return Deg(x + y for x, y in zip(self.d, o.d))
    __rmul__ = __mul__

    def __truediv__(self, k):
        assert not isinstance(k, Deg)
        return self

    def __pow__(self, n):
        out = Deg((0, 0, 0, 0))
        for _ in range(n):
            out = out * self
        return out


class Sym:
    """An arbitrary constant (degree zero); only arithmetic with Deg is used."""

    def __mul__(self, o):
        return Deg.lift(o) * Deg((0, 0, 0, 0))
    __rmul__ = __mul__

    def __add__(self, o):
        return Deg.lift(o) + Deg((0, 0, 0, 0))
    __radd__ = __add__
    __sub__ = __add__
    __rsub__ = __add__

    def __neg__(self):
        return self

    def __truediv__(self, k):
        return Deg((0, 0, 0, 0))


def le(d, bound):
    return all(x <= y for x, y in zip(d, bound))


def main(archive, corrupt=False):
    src = ZipFile(archive).read("star_base.py")
    ns = {"__name__": "star_base_loaded"}
    exec(compile(src, "star_base.py", "exec"), ns)
    par = ns["parameters"](ns["QUQUART"])
    assert len(par) == 15
    kappa = par[-1]
    assert kappa == F(29129499, 50000000)
    ref = list(par)
    if corrupt:
        ref[0] += F(1, 10**12)
        print("CORRUPTION: a perturbed by 1e-12 in the reference construction")

    Fp, l, h = slot4(ref, X, Y, Z)
    for i in range(3):
        for j in range(3):
            assert not (Fp[i][j] - conj(Fp[j][i])).d, ("not Hermitian", i, j)
    assert not (mtr(Fp) - 3 * h).d, "tr F'_X != 3h"
    # spare scalars of the three slots of the same draw sum to 3h
    _, lY, hY = slot4(ref, Y, Z, X)
    _, lZ, hZ = slot4(ref, Z, X, Y)
    assert not (hY - h).d and not (hZ - h).d, "h not slot-symmetric"
    assert not (l + lY + lZ - 3 * h).d, "spare scalars do not sum to 3h"
    print("F'_X Hermitian, tr F'_X = 3h, l_X + l_Y + l_Z = 3h: exact")

    # Gram determinant D = |det[xi, y, z]|^2 in the chart
    # y = (alpha, beta, 0), z = (alpha, -beta, 0): only xi has a third
    # coordinate, so det[xi, y, z] = a2 (alpha(-beta) - beta alpha) = -a2 q.
    detv = -1 * S.a2 * S.q
    D = to_trsw(detv * detv)
    Dt = (1 - tt * tt) * (1 - rr) * (1 - ss)
    assert not (D - Dt).d, "Gram determinant"
    print("Gram determinant D = (1-t^2)(1-r)(1-s): exact")

    D1 = Fp[0][0]
    D2 = Fp[0][0] * Fp[1][1] - Fp[0][1] * Fp[1][0]
    D3 = det3(Fp)
    got = ns["minors"](par, tt, rr, ss, ww, ambient=4)
    names = ("d0", "m2", "det")
    bounds_box = []
    for n, (A, M) in enumerate(zip((D1, D2, D3), got[:3]), 1):
        assert not A.imag_terms(), ("minor not real", n)
        diff = to_trsw(A) - M
        assert not diff.d, ("minors(ambient=4) differs from the STAR4 minor", n, len(diff.d))
        deg = M.degrees()
        bound = (4 * n, 3 * n, 3 * n, n)
        assert le(deg, bound), (n, deg, bound)
        print("order", n, "(" + names[n - 1] + ") identical to star_base.minors(ambient=4); terms",
              len(M.d), "degrees (t,r,s,w)", deg, "<= certify_box grid", bound, flush=True)
    # diagonal entries
    for i in range(3):
        assert not (to_trsw(Fp[i][i]) - got[3][i]).d, ("diagonal entry", i)
        assert le(got[3][i].degrees(), (4, 3, 3, 1))
    print("diagonal entries identical; degrees", [got[3][i].degrees() for i in range(3)])
    # spare entry
    assert not l.imag_terms()
    lt = to_trsw(l)
    spare = got[6]
    assert not (lt - kappa * Dt - spare).d, "spare output != l_X - kappa D"
    sdeg = spare.degrees()
    assert le(sdeg, (3, 2, 2, 1)) and le(sdeg, (4, 3, 3, 1))
    print("spare output identical to l_X - kappa D; terms", len(spare.d), "degrees", sdeg,
          "<= (3,2,2,1) <= certify_box grid (4,3,3,1)")
    # displayed formula of Section 40 for l_X
    a, b, cc, e, f, g, L, H, J, K = par[:10]
    pdot = (1 + tt) * rr + (1 - tt) * (1 - rr) * ss
    Gq = pdot / 2 - QUARTER
    fx = Gq * Gq - (1 - tt * tt) * rr * (1 - rr) * ss * ww
    Uc = Gq * (tt * tt - QUARTER)
    ht = to_trsw(h.real())
    disp = (ht - L * (pdot - 2 * tt * tt) / 3 - (2 * e + f) * (2 * tt * tt - pdot) / 9
            - ((J * fx + 2 * K * Uc) - J * Uc - 2 * K * fx) / 3)
    assert not (disp - lt).d, "displayed l_X formula"
    assert not (got[5] - ht).d, "h output"
    print("displayed formula for l_X (Section 40) identical; h degrees", ht.degrees())

    # G2: degree bounds for arbitrary constants
    dpar = [Sym() for _ in range(15)]
    one = lambda k: Deg(tuple(int(j == k) for j in range(4)))
    out = ns["minors"](dpar, one(0), one(1), one(2), one(3), ambient=4)
    d0, m2, det, diag, off, hh, sp = out
    claims = [("diagonal", [x.d for x in diag], (4, 3, 3, 1)),
              ("m2", [m2.d], (8, 6, 6, 2)),
              ("det", [det.d], (12, 9, 9, 3)),
              ("spare", [sp.d], (3, 2, 2, 1))]
    for name, ds, bd in claims:
        for dd in ds:
            assert le(dd, bd), (name, dd, bd)
        print("general constants:", name, "degree bound",
              tuple(max(dd[k] for dd in ds) for k in range(4)), "<=", bd)
    assert le((3, 2, 2, 1), (4, 3, 3, 1)) and le((12, 9, 9, 3), (12, 9, 9, 3))
    print("certify_box grids (4n,3n,3n,n), n=1,2,3, and (4,3,3,1) for the spare contain these bounds")
    print("STAR4 chart identity verified exactly")


if __name__ == "__main__":
    main(sys.argv[1], corrupt=len(sys.argv) > 2 and sys.argv[2] == "--corrupt")
