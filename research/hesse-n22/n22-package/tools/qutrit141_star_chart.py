#!/usr/bin/env python3
"""Exact symbolic check of the STAR chart used by the qutrit 141/200 proof.

Standard library only.  Usage (assertions must stay enabled):

    python3 -ISB qutrit141_star_chart.py /abs/path/verify_conditional_pair.pyz

The script does three things.

1. It builds the slot effect F_X of the STAR ternary simulator directly from
   its definition (Centered-stars.md, Section "The ternary simulator"), in
   exact polynomial arithmetic.  The proposals are written in the chart

       Y = y y^*,  y = (alpha,  beta, 0),
       Z = z z^*,  z = (alpha, -beta, 0),
       X = xi xi^*, xi = (a0, a1 (c + i sn), a2),

   with alpha^2 = (1+t)/2, beta^2 = (1-t)/2, q = 2 alpha beta, so that
   q^2 = 1 - t^2, c^2 + sn^2 = 1 and i^2 = -1.  These three relations are
   applied as rewriting rules; a0, a1, a2, t, c stay free.

2. It computes the three leading principal minors of the 3x3 matrix of F_X,
   checks that they are real, that they contain no odd power of q, sn, a0,
   a1, a2 or c, and substitutes a0^2 = r, a1^2 = (1-r)s, a2^2 = (1-r)(1-s),
   c^2 = w.  The result is a polynomial in (t, r, s, w).

3. It runs the archived function star_base.minors on formal polynomials in
   (t, r, s, w) and checks that its first three outputs (d0, m2, det) are the
   same polynomials.  It also prints the separate degrees in (t, r, s, w),
   which must be at most (4n, 3n, 3n, n) for the minor of order n.

Every step is exact.  A mismatch raises AssertionError (nonzero exit).
"""
import sys
from fractions import Fraction as F
from zipfile import ZipFile

if not __debug__:
    raise RuntimeError("Enable assertions.")

# ---------------------------------------------------------------- algebra
# Monomial exponent order: t, a0, a1, a2, c, q, sn, i
NV = 8
T_, A0, A1, A2, C_, Q_, SN, I_ = range(NV)


def mono(**kw):
    e = [0] * NV
    for k, v in kw.items():
        e[{"t": T_, "a0": A0, "a1": A1, "a2": A2, "c": C_, "q": Q_, "sn": SN, "i": I_}[k]] = v
    return tuple(e)


ZERO_E = (0,) * NV


def _reduce(e, k, out):
    """Apply q^2 -> 1-t^2, sn^2 -> 1-c^2, i^2 -> -1 to one term."""
    stack = [(e, k)]
    while stack:
        e, k = stack.pop()
        if e[Q_] >= 2:
            e2 = list(e); e2[Q_] -= 2
            stack.append((tuple(e2), k))
            e3 = list(e2); e3[T_] += 2
            stack.append((tuple(e3), -k))
        elif e[SN] >= 2:
            e2 = list(e); e2[SN] -= 2
            stack.append((tuple(e2), k))
            e3 = list(e2); e3[C_] += 2
            stack.append((tuple(e3), -k))
        elif e[I_] >= 2:
            e2 = list(e); e2[I_] -= 2
            stack.append((tuple(e2), -k))
        else:
            v = out.get(e, 0) + k
            if v:
                out[e] = v
            else:
                out.pop(e, None)


class P:
    """Polynomial in the eight chart symbols with rational coefficients."""
    __slots__ = ("d",)

    def __init__(self, d=None):
        self.d = d or {}

    @staticmethod
    def const(k):
        return P({ZERO_E: F(k)} if k else {})

    @staticmethod
    def var(**kw):
        return P({mono(**kw): F(1)})

    def __add__(self, o):
        if not isinstance(o, P):
            o = P.const(o)
        d = dict(self.d)
        for e, k in o.d.items():
            v = d.get(e, 0) + k
            if v:
                d[e] = v
            else:
                d.pop(e, None)
        return P(d)

    __radd__ = __add__

    def __neg__(self):
        return P({e: -k for e, k in self.d.items()})

    def __sub__(self, o):
        return self + (-o if isinstance(o, P) else P.const(-o))

    def __rsub__(self, o):
        return (-self) + o

    def __mul__(self, o):
        if not isinstance(o, P):
            o = F(o)
            return P({e: k * o for e, k in self.d.items()} if o else {})
        out = {}
        for e1, k1 in self.d.items():
            for e2, k2 in o.d.items():
                _reduce(tuple(x + y for x, y in zip(e1, e2)), k1 * k2, out)
        return P(out)

    __rmul__ = __mul__

    def real(self):
        return P({e: k for e, k in self.d.items() if e[I_] == 0})

    def imag_terms(self):
        return {e: k for e, k in self.d.items() if e[I_] == 1}


