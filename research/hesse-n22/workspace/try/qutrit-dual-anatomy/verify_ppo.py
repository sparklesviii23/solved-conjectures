"""Exact certificate for the pair-plus-one family. Standard library only; exact arithmetic in Q(sqrt3, sqrt11).

SETTING. Rays psi_1 = (c, d, 0), psi_2 = (c, -d, 0), psi_3 = (0, 0, 1) with c^2 + d^2 = 1, overlap t = c^2 - d^2, s = 2cd.
A mixture N of labelled orthonormal bases passes the lock at v = 3/4 iff K_i N_i K_i <= (1/12) tr(N_i) K_i, K_i = I - P_i.

MIXTURE (sin a = 1/sqrt12, cos a = sqrt(11/12)):
  family A, weight 9/20 for each sign e = +-1:  (1,  cos a, -e sin a)/sqrt2 -> label 1,
                                                (1, -cos a,  e sin a)/sqrt2 -> label 2,   (0, sin a, e cos a) -> label 3
  family B, weight 1/20 for each choice j = 1, 2:  (1, 1, 0)/sqrt2 -> label 1, (1, -1, 0)/sqrt2 -> label 2, (0, 0, 1) -> label j

WHAT IS PROVED BY THIS SCRIPT (exact)
 1. For rational (c, d) with t just below t0 the mixture satisfies all three lock constraints: every principal minor of
    (1/12) tr(N_i) K_i - K_i N_i K_i is >= 0. Hence the three-label lock value is >= 3/4 there.   [lower bound, rigorous]
 2. For rational (c, d) with t just above t0 the same mixture violates the constraint of label 1.  [the family is sharp;
    this is NOT a proof that the lock value drops below 3/4 - that side is floating point only]
 3. The constraint of label 1 reduces to  63 - 3t <= (8 + 12 sqrt33) s; both sides are compared exactly at the test points.
 4. t0, the root of 63 - 3t = (8 + 12 sqrt33) sqrt(1 - t^2), is a root of
        q(x) = 22064113 x^4 - 3647700 x^3 - 5597642 x^2 + 640332 x - 499103,
    via the polynomial identity [9(21-x)^2 - 4816(1-x^2)]^2 - 192^2 * 33 (1-x^2)^2 = q(x), and q changes sign on
    [0.60630332290718204, 0.60630332290718205].
"""
from fractions import Fraction as F
from itertools import combinations


class Q4:                                            # a + b sqrt3 + c sqrt11 + d sqrt33
    __slots__ = ("v",)
    def __init__(s, a=0, b=0, c=0, d=0): s.v = (F(a), F(b), F(c), F(d))
    def __add__(s, o): o = q4(o); return Q4(*[x + y for x, y in zip(s.v, o.v)])
    __radd__ = __add__
    def __sub__(s, o): o = q4(o); return Q4(*[x - y for x, y in zip(s.v, o.v)])
    def __rsub__(s, o): return q4(o) - s
    def __neg__(s): return Q4(*[-x for x in s.v])
    def __mul__(s, o):
        o = q4(o); a, b, c, d = s.v; e, f, g, h = o.v
        return Q4(a*e + 3*b*f + 11*c*g + 33*d*h, a*f + b*e + 11*(c*h + d*g), a*g + c*e + 3*(b*h + d*f), a*h + d*e + b*g + c*f)
    __rmul__ = __mul__
    def __eq__(s, o): return s.v == q4(o).v
    def sign(s):                                     # exact sign; only elements of Q(sqrt33) occur
        a, b, c, d = s.v; assert b == 0 and c == 0, "element outside Q(sqrt33)"
        if d == 0: return (a > 0) - (a < 0)
        if a == 0: return (d > 0) - (d < 0)
        if (a > 0) == (d > 0): return 1 if a > 0 else -1
        big = a*a - 33*d*d                           # sign(a + d sqrt33) with opposite signs: compare a^2 with 33 d^2
        return (1 if a > 0 else -1)*((big > 0) - (big < 0))


def q4(x): return x if isinstance(x, Q4) else Q4(x)
SIN, COS = Q4(0, F(1, 6)), Q4(0, 0, 0, F(1, 6))     # sin a = sqrt3/6, cos a = sqrt33/6
assert SIN*SIN == F(1, 12) and COS*COS == F(11, 12)


def outer(u, n2): return [[u[i]*u[j]*F(1, n2) for j in range(3)] for i in range(3)]
def madd(A, B, w): return [[A[i][j] + w*B[i][j] for j in range(3)] for i in range(3)]
def mmul(A, B): return [[sum((A[i][k]*B[k][j] for k in range(3)), Q4()) for j in range(3)] for i in range(3)]
def dot(u, v): return sum((x*y for x, y in zip(u, v)), Q4())


def minors(M):
    out = [M[i][i] for i in range(3)] + [M[i][i]*M[j][j] - M[i][j]*M[j][i] for i, j in combinations(range(3), 2)]
    out.append(M[0][0]*(M[1][1]*M[2][2] - M[1][2]*M[2][1]) - M[0][1]*(M[1][0]*M[2][2] - M[1][2]*M[2][0]) + M[0][2]*(M[1][0]*M[2][1] - M[1][1]*M[2][0]))
    return out


