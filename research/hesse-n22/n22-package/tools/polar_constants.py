#!/usr/bin/env python3
"""Independent exact recomputation for the section on the sharp polar
theorem, the local Hesse theorems and polar stability (60-polar-hesse.tex).

Standard library only.  All arithmetic is exact (fractions, integer
polynomials, the cubic field Q(beta) with beta^3 = 9 beta + 9, and
Q(beta)(omega) with omega^2 + omega + 1 = 0).  No floating point enters any
acceptance test; decimal strings are printed only for reading.

Run:  cd <empty dir> && python3 -ISB polar_constants.py
Exit status 0 means every assertion held.

Sections
  A  minimal cubics of v_H, T = 3 + 6 v_H, b = T(T-6)/4, rational isolation
  B  algebraic identities used in the proof of thm:sharp-polar
  C  the Hesse configuration in Z[omega]: overlaps, frame, 72/12 triples,
     dimension count dim W = 55
  D  the 72 Hesse polar bases: exact construction from a formula in beta
     (independent of verify.py), membership in W, zero row sum, commutator
     identity, Gram matrix, inertia and a bracket for its 55th eigenvalue
  E  scalar inequalities of thm:hesse-local (1/270 and 1/50)
  F  scalar inequalities of thm:polar-stability (10^-8 gap, 1/50 radius)
"""
from fractions import Fraction as F
from itertools import combinations, permutations
import sys
import time

if not __debug__:
    raise SystemExit("assertions are required")

NCHECK = 0


def ok(cond, what):
    global NCHECK
    if not cond:
        raise AssertionError(what)
    NCHECK += 1


def dec(q, n=12):
    """Decimal string of a nonnegative or negative fraction (display only)."""
    s = "-" if q < 0 else ""
    q = abs(q)
    i = q.numerator // q.denominator
    r = q - i
    return s + str(i) + "." + str(int(r * 10**n)).zfill(n)


# ---------------------------------------------------------------- polynomials
class P:
    """Multivariate polynomial with Fraction coefficients, exponent tuples."""
    __slots__ = ("c", "n")

    def __init__(self, c, n):
        self.n = n
        self.c = {k: F(v) for k, v in c.items() if v != 0}

    @staticmethod
    def var(i, n):
        e = [0] * n
        e[i] = 1
        return P({tuple(e): 1}, n)

    @staticmethod
    def const(a, n):
        return P({(0,) * n: a}, n)

    def _lift(self, o):
        return o if isinstance(o, P) else P.const(o, self.n)

    def __add__(self, o):
        o = self._lift(o)
        c = dict(self.c)
        for k, v in o.c.items():
            c[k] = c.get(k, 0) + v
        return P(c, self.n)
    __radd__ = __add__

    def __neg__(self):
        return P({k: -v for k, v in self.c.items()}, self.n)

    def __sub__(self, o):
        return self + (-self._lift(o))

    def __rsub__(self, o):
        return self._lift(o) - self

    def __mul__(self, o):
        o = self._lift(o)
        c = {}
        for k1, v1 in self.c.items():
            for k2, v2 in o.c.items():
                k = tuple(a + b for a, b in zip(k1, k2))
                c[k] = c.get(k, 0) + v1 * v2
        return P(c, self.n)
    __rmul__ = __mul__

    def __pow__(self, e):
        r = P.const(1, self.n)
        for _ in range(e):
            r = r * self
        return r

    def iszero(self):
        return not self.c

    def subst_reduce(self, i, rule):
        """Replace x_i^2 by the polynomial `rule` repeatedly."""
        out = P({}, self.n)
        for k, v in self.c.items():
            e = list(k)
            q, r = divmod(e[i], 2)
            e[i] = r
            out = out + P({tuple(e): v}, self.n) * (rule ** q)
        return out


def upoly_eval(coeffs, x):
    """coeffs[k] is the coefficient of x^k."""
    s = F(0)
    for a in reversed(coeffs):
        s = s * x + a
    return s


def bisect_root(coeffs, lo, hi, steps):
    flo = upoly_eval(coeffs, lo)
    fhi = upoly_eval(coeffs, hi)
    ok(flo < 0 < fhi, "sign change for bisection")
    for _ in range(steps):
        mid = (lo + hi) / 2
        if upoly_eval(coeffs, mid) < 0:
            lo = mid
        else:
            hi = mid
    return lo, hi


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def no_rational_root(coeffs):
    a0, an = coeffs[0], coeffs[-1]
    for p in divisors(abs(int(a0))):
        for q in divisors(abs(int(an))):
            for s in (1, -1):
                if upoly_eval(coeffs, F(s * p, q)) == 0:
                    return False
    return True


