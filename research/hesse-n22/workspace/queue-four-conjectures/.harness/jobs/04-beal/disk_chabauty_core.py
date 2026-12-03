"""2-adic Chabauty on the dyadic disk of X: v^3 = u^5 + 2.

Disk: u = s^-3, v = s^-5 (1+2 s^15)^(1/3), s in 2Z_2 (v_2(u) = -3j, j>=1).
Logs (common factor -3 dropped): H_n(s) = sum_k binom(-b/3,k) 2^k s^(n+15k)/(n+15k),
for omega = u^a du / v^b, n = 5b - 3(a+1):
   (a,b)=(2,2)->n=1, (0,1)->n=2, (1,2)->n=4, (0,2)->n=7.
G1 = P - inf, P=(-1,1), s=-1.
G2 = D1 - 3 inf, D1: u^3+u^2+1=0, v=-(1+u+u^2) (points over Q_8, 2 inert).
"""
from fractions import Fraction
import sys

N = 400          # working 2-adic absolute precision (bits) for integers mod 2^N
K = 260          # series terms
MOD = 1 << N
NS = [1, 2, 4, 7]
BOF = {1: 2, 2: 1, 4: 2, 7: 2}

def v2(x):
    if x == 0:
        return 10 ** 9
    x = abs(x); c = 0
    while x % 2 == 0:
        x //= 2; c += 1
    return c

def binom_frac(x, k):
    r = Fraction(1)
    for i in range(k):
        r = r * (x - i) / (i + 1)
    return r

# 2-adic number as (val, unit) with unit odd int mod 2^N ; zero -> None
class Q2:
    __slots__ = ("v", "u")
    def __init__(self, v, u):
        self.v, self.u = v, u
    @staticmethod
    def frac(fr):
        fr = Fraction(fr)
        if fr == 0:
            return Q2(10 ** 9, 0)
        a, b = fr.numerator, fr.denominator
        va, vb = v2(a), v2(b)
        a >>= va; b >>= vb
        return Q2(va - vb, a * pow(b, -1, MOD) % MOD)
    def iszero(self):
        return self.v >= 10 ** 8
    def __mul__(self, o):
        if self.iszero() or o.iszero():
            return Q2(10 ** 9, 0)
        return Q2(self.v + o.v, self.u * o.u % MOD)
    def __add__(self, o):
        if self.iszero(): return o
        if o.iszero(): return self
        a, b = (self, o) if self.v <= o.v else (o, self)
        d = b.v - a.v
        if d >= N:
            return a
        s = (a.u + (b.u << d)) % MOD
        if s == 0:
            return Q2(10 ** 9, 0)
        e = v2(s)
        return Q2(a.v + e, (s >> e))
    def __neg__(self):
        return Q2(self.v, (-self.u) % MOD)
    def __sub__(self, o):
        return self + (-o)
    def inv(self):
        return Q2(-self.v, pow(self.u, -1, MOD))
    def __truediv__(self, o):
        return self * o.inv()
    def __repr__(self):
        return f"2^{self.v}*{self.u % 1024}..." if not self.iszero() else "0"

# ---- Z_8 = Z_2[t]/(t^3+t^2+1), elements as 3 ints mod 2^N ----
def z8mul(x, y):
    a = [0] * 5
    for i in range(3):
        for j in range(3):
            a[i + j] += x[i] * y[j]
    # t^3 = -t^2 - 1 ; t^4 = t*t^3 = -t^3 - t = t^2 + 1 - t
    c0, c1, c2 = a[0], a[1], a[2]
    # t^3 -> -1 - t^2
    c0 -= a[3]; c2 -= a[3]
    # t^4 -> 1 - t + t^2
    c0 += a[4]; c1 -= a[4]; c2 += a[4]
    return [c0 % MOD, c1 % MOD, c2 % MOD]

def z8pow(x, e):
    r = [1, 0, 0]
    b = x
    while e:
        if e & 1:
            r = z8mul(r, b)
        b = z8mul(b, b)
        e >>= 1
    return r

def z8inv(x):
    # Newton: y <- y(2 - x y), start from residue inverse in F_8
    # find residue inverse by brute force over F_8
    for a in range(2):
        for b in range(2):
            for c in range(2):
                y = [a, b, c]
                p = z8mul(x, y)
                if p[0] % 2 == 1 and p[1] % 2 == 0 and p[2] % 2 == 0:
                    break
            else:
                continue
            break
        else:
            continue
        break
    for _ in range(12):
        xy = z8mul(x, y)
        two_minus = [(2 - xy[0]) % MOD, (-xy[1]) % MOD, (-xy[2]) % MOD]
        y = z8mul(y, two_minus)
    assert z8mul(x, y) == [1, 0, 0]
    return y

def z8cuberoot(x):
    # unique cube root in Z_8 of a unit x: Newton y <- y - (y^3 - x)/(3 y^2)
    for a in range(2):
        for b in range(2):
            for c in range(2):
                y = [a, b, c]
                d = z8pow(y, 3)
                if all((d[i] - x[i]) % 2 == 0 for i in range(3)) and (a or b or c):
                    break
            else:
                continue
            break
        else:
            continue
        break
    inv3 = pow(3, -1, MOD)
    for _ in range(14):
        d = z8pow(y, 3)
        num = [(d[i] - x[i]) % MOD for i in range(3)]
        den = z8inv(z8mul([3, 0, 0], z8mul(y, y)))
        corr = z8mul(num, den)
        y = [(y[i] - corr[i]) % MOD for i in range(3)]
    assert z8pow(y, 3) == [xi % MOD for xi in x]
    return y

