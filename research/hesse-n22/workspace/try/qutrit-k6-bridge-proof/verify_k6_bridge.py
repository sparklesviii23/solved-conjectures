"""Exact checks for Statement 1 (spectral sparsification, inherited weights). Standard library only.

Setting. Rank-one positive matrices A_i = c_i P_i (i = 1..9) on C^3 with sum_i A_i = I. For a triple T put
S_T = sum_{i in T} A_i. The six remaining matrices sum to I - S_T.

1. Universal expected characteristic polynomial. For every such family,
       (1/84) sum_T det(x I - S_T) = x^3 - x^2 + x/4 - 1/84.
   Reason: e_j of a sum of rank-one matrices is the sum of e_j over j-subsets (Cauchy-Binet), so
   sum_T e_j(S_T) = C(9-j, 3-j) e_j(I) = C(9-j, 3-j) C(3, j).  Checked exactly on the Hesse SIC and on a rational
   frame with unequal weights; and checked against Lemma 5.3 of Marcus-Spielman-Srivastava, Interlacing Families III,
   f(x) = ((m-k)!/m!) (x-1)^{-(m-d-k)} d^k/dx^k [(x-1)^{m-d} x^d]  at m = 9, d = 3, k = 3.
2. Root enclosure. p(x) = 84x^3 - 84x^2 + 21x - 1 has p'(x) = 21(2x-1)(6x-1) > 0 for x > 1/2, p(1/2) < 0, so exactly one
   root tau* above 1/2, and it is the largest root. 0.63673 < tau* < 0.63674.
3. Consequence, GIVEN the interlacing theorem (MSS III, Theorem 5.4 with Theorem 2.7; stated there for real vectors):
   some triple has lambda_max(S_T) <= tau*, hence (1 - tau*) I <= I - S_T <= I and the six remaining rays, with their
   inherited weights, have condition number at most 1/(1 - tau*) < 2.753.
This script certifies items 1 and 2 and the arithmetic of item 3. It does not re-prove the interlacing theorem.
"""
from fractions import Fraction as F
from itertools import combinations
from math import comb, factorial


class K:                                             # a + b sqrt(-3)
    __slots__ = ("a", "b")
    def __init__(s, a=0, b=0): s.a, s.b = F(a), F(b)
    def __add__(s, o): o = kk(o); return K(s.a + o.a, s.b + o.b)
    __radd__ = __add__
    def __sub__(s, o): o = kk(o); return K(s.a - o.a, s.b - o.b)
    def __neg__(s): return K(-s.a, -s.b)
    def __mul__(s, o): o = kk(o); return K(s.a*o.a - 3*s.b*o.b, s.a*o.b + s.b*o.a)
    __rmul__ = __mul__
    def conj(s): return K(s.a, -s.b)
    def __eq__(s, o): o = kk(o); return s.a == o.a and s.b == o.b


def kk(x): return x if isinstance(x, K) else K(x)
def proj(r, w):
    n = sum(((z*z.conj()).a for z in r), F(0))
    return [[r[a]*r[b].conj()*K(F(w)/n) for b in range(3)] for a in range(3)]
def madd(A, B): return [[A[i][j] + B[i][j] for j in range(3)] for i in range(3)]
def real(z): assert z.b == 0; return z.a
def esym(M):
    e1 = real(M[0][0] + M[1][1] + M[2][2])
    e2 = sum(real(M[i][i]*M[j][j] - M[i][j]*M[j][i]) for i, j in ((0, 1), (0, 2), (1, 2)))
    e3 = real(M[0][0]*(M[1][1]*M[2][2] - M[1][2]*M[2][1]) - M[0][1]*(M[1][0]*M[2][2] - M[1][2]*M[2][0]) + M[0][2]*(M[1][0]*M[2][1] - M[1][1]*M[2][0]))
    return e1, e2, e3


def check_family(A):
    tot = A[0]
    for a in A[1:]: tot = madd(tot, a)
    assert all(tot[i][j] == (1 if i == j else 0) for i in range(3) for j in range(3))
    sums = [F(0)]*3
    for T in combinations(range(9), 3):
        e = esym(madd(madd(A[T[0]], A[T[1]]), A[T[2]])); sums = [s + x for s, x in zip(sums, e)]
    assert sums == [F(comb(8, 2)*3), F(comb(7, 1)*3), F(comb(6, 0)*1)], sums
    assert [s/84 for s in sums] == [F(1), F(1, 4), F(1, 84)]


def frames():
    w = K(F(-1, 2), F(1, 2)); hes = []
    for j in range(3):
        for k in range(3):
            base = [K(0), K(1), -(K(1) if k == 0 else (w if k == 1 else w*w))]
            hes.append(proj([base[(c - j) % 3] for c in range(3)], F(1, 3)))
    U = ([[1, 0, 0], [0, 1, 0], [0, 0, 1]], F(1, 2)), ([[1, 2, 2], [2, 1, -2], [2, -2, 1]], F(1, 3)), ([[3, -4, 0], [4, 3, 0], [0, 0, 5]], F(1, 6))
    rat = [proj([K(M[r][c]) for r in range(3)], wt) for M, wt in U for c in range(3)]
    return hes, rat


def pmul(p, q):
    out = [F(0)]*(len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q): out[i+j] += a*b
    return out
def pder(p): return [k*p[k] for k in range(1, len(p))]


def check_mss_formula():
    m, d, k = 9, 3, 3
    xm1 = [F(-1), F(1)]; q = [F(1)]
    for _ in range(m - d): q = pmul(q, xm1)
    q = pmul(q, [F(0)]*d + [F(1)])                   # (x-1)^6 x^3
    for _ in range(k): q = pder(q)
    den = [F(1)]
    for _ in range(m - d - k): den = pmul(den, xm1)  # (x-1)^3
    target = [F(-1, 84), F(1, 4), F(-1), F(1)]
    lhs = [c*F(factorial(m - k), factorial(m)) for c in q]
    assert lhs == pmul(den, target) + [F(0)]*(len(lhs) - len(pmul(den, target)))


def root():
    p = lambda x: 84*x**3 - 84*x**2 + 21*x - 1
    assert p(F(1, 2)) < 0
    for x in (F(1, 2), F(3, 5), F(1), F(3)):         # p' = 21(2x-1)(6x-1), positive beyond 1/2
        assert 252*x*x - 168*x + 21 == 21*(2*x - 1)*(6*x - 1)
    lo, hi = F(63673, 100000), F(63674, 100000); assert p(lo) < 0 < p(hi)
    kappa_hi = 1/(1 - hi); assert kappa_hi < F(2753, 1000)
    assert F(3, 5) < lo                                # the proved tau* is above 3/5: it does not give kappa <= 5/2
    return lo, hi, kappa_hi


if __name__ == "__main__":
    hes, rat = frames(); check_family(hes); check_family(rat)
    print("1. sum over the 84 triples of (e1, e2, e3)(S_T) = (84, 21, 1) on Hesse and on a rational unequal-weight frame;")
    check_mss_formula(); print("   expected polynomial x^3 - x^2 + x/4 - 1/84 agrees with MSS III Lemma 5.3 at (m, d, k) = (9, 3, 3)")
    lo, hi, kap = root(); print("2. largest root tau* in (%s, %s); 1/(1 - tau*) < %.5f < 2.753" % (lo, hi, float(kap)))
    print("3. GIVEN the interlacing theorem: some triple has lambda_max(S_T) <= tau*, so the other six rays have kappa <= 2.753")
    print("ALL EXACT CHECKS PASSED")