# ===================================================================== A
def part_a():
    print("A. Minimal cubics and rational isolation")
    v = P.var(0, 1)
    c = P.var(0, 1)
    m_v = 72 * v**3 - 36 * v**2 - 18 * v + 1
    # m((1+4c)/6) = (8/3)(8c^3 - 6c - 1)
    u = (1 + 4 * c) * F(1, 6)
    ok((72 * u**3 - 36 * u**2 - 18 * u + 1
        - F(8, 3) * (8 * c**3 - 6 * c - 1)).iszero(),
       "v-cubic is the image of the triple-angle cubic")
    # 3 m(v) = T(T-6)^2 - 24 at T = 3 + 6v
    T = 3 + 6 * v
    ok((T * (T - 6)**2 - 24 - 3 * m_v).iszero(), "T-cubic identity")
    mv = [F(1), F(-18), F(-36), F(72)]
    cc = [F(-1), F(-6), F(0), F(8)]
    tc = [F(-24), F(36), F(-12), F(1)]
    ok(no_rational_root(mv), "72v^3-36v^2-18v+1 has no rational root")
    ok(no_rational_root(cc), "8c^3-6c-1 has no rational root")
    ok(no_rational_root(tc), "T^3-12T^2+36T-24 has no rational root")
    # m'(v) = 18(6v+1)(2v-1) >= 0 on [1/2,1]: unique root there.
    dv = 216 * v**2 - 72 * v - 18 - 18 * (6 * v + 1) * (2 * v - 1)
    ok(dv.iszero(), "derivative factorisation of the v-cubic")
    vlo, vhi = bisect_root(mv, F(1, 2), F(1), 200)
    clo, chi = bisect_root(cc, F(1, 2), F(1), 200)
    ok(vhi - vlo < F(1, 10**60), "isolation width")
    # consistency of the two isolations under v = (1+4c)/6
    ok((1 + 4 * clo) / 6 <= vhi and vlo <= (1 + 4 * chi) / 6,
       "v and c isolations agree")
    # all three real roots of the v-cubic, to show v_H is the largest
    ok(upoly_eval(mv, F(-1)) < 0 < upoly_eval(mv, F(0)), "root in (-1,0)")
    ok(upoly_eval(mv, F(0)) > 0 > upoly_eval(mv, F(1, 10)), "root in (0,1/10)")
    Tlo, Thi = 3 + 6 * vlo, 3 + 6 * vhi
    ok(F(31, 4) < Tlo and Thi < F(194, 25), "31/4 < T < 194/25")
    # T(T-6)^2 increases for T > 6, so T_H is the unique root above 6.
    ok(Tlo > 6, "T > 6")
    blo, bhi = Tlo * (Tlo - 6) / 4, Thi * (Thi - 6) / 4
    ok(3 < blo and bhi < F(342, 100), "3 < b < 3.42")
    ok(F(79, 100) < vlo and vhi < F(4, 5), "79/100 < v_H < 4/5")
    print("   v_H in (%s, %s)" % (dec(vlo, 25), dec(vhi, 25)))
    print("   cos(pi/9) in (%s, %s)" % (dec(clo, 25), dec(chi, 25)))
    print("   T in (%s, %s)" % (dec(Tlo, 25), dec(Thi, 25)))
    print("   b in (%s, %s)" % (dec(blo, 25), dec(bhi, 25)))
    # b^2 = 3T/2 and b^3 - 9b - 9 = 0 modulo the T-cubic
    T1 = P.var(0, 1)
    b = T1 * (T1 - 6) * F(1, 4)

    def red(p):  # reduce modulo T^3 = 12T^2 - 36T + 24
        c = dict(p.c)
        while True:
            hi_deg = max((k[0] for k in c if c[k] != 0), default=0)
            if hi_deg < 3:
                break
            a = c.pop((hi_deg,))
            d = hi_deg - 3
            for e, co in ((2, 12), (1, -36), (0, 24)):
                c[(d + e,)] = c.get((d + e,), 0) + a * co
            c = {k: x for k, x in c.items() if x != 0}
        return P(c, 1)
    ok(red(b * b - F(3, 2) * T1).iszero(), "b^2 = 3T/2")
    ok(red(b**3 - 9 * b - 9).iszero(), "b^3 - 9b - 9 = 0")
    # sqrt(3/8)/sqrt(T) = (T-6)/8  <=>  T (T-6)^2 = 24 with T > 6
    ok(red(T1 * (T1 - 6)**2 - 24).iszero(), "(T-6)^2/64 = 3/(8T)")
    # Hesse determinant 3/8 = b^2/(4T)
    ok(red(b * b - F(3, 8) * 4 * T1).iszero(), "b^2/(4T) = 3/8")
    # alpha_H and the isotropic surplus offset
    vv = P.var(0, 1)
    alpha = (1 - vv) * F(1, 3)
    ok((6 * alpha - 3 + (1 + 2 * vv)).iszero(), "6 alpha - 3 = -(1+2v)")
    ok((3 + 6 * vv - 3 * (1 + 2 * vv)).iszero(), "T = 3(1+2v)")
    return dict(vlo=vlo, vhi=vhi, Tlo=Tlo, Thi=Thi, blo=blo, bhi=bhi)