# 3x3 matrices of P
def mat(rows):
    return [[x if isinstance(x, P) else P.const(x) for x in r] for r in rows]


def madd(*ms):
    return [[sum((m[i][j] for m in ms), P()) for j in range(3)] for i in range(3)]


def mscale(k, m):
    return [[k * m[i][j] for j in range(3)] for i in range(3)]


def mmul(a, b):
    return [[sum((a[i][k] * b[k][j] for k in range(3)), P()) for j in range(3)] for i in range(3)]


def mtr(m):
    return m[0][0] + m[1][1] + m[2][2]


IDENT = mat([[1, 0, 0], [0, 1, 0], [0, 0, 1]])


def traceless(m):
    return madd(m, mscale(-F(1, 3) * 1, mscale(mtr(m), IDENT)))


# ------------------------------------------------------------- the chart
t = P.var(t=1)
q = P.var(q=1)
a0, a1, a2 = P.var(a0=1), P.var(a1=1), P.var(a2=1)
c, sn, im = P.var(c=1), P.var(sn=1), P.var(i=1)
zeta, zbar = c + im * sn, c - im * sn
xi = [a0, a1 * zeta, a2]
xib = [a0, a1 * zbar, a2]
X = [[xi[k] * xib[l] for l in range(3)] for k in range(3)]
half = F(1, 2)
Y = mat([[(1 + t) * half, q * half, 0], [q * half, (1 - t) * half, 0], [0, 0, 0]])
Z = mat([[(1 + t) * half, -q * half, 0], [-q * half, (1 - t) * half, 0], [0, 0, 0]])


def slot_effect(par, X=X, Y=Y, Z=Z):
    """F_X from the STAR definition (Centered-stars.md), first slot X."""
    a, b, cc, e, f, g, L, H, J, K = par[:10]
    third = F(1, 3)
    xXY, xYZ, xZX = mtr(mmul(X, Y)), mtr(mmul(Y, Z)), mtr(mmul(Z, X))
    xXZ = xZX
    retrXYZ = mtr(mmul(mmul(X, Y), Z)).real()
    h0 = third + a * (xXY + xYZ + xZX - 1) + b * (retrXYZ - F(1, 9))
    fX = (xXY - third) * (xXZ - third)
    fY = (xXY - third) * (xYZ - third)
    fZ = (xZX - third) * (xYZ - third)
    h = h0 + H * (fX + fY + fZ)

    def E(U, V, W, xVW):
        # c U + e(VW+WV) + f x_VW U + g(V U W + W U V)
        return madd(mscale(cc, U), mscale(e, madd(mmul(V, W), mmul(W, V))),
                    mscale(f * xVW, U),
                    mscale(g, madd(mmul(mmul(V, U), W), mmul(mmul(W, U), V))))

    EX = E(X, Y, Z, xYZ)
    EY = E(Y, Z, X, xZX)
    EZ = E(Z, X, Y, xXY)
    cent = madd(EX, mscale(-third, madd(EX, EY, EZ)))
    Lterm = madd(mscale(xXY + xXZ, X), mscale(-1 * xYZ, madd(Y, Z)))
    F0 = madd(mscale(h0, IDENT), traceless(madd(cent, mscale(L, Lterm))))
    Jt = traceless(madd(mscale(fX, X), mscale(-half, madd(mscale(fY, Y), mscale(fZ, Z)))))
    Kt = traceless(madd(mscale(fY + fZ, X), mscale(-1 * fX, madd(Y, Z))))
    return madd(F0, mscale(h - h0, IDENT), mscale(J, Jt), mscale(K, Kt)), h