def trace(x):
    # Tr(1)=3, Tr(t)=-1, Tr(t^2)=1
    return (3 * x[0] - x[1] + x[2]) % MOD

def signed(x):
    x %= MOD
    return x - MOD if x > MOD // 2 else x

# ---- series coefficients as Q2 ----
COEF = {}  # (n,k) -> Q2 of binom(-b/3,k) 2^k /(n+15k)
for n in NS:
    b = BOF[n]
    for k in range(K):
        COEF[(n, k)] = Q2.frac(binom_frac(Fraction(-b, 3), k) * 2 ** k / (n + 15 * k))

def H_rational(s):
    """H_n(s) for s in Z_2 given as Fraction."""
    out = []
    for n in NS:
        acc = Q2(10 ** 9, 0)
        sq = Q2.frac(s)
        for k in range(K):
            acc = acc + COEF[(n, k)] * Q2.frac(Fraction(s) ** (n + 15 * k))
        out.append(acc)
    return out

def H_trace_z8(s):
    """sum over conjugates of H_n(s) with s in Z_8 (unit)."""
    out = []
    pw = {}
    for n in NS:
        acc = Q2(10 ** 9, 0)
        for k in range(K):
            m = n + 15 * k
            if m not in pw:
                pw[m] = z8pow(s, m)
            tr = trace(pw[m])
            acc = acc + COEF[(n, k)] * Q2.frac(signed(tr)) if tr else acc
        out.append(acc)
    return out

if __name__ == "__main__":
    # G1
    L1 = H_rational(Fraction(-1))
    # G2: u = t, s = u^(-1/3)
    u = [0, 1, 0]
    s = z8cuberoot(z8inv(u))
    # sanity: s^-5 (1+2 s^15)^(1/3) == -(1+u+u^2)
    s15 = z8pow(s, 15)
    w = z8cuberoot([(1 + 2 * s15[0]) % MOD, 2 * s15[1] % MOD, 2 * s15[2] % MOD])
    vpar = z8mul(z8pow(z8inv(s), 5), w)
    vtrue = [(-1) % MOD, (-1) % MOD, (-1) % MOD]
    print("v-branch check:", vpar == vtrue)
    L2 = H_trace_z8(s)
    print("log G1 vals:", [x.v for x in L1])
    print("log G2 vals:", [x.v for x in L2])

    # annihilators: c . L1 = c . L2 = 0, c = (c1,c2,c4,c7)
    # basis: fix (c4,c7) = (1,0) and (0,1), solve for c1,c2.
    a11, a12, a21, a22 = L1[0], L1[1], L2[0], L2[1]
    det = a11 * a22 - a12 * a21
    print("det12 val:", det.v)
    basis = []
    for col in (2, 3):
        r1, r2 = -L1[col], -L2[col]
        c1 = (r1 * a22 - a12 * r2) / det
        c2 = (a11 * r2 - r1 * a21) / det
        c = {1: c1, 2: c2, 4: Q2(0, 1) if col == 2 else Q2(10 ** 9, 0), 7: Q2(0, 1) if col == 3 else Q2(10 ** 9, 0)}
        basis.append(c)
        # check
        chk1 = c[1] * L1[0] + c[2] * L1[1] + c[4] * L1[2] + c[7] * L1[3]
        chk2 = c[1] * L2[0] + c[2] * L2[1] + c[4] * L2[2] + c[7] * L2[3]
        print("annihilator", col, "vals c1,c2,c4,c7:", [c[n].v for n in NS], "check vals:", chk1.v, chk2.v)

    def series_vals(c, maxm=200):
        """valuation of coefficient of s^m in F = sum c_n H_n."""
        coeffs = {}
        for n in NS:
            if c[n].iszero():
                continue
            for k in range(K):
                m = n + 15 * k
                if m > maxm:
                    break
                term = c[n] * COEF[(n, k)]
                coeffs[m] = coeffs.get(m, Q2(10 ** 9, 0)) + term
        return coeffs

    import itertools
    # Try combinations x*basis0 + y*basis1 with small x,y and report Strassmann index on v(s)>=1
    best = None
    for x, y in [(1, 0), (0, 1), (1, 1), (1, -1), (1, 2), (2, 1), (1, -2), (2, -1), (1, 3), (3, 1), (1, 4), (4, 1)]:
        c = {n: Q2.frac(x) * basis[0][n] + Q2.frac(y) * basis[1][n] for n in NS}
        co = series_vals(c)
        # Strassmann on s=2t: valuation of a_m 2^m
        vals = {m: co[m].v + m for m in co if not co[m].iszero()}
        mn = min(vals.values())
        Nidx = max(m for m in vals if vals[m] == mn)
        print(f"comb ({x},{y}): low terms", {m: co[m].v for m in sorted(co) if m <= 22}, " Strassmann N =", Nidx, "minval", mn)