# ===================================================================== B
def part_b(K):
    print("B. Identities in the proof of thm:sharp-polar")
    n = 3
    s1, s2, s3 = (P.var(i, n) for i in range(n))
    e1 = s1 + s2 + s3
    e2 = s1 * s2 + s2 * s3 + s3 * s1
    e3 = s1 * s2 * s3
    l2 = s1**2 * s2**2 + s2**2 * s3**2 + s3**2 * s1**2
    ok((e2 * e2 - l2 - 2 * e3 * e1).iszero(),
       "e2(sigma)^2 = e2(lambda) + 2 e3(sigma) e1(sigma)")
    # with sum lambda = 3: e2(sigma) = (t^2-3)/2
    ok((e1 * e1 - (s1**2 + s2**2 + s3**2) - 2 * e2).iszero(),
       "t^2 = sum lambda + 2 e2(sigma)")
    r, S = P.var(0, 2), P.var(1, 2)
    g = (r * r - 3)**2 * F(1, 4) - 3 + S
    gp = r * (r * r - 3)
    num = 2 * r * gp - 2 * g          # numerator of phi' times 4 r^2
    ok((2 * num - (3 * (r * r - 1)**2 - 4 * S)).iszero(),
       "phi'(r) = (3(r^2-1)^2 - 4S)/(8 r^2)")
    U = P.var(0, 2)
    ok(((U - 3)**2 * F(1, 4) - 3 + S
        - (S - F(3, 4) + U * (U - 6) * F(1, 4))).iszero(),
       "((U-3)/2)^2 - 3 + S = S - 3/4 + b(U)")
    # moment algebra, nu as the only variable
    nu = P.var(0, 1)
    Ex, Ex2, Exy = F(1, 3), F(1, 6) + nu, F(1, 9)
    E1mS2 = 1 - 2 * 3 * Ex + 3 * Ex2 + 6 * Exy
    ok((E1mS2 - (F(1, 6) + 3 * nu)).iszero(), "E(1-S)^2 = 1/6 + 3 nu")
    EB, ESB = Ex / 3, 3 * (Ex2 * F(1, 3))
    E1mSB = EB - ESB
    ok((E1mSB - (F(1, 9) - (F(1, 6) + nu))).iszero(), "E(1-S)B")
    # E D^2 = E(1-S)^2 + 4 E(1-S)ReB + 2 Re E B^2 + 2 E|B|^2
    trM3_lb = (F(1, 6) + nu)**2
    trN3_lb = F(1, 27) + F(3, 2) * (F(1, 18) + nu)**2
    ED2_const = E1mS2 + 4 * E1mSB      # + 2 trM3 + 2 trN3
    ok((ED2_const - (-F(1, 18) - nu)).iszero(), "E D^2 = 2(trM3+trN3) - 1/18 - nu")
    ok((2 * (trM3_lb + trN3_lb) + ED2_const
        - (F(1, 12) + 5 * nu**2)).iszero(), "E D^2 >= 1/12 + 5 nu^2")
    # E D, E[D(S-3/4)], E(x-1/4)^2
    ED = 1 - 3 * Ex + 2 * EB
    ok(ED == F(2, 9) if not isinstance(ED, P) else (ED - F(2, 9)).iszero(),
       "E D = 2/9")
    EDx = (Ex - Ex2) * F(1, 3)
    EDS = 3 * EDx
    ok((EDS - F(3, 4) * F(2, 9) + nu).iszero(), "E D(S-3/4) = -nu")
    ok((Ex2 - Ex / 2 + F(1, 16) - (F(1, 16) + nu)).iszero(),
       "E(x-1/4)^2 = 1/16 + nu")
    # final gap modulo b^2 = 3T/2: variables (T, b, nu)
    T, b, nn = (P.var(i, 3) for i in range(3))
    lhs = 4 * (T + nn) * (F(1, 12) + 5 * nn**2)
    rhs = F(2, 9) * (b + F(5, 2) * nn)**2 - 2 * b * nn + 3 * nn
    gap = (lhs - rhs).subst_reduce(1, F(3, 2) * T)
    want = ((F(8, 9) * b - F(8, 3)) * nn + (20 * T - F(25, 18)) * nn**2
            + 20 * nn**3)
    ok((gap - want).iszero(), "gap = (8b/9-8/3)nu + (20T-25/18)nu^2 + 20nu^3")
    ok(F(8, 9) * K["blo"] - F(8, 3) > 0 and 20 * K["Tlo"] - F(25, 18) > 0,
       "gap coefficients positive")
    print("   linear gap coefficient 8b/9-8/3 >", dec(F(8, 9) * K["blo"] - F(8, 3), 6))
    # b(U) - b <= (5/2) nu when U = T + nu < 8
    ok(K["Thi"] + F(1, 6) < 8, "U < 8")
    ok((8 - 3) / F(2) == F(5, 2), "b'(8) = 5/2")


# ===================================================================== C
class W2:
    """Element x + y*omega of Q(omega), x, y Fractions."""
    __slots__ = ("x", "y")

    def __init__(self, x, y=0):
        self.x = F(x)
        self.y = F(y)

    def __add__(s, o):
        o = o if isinstance(o, W2) else W2(o)
        return W2(s.x + o.x, s.y + o.y)
    __radd__ = __add__

    def __neg__(s):
        return W2(-s.x, -s.y)

    def __sub__(s, o):
        return s + (-(o if isinstance(o, W2) else W2(o)))

    def __mul__(s, o):
        o = o if isinstance(o, W2) else W2(o)
        return W2(s.x * o.x - s.y * o.y, s.x * o.y + s.y * o.x - s.y * o.y)
    __rmul__ = __mul__

    def conj(s):
        return W2(s.x - s.y, -s.y)

    def norm(s):
        return s.x * s.x - s.x * s.y + s.y * s.y

    def inv(s):
        n = s.norm()
        c = s.conj()
        return W2(c.x / n, c.y / n)

    def iszero(s):
        return s.x == 0 and s.y == 0

    def real(s):
        assert s.y == 0
        return s.x


OMEGA = W2(0, 1)


def hesse_rays():
    """Unnormalised Hesse rays: cyclic shifts of (1, -omega^k, 0); norm^2 2."""
    rays = []
    for j in range(3):
        for k in range(3):
            root = W2(1)
            for _ in range(k):
                root = root * OMEGA
            x = [W2(1), -root, W2(0)]
            rays.append(x[j:] + x[:j])
    return rays


def ip(a, b):
    return sum((u.conj() * w for u, w in zip(a, b)), W2(0))


def det3(m):
    s = W2(0)
    for p in permutations(range(3)):
        sg = 1
        for i, j in combinations(range(3), 2):
            if p[i] > p[j]:
                sg = -sg
        s = s + sg * m[0][p[0]] * m[1][p[1]] * m[2][p[2]]
    return s


def rank_qomega(rows):
    rows = [list(r) for r in rows]
    rk, col = 0, 0
    ncol = len(rows[0])
    while rk < len(rows) and col < ncol:
        piv = next((i for i in range(rk, len(rows)) if not rows[i][col].iszero()), None)
        if piv is None:
            col += 1
            continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        iv = rows[rk][col].inv()
        rows[rk] = [z * iv for z in rows[rk]]
        for i in range(len(rows)):
            if i != rk and not rows[i][col].iszero():
                f = rows[i][col]
                rows[i] = [a - f * b for a, b in zip(rows[i], rows[rk])]
        rk += 1
        col += 1
    return rk