# ------------------------------------------------ polynomials in t, r, s, w
class Q4:
    """Polynomial in (t, r, s, w) with rational coefficients."""
    __slots__ = ("d",)

    def __init__(self, d=None):
        self.d = d or {}

    @staticmethod
    def c(k):
        return Q4({(0, 0, 0, 0): F(k)} if k else {})

    def _co(self, o):
        return o if isinstance(o, Q4) else Q4.c(o)

    def __add__(self, o):
        o = self._co(o)
        d = dict(self.d)
        for e, k in o.d.items():
            v = d.get(e, 0) + k
            if v:
                d[e] = v
            else:
                d.pop(e, None)
        return Q4(d)

    __radd__ = __add__

    def __neg__(self):
        return Q4({e: -k for e, k in self.d.items()})

    def __sub__(self, o):
        return self + (-self._co(o))

    def __rsub__(self, o):
        return self._co(o) - self

    def __mul__(self, o):
        o = self._co(o)
        out = {}
        for e1, k1 in self.d.items():
            for e2, k2 in o.d.items():
                e = tuple(x + y for x, y in zip(e1, e2))
                v = out.get(e, 0) + k1 * k2
                if v:
                    out[e] = v
                else:
                    out.pop(e, None)
        return Q4(out)

    __rmul__ = __mul__

    def __truediv__(self, k):
        assert not isinstance(k, Q4)
        return self * (1 / F(k))

    def __pow__(self, n):
        out = Q4.c(1)
        for _ in range(n):
            out = out * self
        return out

    def degrees(self):
        return tuple(max((e[k] for e in self.d), default=0) for k in range(4))


tt, rr, ss, ww = (Q4({tuple(int(j == k) for j in range(4)): F(1)}) for k in range(4))