def mixture(c, d):
    """returns the smallest sign over all principal minors, per label."""
    assert c*c + d*d == 1
    rays = [(Q4(c), Q4(d), Q4(0)), (Q4(c), Q4(-d), Q4(0)), (Q4(0), Q4(0), Q4(1))]
    Z = [[Q4() for _ in range(3)] for _ in range(3)]; N = [Z, Z, Z]; tr = [F(0)]*3
    def add(vec, n2, label, w):
        N[label] = madd(N[label], outer(vec, n2), w); tr[label] += w
    for e in (1, -1):
        b = [((Q4(1), COS, -e*SIN), 2), ((Q4(1), -COS, e*SIN), 2), ((Q4(0), SIN, e*COS), 1)]
        for (u, nu), (w, nw) in combinations(b, 2): assert dot(u, w) == 0          # orthogonal
        for u, nu in b: assert dot(u, u) == nu                                     # norms
        for lab, (u, nu) in enumerate(b): add(u, nu, lab, F(9, 20))
    for j in (0, 1):
        add((Q4(1), Q4(1), Q4(0)), 2, 0, F(1, 20)); add((Q4(1), Q4(-1), Q4(0)), 2, 1, F(1, 20)); add((Q4(0), Q4(0), Q4(1)), 1, j, F(1, 20))
    assert sum(tr) == 3 and tr == [F(21, 20), F(21, 20), F(9, 10)]
    res = []
    for i in range(3):
        P = outer(rays[i], 1); K = [[(Q4(1) if a == b else Q4()) - P[a][b] for b in range(3)] for a in range(3)]
        KNK = mmul(mmul(K, N[i]), K); M = [[F(1, 12)*tr[i]*K[a][b] - KNK[a][b] for b in range(3)] for a in range(3)]
        res.append(min(m.sign() for m in minors(M)))
    return res


def point(r):                                        # rational point on the circle: c = cos(theta/2), d = sin(theta/2)
    c = (1 - r*r)/(1 + r*r); d = 2*r/(1 + r*r); return c, d, c*c - d*d, 2*c*d


def scalar(t, s):                                    # sign of (8 + 12 sqrt33) s - (63 - 3t)
    return Q4(8*s - 63 + 3*t, 0, 0, 12*s).sign()


def polynomial():
    def pmul(a, b):
        out = [0]*(len(a) + len(b) - 1)
        for i, x in enumerate(a):
            for j, y in enumerate(b): out[i + j] += x*y
        return out
    def padd(a, b, k=1):
        n = max(len(a), len(b)); a = a + [0]*(n - len(a)); b = b + [0]*(n - len(b)); return [x + k*y for x, y in zip(a, b)]
    A = padd(pmul([21, -1], [21, -1]), [0], 0); A = [9*x for x in A]; one_minus = [1, 0, -1]       # low degree first
    L = padd(A, [4816*x for x in one_minus], -1); lhs = padd(pmul(L, L), [192*192*33*x for x in pmul(one_minus, one_minus)], -1)
    q = [-499103, 640332, -5597642, -3647700, 22064113]
    assert lhs == q, lhs
    ev = lambda x: sum(cf*x**k for k, cf in enumerate(q))
    lo, hi = F(60630332290718204, 10**17), F(60630332290718205, 10**17)
    assert ev(lo) < 0 < ev(hi)
    # the right branch: at lo, 63 - 3t > 0 and 9(21-t)^2 - 4816(1-t^2) > 0 (= 192 sqrt33 (1-t^2))
    assert 63 - 3*lo > 0 and sum(cf*lo**k for k, cf in enumerate(L)) > 0
    return lo, hi


if __name__ == "__main__":
    lo, hi = polynomial(); print("t0 is a root of 22064113 x^4 - 3647700 x^3 - 5597642 x^2 + 640332 x - 499103 in [%s, %s]" % (float(lo), float(hi)))
    # r = tan(theta/4); t decreases as r grows. r0 is about 0.234.
    r_below, r_above = F(238, 1000), F(230, 1000)
    # refine the two rational parameters by bisection on the exact scalar inequality
    a, b = r_above, r_below                          # a: t above t0 (infeasible), b: t below t0 (feasible)
    assert scalar(*point(b)[2:]) > 0 > scalar(*point(a)[2:])
    for _ in range(40):
        m = (a + b)/2
        if scalar(*point(m)[2:]) >= 0: b = m
        else: a = m
    tb, ta = point(b)[2], point(a)[2]; assert ta > hi > lo > tb or (ta > tb and tb < hi and ta > lo)
    assert tb < hi and ta > lo and ta - tb < F(1, 10**10)
    fb, fa = mixture(*point(b)[:2]), mixture(*point(a)[:2])
    print("t = %.15f (below t0): smallest principal-minor signs per label %s  -> mixture feasible, lock value >= 3/4" % (float(tb), fb))
    print("t = %.15f (above t0): smallest principal-minor signs per label %s  -> this mixture infeasible" % (float(ta), fa))
    assert min(fb) >= 0 and min(fa) < 0 and fa[2] >= 0
    for r in (F(6, 25), F(1, 4), F(3, 10), F(2, 5), F(41, 100)):
        c, d, t, s = point(r); assert min(mixture(c, d)) >= 0 and scalar(t, s) >= 0
    for r in (F(1, 20), F(1, 10), F(1, 5), F(23, 100)):
        c, d, t, s = point(r); assert min(mixture(c, d)) < 0 and scalar(t, s) < 0
    print("feasibility of the mixture agrees with 63 - 3t <= (8 + 12 sqrt33) s at 9 further rational points (t from 0.014 to 0.98)")
    print("ALL EXACT CHECKS PASSED")