def part_c():
    print("C. Hesse configuration in Z[omega]")
    V = hesse_rays()
    ok(all(ip(v, v).real() == 2 for v in V), "unnormalised norm^2 = 2")
    for i, j in combinations(range(9), 2):
        g = ip(V[i], V[j])
        ok((g * g.conj()).real() == 1, "squared overlap 1/4")
    # frame: sum_i P_i = 3 I with P_i = v v^*/2
    for a in range(3):
        for b in range(3):
            s = sum((V[i][a] * V[i][b].conj() for i in range(9)), W2(0))
            ok((s - W2(6 if a == b else 0)).iszero(), "sum P_i = 3I")
    dep, ind = [], []
    for J in combinations(range(9), 3):
        M = [[V[J[c]][r] for c in range(3)] for r in range(3)]
        d = det3(M)
        n8 = (d * d.conj()).real()     # |det V0|^2 = det G0 = 8 det G
        if n8 == 0:
            dep.append(J)
        else:
            ok(n8 == 3, "det G = 3/8 on independent triples")
            ind.append(J)
    ok(len(dep) == 12 and len(ind) == 72, "12 dependent, 72 independent")
    for i, j in combinations(range(9), 2):
        ok(sum(1 for J in dep if i in J and j in J) == 1,
           "each pair lies in exactly one dependent triple")
    for i in range(9):
        ok(sum(1 for J in ind if i in J) == 24, "24 independent triples per label")
    # (G^2)_ii = 3/2 on every triple (pairwise overlaps 1/4)
    ok(1 + F(1, 4) + F(1, 4) == F(3, 2), "(G^2)_ii constant")
    # HS Gram of the P_i is (3I + J)/4: eigenvalues 3/4 (x8), 3 -> invertible
    ok(F(3, 4) + 9 * F(1, 4) == 3, "Gram (3I+J)/4 eigenvalue on ones")
    # dim W: rank of K -> ([K, P_i])_i over Q(omega) is 8
    Pm = [[[V[i][a] * V[i][b].conj() * F(1, 2) for b in range(3)] for a in range(3)]
          for i in range(9)]
    rows = []
    for a in range(3):
        for b in range(3):
            Kab = [[W2(1 if (r, s) == (a, b) else 0) for s in range(3)] for r in range(3)]
            row = []
            for i in range(9):
                for r in range(3):
                    for s in range(3):
                        z = W2(0)
                        for t in range(3):
                            z = z + Kab[r][t] * Pm[i][t][s] - Pm[i][r][t] * Kab[t][s]
                        row.append(z)
            rows.append(row)
    rk = rank_qomega(rows)
    ok(rk == 8, "commutator map has rank 8 (kernel = scalars)")
    # linear independence of the nine P_i over C
    rowsP = [[Pm[i][a][b] for a in range(3) for b in range(3)] for i in range(9)]
    ok(rank_qomega(rowsP) == 9, "the nine Hesse projectors are independent")
    ok(9 * 7 - 8 == 55, "dim W = 63 - 8 = 55")
    print("   12 dependent / 72 independent triples; commutator rank 8; dim W = 55")
    return V, ind


# ===================================================================== D
# Q(beta), beta^3 = 9 beta + 9, beta in (3,4): elements (a0, a1, a2)
def qb_mul(a, b):
    c0 = a[0] * b[0]
    c1 = a[0] * b[1] + a[1] * b[0]
    c2 = a[0] * b[2] + a[1] * b[1] + a[2] * b[0]
    c3 = a[1] * b[2] + a[2] * b[1]
    c4 = a[2] * b[2]
    # beta^3 = 9 beta + 9, beta^4 = 9 beta^2 + 9 beta
    return (c0 + 9 * c3, c1 + 9 * c3 + 9 * c4, c2 + 9 * c4)


def qb_add(a, b):
    return (a[0] + b[0], a[1] + b[1], a[2] + b[2])


def qb_neg(a):
    return (-a[0], -a[1], -a[2])


def qb_scal(q, a):
    return (q * a[0], q * a[1], q * a[2])


QB0 = (F(0), F(0), F(0))
QB1 = (F(1), F(0), F(0))
BETA = (F(0), F(1), F(0))


def qb_inv(a):
    """Solve a * x = 1 via the multiplication matrix (exact)."""
    cols = [qb_mul(a, e) for e in ((F(1), F(0), F(0)), (F(0), F(1), F(0)), (F(0), F(0), F(1)))]
    M = [[cols[j][i] for j in range(3)] + [F(1 if i == 0 else 0)] for i in range(3)]
    for c in range(3):
        p = next(r for r in range(c, 3) if M[r][c] != 0)
        M[c], M[p] = M[p], M[c]
        iv = 1 / M[c][c]
        M[c] = [z * iv for z in M[c]]
        for r in range(3):
            if r != c and M[r][c] != 0:
                f = M[r][c]
                M[r] = [x - f * y for x, y in zip(M[r], M[c])]
    x = (M[0][3], M[1][3], M[2][3])
    ok(qb_mul(a, x) == QB1, "inverse in Q(beta)")
    return x


