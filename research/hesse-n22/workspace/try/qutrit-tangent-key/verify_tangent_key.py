"""Exact (rational) checks for the tangent-key note. Standard library only.

A. Tangent tight-frame inheritance. If sum_j c_j P_j = I then, for each i, with K_i = I - P_i,
       sum_{j != i} c_j K_i P_j K_i = K_i.
   (Compress the cone identity by K_i; the i-th term vanishes.)  Checked on the Hesse SIC in Q(sqrt(-3)) and on a
   rational nine-ray cone with unequal weights built from three rational orthonormal bases.
B. Rank-one shadow. For W = K_i u u^* K_i:  tr(W^2) = (tr W)^2, hence the tangent-Bloch vector v has
   |v|^2 = 2 tr(W^2) - (tr W)^2 = (tr W)^2, i.e. |v_i(u)| = s_i(u).  Checked on rational data.
C. Lock constants. 2(1 - v)/3 equals 1/6 at v = 3/4, and equals (5 - 4c)/9 at v = t_3 = (1 + 4c)/6, where
   c = cos(pi/9) is the root of 8c^3 - 6c - 1 in (0.9396, 0.9397); so 0.137913 < (5 - 4c)/9 < 0.137915.
D. Mixing shadows. For a mixture with conditional mean shadow M/t = (s I + b.sigma)/2 on the tangent plane,
   lambda_max = (s + |b|)/2: checked through the characteristic polynomial identity
   det(x I - M/t) = (x - s/2)^2 - |b|^2/4 on rational Hermitian 2x2 data.
"""
from fractions import Fraction as F
import random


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
def mm(A, B): return [[sum((A[i][k]*B[k][j] for k in range(3)), K()) for j in range(3)] for i in range(3)]
def ma(A, B, s=1): return [[A[i][j] + kk(s)*B[i][j] for j in range(3)] for i in range(3)]
def sc(c, A): return [[kk(c)*A[i][j] for j in range(3)] for i in range(3)]
def eye(): return [[K(1) if i == j else K() for j in range(3)] for i in range(3)]
def proj(r):
    n = sum(((z*z.conj()).a for z in r), F(0))
    return [[r[a]*r[b].conj()*K(1/n) for b in range(3)] for a in range(3)]
def tr(A): t = A[0][0] + A[1][1] + A[2][2]; assert t.b == 0; return t.a


def inheritance(P, c):
    total = sc(0, eye())
    for p, w in zip(P, c): total = ma(total, sc(w, p))
    assert total == eye()
    for i in range(len(P)):
        Ki = ma(eye(), P[i], -1); acc = sc(0, eye())
        for j in range(len(P)):
            if j != i: acc = ma(acc, sc(c[j], mm(mm(Ki, P[j]), Ki)))
        assert acc == Ki, i


def check_A():
    w = K(F(-1, 2), F(1, 2)); rays = []
    for j in range(3):
        for k in range(3):
            base = [K(0), K(1), -(K(1) if k == 0 else (w if k == 1 else w*w))]
            rays.append([base[(col - j) % 3] for col in range(3)])
    inheritance([proj(r) for r in rays], [F(1, 3)]*9)
    U1 = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
    U2 = [[1, 2, 2], [2, 1, -2], [2, -2, 1]]                        # columns orthogonal, norm 3
    U3 = [[3, -4, 0], [4, 3, 0], [0, 0, 5]]                         # columns orthogonal, norm 5
    P, c = [], []
    for U, wt in ((U1, F(1, 2)), (U2, F(1, 3)), (U3, F(1, 6))):
        for col in range(3):
            P.append(proj([K(U[r][col]) for r in range(3)])); c.append(wt)
    assert sum(c) == 3 and len(set(c)) == 3
    inheritance(P, c)


def check_B_D():
    rnd = random.Random(7)
    g = lambda: K(rnd.randint(-5, 5), 0) + K(0, F(rnd.randint(-5, 5), 3))
    for _ in range(40):
        psi = [g(), g(), g()]; u = [g(), g(), g()]
        if all(z == 0 for z in psi) or all(z == 0 for z in u): continue
        Kp = ma(eye(), proj(psi), -1); W = mm(mm(Kp, proj(u)), Kp)
        assert tr(mm(W, W)) == tr(W)**2                              # rank one
    for _ in range(40):                                              # 2x2 Hermitian M = (s I + b.sigma)/2
        s, b1, b2, b3 = (F(rnd.randint(-9, 9), rnd.randint(1, 9)) for _ in range(4))
        m00, m11 = (s + b3)/2, (s - b3)/2; off2 = (b1*b1 + b2*b2)/4   # |m01|^2
        x = F(rnd.randint(-9, 9), 7)
        assert (x - m00)*(x - m11) - off2 == (x - s/2)**2 - (b1*b1 + b2*b2 + b3*b3)/4


def check_C():
    assert F(2, 3)*(1 - F(3, 4)) == F(1, 6)
    f = lambda c: 8*c**3 - 6*c - 1
    lo, hi = F(9396, 10000), F(9397, 10000); assert f(lo) < 0 < f(hi)
    for _ in range(60):
        mid = (lo + hi)/2
        if f(mid) < 0: lo = mid
        else: hi = mid
    # v = (1 + 4c)/6 gives 2(1 - v)/3 = (5 - 4c)/9, decreasing in c
    assert F(2, 3)*(1 - (1 + 4*lo)/6) == (5 - 4*lo)/9
    assert F(137913, 10**6) < (5 - 4*hi)/9 and (5 - 4*lo)/9 < F(137915, 10**6)


if __name__ == "__main__":
    check_A(); print("A. tangent tight-frame inheritance: Hesse (exact in Q(sqrt(-3))) and a rational unequal-weight cone")
    check_B_D(); print("B, D. rank-one shadow identity and lambda_max = (s + |b|)/2 identity on rational data")
    check_C(); print("C. lock constants: 1/6 at v = 3/4; 0.137913 < (5 - 4 cos(pi/9))/9 < 0.137915")
    print("ALL EXACT CHECKS PASSED")