def to_trsw(p):
    """Substitute a0^2=r, a1^2=(1-r)s, a2^2=(1-r)(1-s), c^2=w."""
    out = Q4()
    pw = {}
    for e, k in p.d.items():
        assert e[Q_] == 0 and e[SN] == 0 and e[I_] == 0, ("odd q/sn or imaginary term", e)
        assert all(e[j] % 2 == 0 for j in (A0, A1, A2, C_)), ("odd exponent", e)
        key = (e[A1] // 2, e[A2] // 2)
        if key not in pw:
            pw[key] = ((1 - rr) * ss) ** key[0] * ((1 - rr) * (1 - ss)) ** key[1]
        term = Q4({(e[T_], e[A0] // 2, 0, e[C_] // 2): k}) * pw[key]
        out = out + term
    return out


def main(archive):
    src = ZipFile(archive).read("star_base.py")
    ns = {"__name__": "star_base_loaded"}
    exec(compile(src, "star_base.py", "exec"), ns)
    par = ns["parameters"](ns["STAR"])
    Fm, h = slot_effect(par)
    # Hermitian check
    for i in range(3):
        for j in range(3):
            d = Fm[i][j] + (-1) * conj(Fm[j][i])
            assert not d.d, ("not Hermitian", i, j)
    # trace 3h
    assert not (mtr(Fm) - 3 * h).d, "trace is not 3h"
    D1 = Fm[0][0]
    D2 = Fm[0][0] * Fm[1][1] - Fm[0][1] * Fm[1][0]
    D3 = (Fm[0][0] * (Fm[1][1] * Fm[2][2] - Fm[1][2] * Fm[2][1])
          - Fm[0][1] * (Fm[1][0] * Fm[2][2] - Fm[1][2] * Fm[2][0])
          + Fm[0][2] * (Fm[1][0] * Fm[2][1] - Fm[1][1] * Fm[2][0]))
    got = ns["minors"](par, tt, rr, ss, ww)
    for n, (A, M) in enumerate(zip((D1, D2, D3), got[:3]), 1):
        assert not A.imag_terms(), ("minor not real", n)
        At = to_trsw(A)
        diff = At - M
        assert not diff.d, ("minors() differs from the STAR minor", n, len(diff.d))
        deg = M.degrees()
        bound = (4 * n, 3 * n, 3 * n, n)
        assert all(x <= y for x, y in zip(deg, bound)), (n, deg, bound)
        print("order", n, "minor identical to star_base.minors; terms", len(M.d),
              "separate degrees in (t,r,s,w)", deg, "<=", bound, flush=True)
    # the scalar h in the chart, for the record
    ht = to_trsw(h.real())
    assert not h.imag_terms()
    print("h(t,r,s,w) terms", len(ht.d), "degrees", ht.degrees())
    print("STAR chart identity verified exactly")
    check_conditional_mean(par)
    check_repeated_draws(archive, ns, par)


def const_matrix(vec):
    """Projector onto vec, vec given as list of (re, im) rational pairs."""
    v = [P.const(re) + im * F(im_) for re, im_ in vec]
    vb = [P.const(re) - im * F(im_) for re, im_ in vec]
    n2 = sum(F(re) ** 2 + F(im_) ** 2 for re, im_ in vec)
    return [[v[k] * vb[l] * (1 / n2) for l in range(3)] for k in range(3)]


def check_conditional_mean(par):
    """Exact test of E[F_X | X] = w X + (1-w) I/3 and E[h | X] = 1/3 on a
    complex nine-ray tight frame with weights 1/9 (sum p_k P_k = I/3)."""
    a, b, cc, e, f, g, L = par[:7]
    w = 2 * cc / 3 - 4 * e / 9 + 2 * f / 9 + 2 * L / 3
    rays = [[(1, 0), (0, 0), (0, 0)], [(0, 0), (1, 0), (0, 0)], [(0, 0), (0, 0), (1, 0)]]
    for j, k in ((0, 1), (0, 2), (1, 2)):
        for sg in (1, -1):
            v = [(0, 0)] * 3
            v[j] = (1, 0)
            v[k] = (0, sg)
            rays.append(v)
    proj = [const_matrix(v) for v in rays]
    total = madd(*[mscale(F(1, 9), Pm) for Pm in proj])
    for i in range(3):
        for j in range(3):
            assert not (total[i][j] - (F(1, 3) if i == j else 0)).d, "frame is not tight"
    p = F(1, 9)
    for Xm in proj:
        mean = mat([[0] * 3] * 3)
        hmean = P()
        for Ym in proj:
            for Zm in proj:
                Fm, h = slot_effect(par, Xm, Ym, Zm)
                mean = madd(mean, mscale(p * p, Fm))
                hmean = hmean + p * p * h
        target = madd(mscale(w, Xm), mscale((1 - w) / 3, IDENT))
        for i in range(3):
            for j in range(3):
                assert not (mean[i][j] - target[i][j]).d, "conditional mean is not D_w"
        assert not (hmean - F(1, 3)).d
    print("conditional mean E[F_X|X] = w X + (1-w) I/3 verified on 9-ray complex frame; w =", w)


def check_repeated_draws(archive, ns, par):
    """Singleton slot of a draw (X; P; P) equals d I + bX X + bY P + bZ (XP+PX)
    with the coefficients of pairs.polynomials, and the all-identical slot is h_* I."""
    import types
    mod = types.ModuleType("star_base")
    mod.__dict__.update(ns)
    sys.modules["star_base"] = mod
    pns = {"__name__": "pairs_loaded"}
    exec(compile(ZipFile(archive).read("pairs.py"), "pairs.py", "exec"), pns)
    v = F(141, 200)
    w, same, bx, by, U, V = pns["polynomials"](v)
    a, b, cc, e, f, g, L, H, J, K = par[:10]
    Pm = mat([[1, 0, 0], [0, 0, 0], [0, 0, 0]])
    Fm, h = slot_effect(par, X, Pm, Pm)
    x = a0 * a0

    def ev(co):
        return sum((F(k) * _pow(x, j) for j, k in enumerate(co)), P())

    hpoly = [(u_ + v_) / (3 * v) for u_, v_ in zip(U, V)]
    base = [u_ - (v - 1) * hh for u_, hh in zip(U, hpoly)]
    bz = -2 * (e + g) / 3
    model = madd(mscale(ev(base), IDENT), mscale(ev(bx), X), mscale(ev(by), Pm),
                 mscale(bz, madd(mmul(X, Pm), mmul(Pm, X))))
    # here X must be a unit-trace projector: impose a0^2 + a1^2 + a2^2 = 1
    for i in range(3):
        for j in range(3):
            assert not unit_norm(Fm[i][j] - model[i][j]).d, ("repeated-draw slot mismatch", i, j)
    assert not unit_norm(h - ev(hpoly)).d
    Fs, hs = slot_effect(par, Pm, Pm, Pm)
    for i in range(3):
        for j in range(3):
            assert not (Fs[i][j] - (same if i == j else 0)).d
    assert w == 2 * cc / 3 - 4 * e / 9 + 2 * f / 9 + 2 * L / 3
    print("repeated-draw slot d I + bX X + bY P + bZ(XP+PX) and h_* =", same, "verified")


def unit_norm(p):
    """Rewrite a2^2 -> 1 - a0^2 - a1^2 until no a2 power above one remains."""
    out = {}
    stack = list(p.d.items())
    while stack:
        e, k = stack.pop()
        if e[A2] >= 2:
            e2 = list(e); e2[A2] -= 2
            stack.append((tuple(e2), k))
            e3 = list(e2); e3[A0] += 2
            stack.append((tuple(e3), -k))
            e4 = list(e2); e4[A1] += 2
            stack.append((tuple(e4), -k))
        else:
            v = out.get(e, 0) + k
            if v:
                out[e] = v
            else:
                out.pop(e, None)
    return P(out)


def _pow(p, n):
    out = P.const(1)
    for _ in range(n):
        out = out * p
    return out


def conj(p):
    return P({e: (-k if e[I_] else k) for e, k in p.d.items()})


if __name__ == "__main__":
    main(sys.argv[1])