class Z6:
    """Element x + y*omega with x, y in Q(beta)."""
    __slots__ = ("x", "y")

    def __init__(self, x, y=QB0):
        self.x, self.y = x, y

    def __add__(s, o):
        return Z6(qb_add(s.x, o.x), qb_add(s.y, o.y))

    def __sub__(s, o):
        return Z6(qb_add(s.x, qb_neg(o.x)), qb_add(s.y, qb_neg(o.y)))

    def __mul__(s, o):
        yy = qb_mul(s.y, o.y)
        return Z6(qb_add(qb_mul(s.x, o.x), qb_neg(yy)),
                  qb_add(qb_add(qb_mul(s.x, o.y), qb_mul(s.y, o.x)), qb_neg(yy)))

    def sc(s, q):  # multiply by an element of Q(beta)
        return Z6(qb_mul(s.x, q), qb_mul(s.y, q))

    def conj(s):
        return Z6(qb_add(s.x, qb_neg(s.y)), qb_neg(s.y))

    def iszero(s):
        return s.x == QB0 and s.y == QB0


def from_w2(z):
    return Z6((z.x, F(0), F(0)), (z.y, F(0), F(0)))


def mat(f):
    return [[f(i, j) for j in range(3)] for i in range(3)]


def mmul(A, B):
    return mat(lambda i, j: A[i][0] * B[0][j] + A[i][1] * B[1][j] + A[i][2] * B[2][j])


def madd(A, B):
    return mat(lambda i, j: A[i][j] + B[i][j])


def msub(A, B):
    return mat(lambda i, j: A[i][j] - B[i][j])


def mstar(A):
    return mat(lambda i, j: A[j][i].conj())


def msc(A, q):
    return mat(lambda i, j: A[i][j].sc(q))


def mzero(A):
    return all(A[i][j].iszero() for i in range(3) for j in range(3))


def madj(B):
    def entry(i, j):
        a, b = [h for h in range(3) if h != j]
        c, d = [h for h in range(3) if h != i]
        e = B[a][c] * B[b][d] - B[a][d] * B[b][c]
        return e if (i + j) % 2 == 0 else Z6(QB0) - e
    return mat(entry)


def madj_det(A):
    """Determinant by cofactor expansion along the first row."""
    return (A[0][0] * (A[1][1] * A[2][2] - A[1][2] * A[2][1])
            - A[0][1] * (A[1][0] * A[2][2] - A[1][2] * A[2][0])
            + A[0][2] * (A[1][0] * A[2][1] - A[1][1] * A[2][0]))


def mtr(A):
    return A[0][0] + A[1][1] + A[2][2]


Z0 = Z6(QB0)
Z1 = Z6(QB1)
ID = mat(lambda i, j: Z1 if i == j else Z0)


def real_coords(H):
    """Real coordinates of a Hermitian matrix over Q(beta)(omega).
    Off-diagonal x + y omega has real part x - y/2 and imaginary part y*sqrt3/2;
    tr(H H') = sum diag*diag' + 2 sum_{i<j} [(x-y/2)(x'-y'/2) + (3/4) y y']."""
    out = []
    for i in range(3):
        z = H[i][i]
        ok(z.y == QB0, "real diagonal")
        out.append(z.x)
    for i, j in ((0, 1), (0, 2), (1, 2)):
        z = H[i][j]
        ok((H[j][i] - z.conj()).iszero(), "Hermitian")
        out.append(qb_add(z.x, qb_scal(F(-1, 2), z.y)))
        out.append(z.y)
    return out


WEIGHTS = [F(1)] * 3 + [F(2), F(3, 2)] * 3


def rdot(a, b):
    s = QB0
    for w, x, y in zip(WEIGHTS, a, b):
        s = qb_add(s, qb_scal(w, qb_mul(x, y)))
    return s


def beta_bracket(steps):
    cub = [F(-9), F(-9), F(0), F(1)]   # x^3 - 9x - 9
    return bisect_root(cub, F(3), F(4), steps)


def qb_interval(a, lo, hi):
    """Enclosure of a0 + a1 beta + a2 beta^2 for beta in [lo, hi], beta > 0."""
    L = a[0] + sum(a[k] * (lo**k if a[k] > 0 else hi**k) for k in (1, 2))
    H = a[0] + sum(a[k] * (hi**k if a[k] > 0 else lo**k) for k in (1, 2))
    return L, H


def inertia(M):
    """Signs of consecutive leading principal minors by integer Bareiss
    elimination on a symmetric integer matrix (full copy). Returns
    (#positive, #negative); asserts that every leading minor is nonzero."""
    n = len(M)
    A = [row[:] for row in M]
    prev = 1
    pos = 0
    for k in range(n):
        piv = A[k][k]
        ok(piv != 0, "nonzero leading minor")
        if (piv > 0) == (prev > 0):
            pos += 1
        for i in range(k + 1, n):
            Aik = A[i][k]
            rowi = A[i]
            rowk = A[k]
            for j in range(k + 1, i + 1):
                q, r = divmod(rowi[j] * piv - Aik * A[j][k], prev)
                ok(r == 0, "exact Bareiss division")
                rowi[j] = q
        prev = piv
    return pos, n - pos


def part_d(V, ind, K):
    print("D. The 72 Hesse polar bases (independent construction)")
    t0 = time.time()
    # beta = b = T(T-6)/4 (root of x^3-9x-9 in (3,4)); T = 2 beta^2/3
    Tq = (F(0), F(0), F(2, 3))
    # check T satisfies its cubic inside Q(beta)
    T2 = qb_mul(Tq, Tq)
    T3 = qb_mul(T2, Tq)
    ok(qb_add(qb_add(T3, qb_scal(F(-12), T2)), qb_add(qb_scal(F(36), Tq), (F(-24), F(0), F(0)))) == QB0,
       "T = 2 beta^2/3 is a root of the T-cubic")
    tq = qb_scal(F(1, 6), qb_add(Tq, (F(-3), F(0), F(0))))      # v_H = (T-3)/6
    aq = qb_scal(F(1, 3), qb_add(QB1, qb_neg(tq)))              # alpha = (1-v_H)/3
    Vz = [[from_w2(z) for z in v] for v in V]
    Pz = [mat(lambda a, b, v=v: (v[a] * v[b].conj()).sc((F(1, 2), F(0), F(0)))) for v in Vz]
    Qz = [msub(ID, Pi) for Pi in Pz]
    beta2 = qb_mul(BETA, BETA)
    c_common = None
    blo_d, bhi_d = beta_bracket(200)
    signs = set()
    Lrows, Brows = [], []
    for J in ind:
        V0 = mat(lambda r, c, J=J: Vz[J[c]][r])
        G0 = mmul(mstar(V0), V0)
        # polar columns proportional to V0 [3 G0 + (2 beta^2 - 9) I] adj(2 beta G0 + 3 I)
        Mq = madd(msc(G0, (F(3), F(0), F(0))), msc(ID, qb_add(qb_scal(F(2), beta2), (F(-9), F(0), F(0)))))
        Nq = madd(msc(G0, qb_scal(F(2), BETA)), msc(ID, (F(3), F(0), F(0))))
        Y = mmul(mmul(V0, Mq), madj(Nq))
        YY = mmul(mstar(Y), Y)
        cval = YY[0][0]
        ok(cval.y == QB0, "real column norm")
        ok(mzero(msub(YY, msc(ID, cval.x))), "orthogonal columns of equal norm")
        if c_common is None:
            c_common = cval.x
        ok(cval.x == c_common, "same column norm for every triple")
        # V0^* Y is Hermitian with equal real diagonal (positive multiple of sqrt G)
        VY = mmul(mstar(V0), Y)
        ok(mzero(msub(VY, mstar(VY))), "V0^* Y Hermitian")
        ok(VY[0][0].y == QB0 and all((VY[i][i] - VY[0][0]).iszero() for i in range(3)),
           "constant real diagonal of sqrt G")
        # V0^* Y is definite, so Y/sqrt(c) is (plus or minus) the unitary
        # polar factor of V0: compare signs of the leading principal minors.
        m1 = VY[0][0]
        m2 = VY[0][0] * VY[1][1] - VY[0][1] * VY[1][0]
        m3 = madj_det(VY)
        sg = []
        for m in (m1, m2, m3):
            ok(m.y == QB0, "real minor")
            a, b = qb_interval(m.x, blo_d, bhi_d)
            ok(a > 0 or b < 0, "sign of minor decided")
            sg.append(1 if a > 0 else -1)
        ok(sg in ([1, 1, 1], [-1, 1, -1]), "V0^* Y definite")
        signs.add(tuple(sg))
        cinv = qb_inv(c_common)
        Lrow, Brow, Rsum_comm = {}, {}, mat(lambda i, j: Z0)
        for h, lab in enumerate(J):
            y = [Y[r][h] for r in range(3)]
            R = mat(lambda a, b: (y[a] * y[b].conj()).sc(cinv))
            # squared overlap tr(P R) = T/9
            trPR = mtr(mmul(Pz[lab], R))
            ok(trPR.y == QB0 and trPR.x == qb_scal(F(1, 9), Tq), "tr(P_i R_Ji) = T/9")
            comm = msub(mmul(Pz[lab], R), mmul(R, Pz[lab]))
            Rsum_comm = madd(Rsum_comm, comm)
            L = msub(R, madd(msc(Pz[lab], tq), msc(ID, aq)))
            ok(mtr(L).iszero(), "tr L = 0")
            ok(mzero(mmul(mmul(Pz[lab], L), Pz[lab])), "P L P = 0")
            QLQ = mmul(mmul(Qz[lab], L), Qz[lab])
            B = madd(L, msc(QLQ, (F(3), F(0), F(0))))
            Lrow[lab] = L
            Brow[lab] = B
        ok(mzero(Rsum_comm), "sum_i [P_i, R_Ji] = 0 (polar stationarity)")
        bc = mat(lambda i, j: Z0)
        for lab in J:
            bc = madd(bc, msub(mmul(Pz[lab], Brow[lab]), mmul(Brow[lab], Pz[lab])))
            ok(mtr(Brow[lab]).iszero() and mzero(mmul(mmul(Pz[lab], Brow[lab]), Pz[lab])),
               "B row: trace 0 and P B P = 0")
        ok(mzero(bc), "B row satisfies the commutator condition")
        Lrows.append(Lrow)
        Brows.append(Brow)
    ok(len(Brows) == 72, "72 rows")
    for lab in range(9):
        sB = mat(lambda i, j: Z0)
        sL = mat(lambda i, j: Z0)
        cnt = 0
        for Lr, Br in zip(Lrows, Brows):
            if lab in Br:
                cnt += 1
                sB = madd(sB, Br[lab])
                sL = madd(sL, Lr[lab])
        ok(cnt == 24 and mzero(sB) and mzero(sL), "zero column sums of B and L")
    print("   exact: orthonormal polar columns, tr(P R)=T/9, stationarity, rows in W, zero sums")
    print("   sign patterns of leading minors of V0^* Y:", sorted(signs))
    print("   construction time %.1f s" % (time.time() - t0))
    # Gram matrices over Q(beta)
    t0 = time.time()
    rc = lambda rows: [{lab: real_coords(H) for lab, H in r.items()} for r in rows]
    Bc, Lc = rc(Brows), rc(Lrows)

    def gram(rows):
        n = len(rows)
        G = [[None] * n for _ in range(n)]
        for i in range(n):
            for j in range(i + 1):
                s = QB0
                for lab in rows[i].keys() & rows[j].keys():
                    s = qb_add(s, rdot(rows[i][lab], rows[j][lab]))
                G[i][j] = G[j][i] = s
        return G
    GB, GL = gram(Bc), gram(Lc)
    print("   Gram matrices over Q(beta): %.1f s" % (time.time() - t0))
    lo, hi = beta_bracket(400)
    ok(F(3) < lo and hi < F(4), "beta in (3,4)")
    SCALE = 10**15

    def rounded(G):
        n = len(G)
        M = [[0] * n for _ in range(n)]
        for i in range(n):
            for j in range(i + 1):
                a, b = qb_interval(G[i][j], lo, hi)
                ok(b - a < F(1, 10**40), "tight enclosure")
                y = round(a * SCALE)
                ok(abs(a * SCALE - y) <= F(1, 2) + 1 and abs(b * SCALE - y) <= 1,
                   "rounding error at most 1/SCALE")
                M[i][j] = M[j][i] = y
        return M
    MB, ML = rounded(GB), rounded(GL)
    err = F(72, SCALE)       # Frobenius bound on the perturbation

    def count_above(M, mu):
        """number of eigenvalues of the rounded matrix strictly above mu,
        mu a rational with mu*SCALE integral; asserts nonsingularity."""
        s = mu * SCALE
        ok(s.denominator == 1, "integral shift")
        A = [[M[i][j] - (int(s) if i == j else 0) for j in range(len(M))] for i in range(len(M))]
        return inertia(A)[0]
    t0 = time.time()
    ok(count_above(MB, F(41, 50)) == 55, "55 eigenvalues of the B-Gram above 41/50")
    ok(F(41, 50) - err > F(81, 100), "41/50 - 72/10^15 > 81/100")
    # bracket the 55th eigenvalue
    a_, b_ = F(41, 50), F(1)
    ok(count_above(MB, b_) < 55, "fewer than 55 above 1")
    while b_ - a_ > F(1, 10**6):
        mid = (a_ + b_) / 2
        mid = F(round(mid * SCALE), SCALE)
        if count_above(MB, mid) >= 55:
            a_ = mid
        else:
            b_ = mid
    print("   55th eigenvalue of the B-Gram in [%s, %s] (+- 72e-15)" % (dec(a_, 8), dec(b_, 8)))
    ok(count_above(MB, F(1, 10**9)) == 55, "exactly 55 eigenvalues above 1e-9")
    # cross-check of the floating diagnostic rank.log (L-Gram multiplicities)
    want = {F(5, 100): 55, F(73, 1000): 39, F(8, 100): 31, F(5, 10): 28, F(1): 24, F(2): 16}
    got = {mu: count_above(ML, mu) for mu in want}
    ok(got == want, "L-Gram eigenvalue counts match rank.log")
    print("   L-Gram counts above thresholds:", {dec(k, 3): v for k, v in got.items()})
    print("   inertia computations: %.1f s" % (time.time() - t0))
    return a_, b_


# ===================================================================== E
def part_e(K):
    print("E. Scalar inequalities of thm:hesse-local")
    t = K["vhi"]                        # upper bound for v_H
    ok(t < F(4, 5), "t < 4/5")
    eps = F(1, 270)
    ok(F(18, 4) <= 9, "sqrt(18)/2 <= 3")
    lhs = F(10, 9) * 4 * t * eps
    rhs = (1 - 3 * eps) / 72
    ok(lhs < rhs, "(10/9) 4 t eps < (1 - 3 eps)/72 at eps = 1/270")
    ok(F(10, 9) * 4 * F(4, 5) * eps < rhs, "same with t = 4/5")
    # largest eps admitted by this inequality (with the true t)
    emax_lo = 1 / (72 * F(40, 9) * K["vhi"] + 3)
    print("   1/270 = %s; admissible up to eps < %s (= 1/%s)" % (
        dec(eps, 6), dec(emax_lo, 6), dec(1 / emax_lo, 2)))
    Es = F(9, 2500)
    ok(600 * t * t * Es < 2 * F(81, 100) * (1 - Es)**2, "600 t^2 E < 2(81/100)(1-E)^2 at E = 9/2500")
    ok(600 * F(4, 5)**2 * Es < 2 * F(81, 100) * (1 - Es)**2, "same with t = 4/5")
    ok(24 * 24 + 24 == 600, "(24)^2 + 24 = 600")
    ok(9 * F(1, 50)**2 == Es, "E_* <= 9 (1/50)^2")
    # largest operator radius r admitted: 600 t^2 9 r^2 < 1.62 (1 - 9 r^2)^2
    r = F(1, 50)
    while 600 * t * t * 9 * r * r < 2 * F(81, 100) * (1 - 9 * r * r)**2:
        r += F(1, 10000)
    print("   1/50 = 0.02; inequality fails first at r = %s" % dec(r, 4))
    # D_t invertibility / matching: 1 - 3 alpha = t
    vv = P.var(0, 1)
    ok((1 - 3 * (1 - vv) * F(1, 3) - vv).iszero(), "1 - 3 alpha = t")


# ===================================================================== F
def part_f(K):
    print("F. Scalar inequalities of thm:polar-stability")
    r = F(1, 10**4)
    eta = r * r
    Tlo, Thi, blo, bhi = K["Tlo"], K["Thi"], K["blo"], K["bhi"]
    bU = lambda u: u * (u - 6) / 4
    # (2): (10/9) b - 1/3 + (25/18) eta <= 4
    ok(F(10, 9) * bhi - F(1, 3) + F(25, 18) * eta < 4, "moment gap 4 eta")
    # weights
    pmin, pmax = F(1, 9) - 4 * r / 3, F(1, 9) + 4 * r / 3
    ok(F(9, 16) * (4 * r / 3)**2 == eta, "(9/16)(4r/3)^2 = eta")
    ok(pmin > F(11, 100) and pmax < F(112, 1000), "weights in (.11,.112)")
    ok(pmin * pmin > F(1, 100), "p_i p_j > 1/100, so sum delta^2 <= 100 r^2")
    # D(f-D) <= eta / (U * 6 p^3) <= 25 eta
    ok(1 / (Tlo * 6 * pmin**3) < 25, "D(f-D) <= 25 eta")
    # |f(3/4) - 3/8| <= eta
    up = F(5, 2) * (2 * bhi + F(5, 2) * eta) / (4 * Tlo)
    dn = F(3, 8) / Tlo
    ok(up < 1 and dn < 1, "|f(3/4)-3/8| <= eta")
    # f'(S) <= .23 on |S-3/4| <= 30 r
    ok((bU(Thi + eta) + 30 * r) / (2 * Tlo) < F(23, 100), "f' < .23")
    ok(eta + F(23, 100) * 30 * r < F(7, 10000), "|f-3/8| <= .0007")
    flo, fhi = F(3, 8) - F(7, 10000), F(3, 8) + F(7, 10000)
    ok(25 / (flo - F(18, 100)) < 130, "small: D <= 130 eta")
    ok(25 / F(18, 100) < 140, "large: f - D <= 140 eta")
    ok(flo - 140 * eta > F(374, 1000) and fhi < F(376, 1000), ".374 < D < .376")
    ok(5 * pmax * F(376, 1000) + 7 * pmax * 130 * eta < F(749, 1000) / 3, "<= 5 large too few")
    ok(7 * pmin * F(374, 1000) > F(751, 1000) / 3, "7 large too many")
    # phases
    ok(F(248, 1000)**2 < 4 * F(249, 1000)**3 and 4 * F(251, 1000)**3 < F(252, 1000)**2,
       "2 sqrt(xyz) in [.248,.252]")
    ok((1 + F(23, 100)) / F(248, 1000) < 5, "first derivative term < 5")
    ok(fhi + F(753, 1000) - 1 < F(13, 100) and flo + F(747, 1000) - 1 > 0, "numerator in (0,.13)")
    ok(F(13, 100) / (F(248, 1000) * 2 * F(249, 1000)) < 5, "second derivative term < 5")
    ok(4 * eta <= eta / F(248, 1000), "centre error <= eta/.248")
    ok((140 * eta + eta) / F(248, 1000) < 600 * eta, "141 eta/.248 < 600 eta")
    ok(5 * 30 * r + 600 * eta < F(16, 1000), "|Re zeta - 1/2| < .016")
    ok(1 / (1 - (F(1, 2) + F(16, 1000))**2) < F(125, 100)**2, "arccos' < 1.25")
    ok(F(125, 100) * 5 < 7 and F(125, 100) * 600 < 800, "q_J <= 7 sum delta + 800 eta")
    ok((130 * eta + F(753, 1000) - 1) / F(252, 1000) < -F(979, 1000), "small: Re zeta < -.979")
    ok(2 * (1 - F(979, 1000)) < F(21, 100)**2, "small: q < .21")
    ok(F(21, 100) + 3 * (7 * 30 * r + 800 * eta) < 1, "rounded product is -1")
    ok(1 + 2 * F(1, 2) + 1 == 3, "|1 + e^{i pi/3}|^2 = 3 > 1")
    ok(F(325, 10)**2 > 1050 and 10**2 > 84, "sqrt 1050 < 32.5, sqrt 84 < 10")
    ok(7 * F(325, 10) * r + 800 * 10 * eta < 230 * r, "large errors < 230 r")
    ok(F(2, 3) * F(5, 2) * 230**2 < 300**2, "slot h: (300 r)^2")
    ok(F(49, 100)**2 < F(249, 1000) and 10 / F(99, 100) < 11, "|sqrt x - 1/2| <= delta/.99")
    ok((11 + 150) * r < F(17, 1000), "||H - G|| < .017")
    ok(1 / (3 * pmin) < F(301, 100), "||G|| < 3.01")
    ok(9 * (4 * r / 3) == 12 * r, "max|1 - 9 p_i| <= 12 r")
    lat = 12 * r * F(301, 100)**2 + (2 * F(301, 100) + F(17, 1000) + 3) * F(17, 1000)
    ok(lat < F(1, 4), "||H^2 - 3H|| < 1/4")
    print("   ||H^2-3H|| bound =", dec(lat, 6))
    ok(1 / (3 * pmax) > 2, "V V^* > 2 I")
    ok((F(1, 2) + F(1, 3)) * F(17, 1000)**2 < F(1, 50)**2, "column distance < 1/50")
    # Eisenstein norm: nonzero a^2 - ab + b^2 >= 1
    ok(min(a * a - a * b + b * b for a in range(-3, 4) for b in range(-3, 4) if (a, b) != (0, 0)) == 1,
       "minimum nonzero Eisenstein norm 1")
    # cost criterion
    ok(1 + F(8, 10**9) < 1 / (1 - eta / (9 - Tlo)), "6L <= (1+8e-9)s suffices")
    ok(9 - Thi > 0, "9 - T > 0")
    # sharpness bookkeeping: equal isotropic costs have 6L = s exactly
    ok(6 * 1 == 3 * 2, "A_i = a(I - P_i): L = a, s = 6a")


def main():
    t0 = time.time()
    K = part_a()
    part_b(K)
    V, ind = part_c()
    part_e(K)
    part_f(K)
    part_d(V, ind, K)
    print("checks passed: %d; total time %.1f s" % (NCHECK, time.time() - t0))
    print("PASS")


if __name__ == "__main__":
    main()
