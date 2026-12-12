"""Exact constants and worked examples for the #89 ququart bound and its 7/10 qutrit dependency.

Standard library only.  Usage:

    python3 -I ququart_examples.py TRY

TRY is research/hesse-n22/workspace/try at commit a8257b9.  The script reads
the data from verify_transfer.pyz (and its nested member qutrit.pyz).  It
reimplements every check it prints with fractions.Fraction; the only code it
takes from the archive is the function ``minors`` of star_base.py, which is
the definition of the STAR simulator's matrix entries (Section on the
ququart ternary simulator).  That function is evaluated on a polynomial
argument, so the four repeated-draw polynomials U, V, Y, X are obtained
symbolically and compared with the verifier's own interpolation.

Sections of the output:
  [1] small-minimum constants (ququart 3/5, qutrit 7/10, and the 141/200 tail),
  [2] constants of the dimension-four STAR simulator and the polynomials U,V,Y,X,
  [3] the spare-line identity E[D Q | X] = (I - X)/8 on an exact example,
  [4] worked ququart row cell and pair polynomial (profile 3-5_47-50_1-1.json),
  [5] worked 7/10 row cell and pair polynomial (band 7_10-min-337_1000-347_1000.json).
"""
import io
import json
import sys
import types
import zipfile
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, isqrt
from pathlib import Path

ARCHIVE = "free-mass-cover/ququart/transfer/verify_transfer.pyz"


# ---------------------------------------------------------------- polynomials
class Poly:
    """Univariate polynomial with Fraction coefficients (low degree first)."""

    def __init__(self, c):
        c = [F(x) for x in c]
        while len(c) > 1 and c[-1] == 0:
            c.pop()
        self.c = c

    @staticmethod
    def lift(o):
        return o if isinstance(o, Poly) else Poly([o])

    def __add__(self, o):
        o = Poly.lift(o)
        n = max(len(self.c), len(o.c))
        return Poly([(self.c[i] if i < len(self.c) else 0) + (o.c[i] if i < len(o.c) else 0) for i in range(n)])
    __radd__ = __add__

    def __neg__(self):
        return Poly([-x for x in self.c])

    def __sub__(self, o):
        return self + (-Poly.lift(o))

    def __rsub__(self, o):
        return Poly.lift(o) - self

    def __mul__(self, o):
        o = Poly.lift(o)
        r = [F(0)] * (len(self.c) + len(o.c) - 1)
        for i, a in enumerate(self.c):
            for j, b in enumerate(o.c):
                r[i + j] += a * b
        return Poly(r)
    __rmul__ = __mul__

    def __truediv__(self, o):
        assert not isinstance(o, Poly)
        return Poly([x / F(o) for x in self.c])

    def __pow__(self, n):
        r = Poly([1])
        for _ in range(n):
            r = r * self
        return r

    def deg(self):
        return len(self.c) - 1

    def __call__(self, x):
        return sum(c * x**i for i, c in enumerate(self.c))

    def div_one_minus_x(self):
        """Exact quotient by (1 - x); asserts zero remainder."""
        n = self.deg()
        rem = list(self.c) + [F(0)]
        q = [F(0)] * max(n, 1)
        for i in range(n):
            q[i] = rem[i]
            rem[i] -= q[i]
            rem[i + 1] += q[i]
        assert all(r == 0 for r in rem), "not divisible by 1-x"
        return Poly(q)


def bernstein_interval(coeffs, lo, hi):
    """Bernstein coefficients of sum coeffs[i] x^i on [lo, hi]."""
    n = len(coeffs) - 1
    # substitute x = lo + (hi-lo) t, then convert power basis in t to Bernstein.
    t = Poly([lo, hi - lo])
    q = Poly([0])
    for i, c in enumerate(coeffs):
        q = q + c * t**i
    a = q.c + [F(0)] * (n + 1 - len(q.c))
    return [sum(F(comb(j, i), comb(n, i)) * a[i] for i in range(j + 1)) for j in range(n + 1)]


def certify_nonneg(coeffs, lo, hi, depth=0, log=None):
    """Bernstein subdivision proof that a polynomial is >= 0 on [lo, hi]."""
    b = bernstein_interval(coeffs, lo, hi)
    if log is not None:
        log.append((lo, hi, b))
    if min(b) >= 0:
        return True
    if b[0] < 0 or b[-1] < 0:
        return False
    assert depth < 24
    mid = (lo + hi) / 2
    return certify_nonneg(coeffs, lo, mid, depth + 1, log) and certify_nonneg(coeffs, mid, hi, depth + 1, log)


def collocation_inverse(n):
    """Inverse of the Bernstein collocation matrix at the points i/n."""
    M = [[F(comb(n, j)) * F(i, n)**j * (1 - F(i, n))**(n - j) for j in range(n + 1)] for i in range(n + 1)]
    A = [row[:] + [F(int(i == j)) for j in range(n + 1)] for i, row in enumerate(M)]
    for c in range(n + 1):
        piv = next(r for r in range(c, n + 1) if A[r][c])
        A[c], A[piv] = A[piv], A[c]
        A[c] = [x / A[c][c] for x in A[c]]
        for r in range(n + 1):
            if r != c and A[r][c]:
                A[r] = [a - A[r][c] * b for a, b in zip(A[r], A[c])]
    return [row[n + 1:] for row in A]


INV3, INV2 = collocation_inverse(3), collocation_inverse(2)


def tensor_bernstein(vals):
    """vals[a][b] = value at (a/3, b/2) of the cell; returns 4x3 Bernstein coefficients."""
    return [[sum(INV3[ia][a] * INV2[ib][b] * vals[a][b] for a, b in product(range(4), range(3)))
             for ib in range(3)] for ia in range(4)]


def fs(x):
    return str(F(x))


# ---------------------------------------------------------------- [1] tails
def small_tails():
    print("[1] Small normalized minimum")
    v = F(3, 5)
    A, B = F(23, 200), F(7, 500)
    print("  ququart: v = 3/5, alpha = (1-v)/4 =", (1 - v) / 4, ", 2*alpha =", 2 * (1 - v) / 4, ", R =", 4 / (1 - v) - 3)
    # l(x) y <= A x + B y on y <= min(1-x, v sqrt(1-x)); t = sqrt(1-x).
    p1 = [A, 0, -A - F(1, 2) + B, F(1, 2)]          # t in [0, v], y = t^2
    p2 = [A, -v * (F(1, 2) - B), v / 2 - A, 0]       # t in [v, 1], y = v t
    log1, log2 = [], []
    ok1 = certify_nonneg(p1, F(0), v, log=log1)
    ok2 = certify_nonneg(p2, v, F(1), log=log2)
    print("  A x + B y - l(x) y at y = t^2, t in [0,3/5]: coefficients", [fs(c) for c in p1], "nonneg:", ok1,
          "pieces", len(log1))
    for lo, hi, b in log1:
        print("     piece", fs(lo), fs(hi), "Bernstein", [fs(c) for c in b])
    print("  A x + B y - l(x) y at y = v t, t in [3/5,1]: coefficients", [fs(c) for c in p2], "nonneg:", ok2,
          "pieces", len(log2))
    for lo, hi, b in log2:
        print("     piece", fs(lo), fs(hi), "Bernstein", [fs(c) for c in b])
    r = F(1323, 500)
    S = 4 * r / (16 * (1 + r)**2)
    pair = F(8, 3) * (A * (F(1, 4) - S) + B / 4)
    lower = F(1, 5) - pair - v * F(43, 100) / 2
    print("  r = 1323/500, r^2 =", r * r, "> 7:", r * r > 7)
    print("  S_lower = 4r/(16(1+r)^2) =", S)
    print("  matched-column cost bound (8/3)(A(1/4 - S) + B/4) =", pair)
    print("  surplus bound at m = 43/100: 1/5 - pair - (3/5)(43/100)/2 =", lower, "=", float(lower))
    mstar = (F(1, 5) - pair) * 2 / v
    print("  largest m with positive bound (same constants):", mstar, "=", float(mstar))
    v = F(7, 10)
    rh = F(99, 35)
    S = 4 * rh / (9 * (1 + rh)**2)
    q = F(53, 70)
    a = F(1, 2) - 3 * q / 4 + q**3 / 2
    b = 3 * q**3 / 4
    gap = 2 * (1 - v) / 3 - v * F(27, 80) / 3 - (a - b * S)
    print("  qutrit 7/10: R =", 3 / (1 - v) - 2, ", (99/35)^2 =", rh * rh, "> 8:", rh * rh > 8)
    print("  S_lower = 4r/(9(1+r)^2) =", S, "; tangent q = 53/70: a =", a, ", b =", b, ", q^2 =", q * q)
    print("  surplus bound at m = 27/80:", gap, "=", float(gap))
    mstar = (2 * (1 - v) / 3 - (a - b * S)) * 3 / v
    print("  largest m with positive bound (same constants):", mstar, "=", float(mstar))
    v = F(141, 200)
    Bc, C = F(33, 250), F(1602, 100000)
    R = 3 / (1 - v) - 2
    up = F(1 + isqrt((R * 10**16).__floor__()), 10**8)
    low = 4 * up / (9 * (1 + up)**2)
    val = (2 * (1 - v) - v * F(7, 20)) / 3 - (Bc + C) + 3 * Bc * low
    mstar = ((2 * (1 - v)) / 3 - (Bc + C) + 3 * Bc * low) * 3 / v
    print("  qutrit 141/200 (for comparison): R =", R, ", rational sqrt(R) upper", up, ", bound at 7/20:", val,
          "=", float(val), ", largest m:", float(mstar))


# ---------------------------------------------------------------- [2] STAR d=4
def star_module(outer):
    mod = types.ModuleType("star_base")
    exec(compile(outer.read("star_base.py").decode(), "star_base.py", "exec"), mod.__dict__)
    return mod


def star4_constants(star):
    print("[2] Dimension-four STAR simulator (QUQUART row of star_base.py)")
    par = star.parameters(star.QUQUART)
    a, b, c, e, f, g, L, H, J, K, m, j, u, T, kap = par
    w0 = c / 2 - e / 4 + f / 8 + 3 * L / 8 + 3 * kap / 32
    hstar = F(1, 3) + 9 * a / 4 + 15 * b / 16 + 27 * H / 16
    print("  ten coefficients (a,b,c,e,f,g,L,H,J,K) =", [fs(t) for t in par[:10]])
    print("  (m, j, u, T, kappa) =", [fs(t) for t in par[10:]])
    print("  w0 = c/2 - e/4 + f/8 + 3L/8 + 3kappa/32 =", w0, "=", float(w0))
    print("  h_* = 1/3 + 9a/4 + 15b/16 + 27H/16 =", hstar, "=", float(hstar))
    print("  g = 9 kappa/8 =", 9 * kap / 8, "=", float(9 * kap / 8))
    v = F(3, 5)
    alpha = (1 - v) / 4
    x = Poly([0, 1])
    _, _, _, diag, off, h, spare = star.minors(par, F(1), x, F(0), F(1), ambient=4)
    d0, ell, d2 = diag
    o = off[1][0]
    print("  repeated-draw chart (t=1, s=0, w=1): degrees h", h.deg(), "d0", d0.deg(), "ell", ell.deg(),
          "d2", d2.deg(), "o02", o.deg(), "; spare - ell == 0:", (spare - ell).c == [0])
    print("  h(x) =", [fs(t) for t in h.c])
    print("  d0(x) =", [fs(t) for t in d0.c])
    print("  ell(x) =", [fs(t) for t in ell.c])
    print("  d2(x) =", [fs(t) for t in d2.c])
    print("  o02(x) =", [fs(t) for t in o.c])
    da = (1 - x) * d0 + x * d2 - 2 * x * (1 - x) * o
    U = ell - alpha * (3 * h + ell)
    V = 3 * h - ell - alpha * (9 * h - ell)
    Y = (da - ell).div_one_minus_x()
    X = (ell - d2).div_one_minus_x()
    # The verifier's construction: quadratic interpolation at 0, 1/4, 1/2.
    def sample(xx):
        _, _, _, dg, of, hh, _ = star.minors(par, F(1), xx, F(0), F(1), ambient=4)
        e0, el, e2 = dg
        dd = (1 - xx) * e0 + xx * e2 - 2 * xx * (1 - xx) * of[1][0]
        return el - (1 - v) * (3 * hh + el) / 4, 3 * hh - el - (1 - v) * (9 * hh - el) / 4, dd - el, el - e2
    vals = [sample(t) for t in (F(0), F(1, 4), F(1, 2))]
    for k, (name, P) in enumerate((("U", U), ("V", V), ("Y", Y), ("X", X))):
        aa, bb, cc = [row[k] / (1 - t if k in (2, 3) else 1) for row, t in zip(vals, (F(0), F(1, 4), F(1, 2)))]
        C2 = 8 * (cc + aa - 2 * bb)
        interp = [aa, 4 * (bb - aa) - C2 / 4, C2]
        agree = (P.c + [F(0)] * 3)[:3] == interp and P.deg() <= 2
        print(f"  {name}(x) = {[fs(t) for t in P.c]}  (degree {P.deg()}; equals verifier interpolation: {agree})")
    print("  K = w + b = 7/10 + 1/10 =", F(7, 10) + F(1, 10), "; k = 1/3 - alpha =", F(1, 3) - alpha)
    # Separate degrees of the certified chart quantities in (t, r, s, w) for
    # ambient = 4, at fixed rational values of the other variables.  Bound
    # used by certify_box: (4n, 3n, 3n, n) for the leading minor of order n,
    # and (4, 3, 3, 1) for the spare scalar l_X - kappa D (order "0").
    pts = (F(3, 7), F(2, 9), F(5, 11), F(4, 13))
    for name, comp, n in (("order-1 minor", 0, 1), ("order-2 minor", 1, 2), ("order-3 minor", 2, 3),
                          ("spare scalar l_X - kappa D", 6, 1)):
        degs = []
        for k in range(4):
            args = list(pts)
            args[k] = Poly([0, 1])
            degs.append(star.minors(par, *args, ambient=4)[comp].deg())
        print(f"  {name}: separate degrees in (t,r,s,w) at a generic rational point = {tuple(degs)}"
              f", certified box degrees = {(4*n, 3*n, 3*n, n)}")
    return par


def star3_repeated_check(outer, star):
    """Compare the d=3 repeated-draw polynomials of verify.py (qutrit.pyz) with
    the STAR chart entries at t=1, s=0, w=1, symbolically in x."""
    print("[2c] d=3 repeated-draw formulas versus the STAR chart (symbolic in x)")
    par = star.parameters(star.STAR)
    a, b, c, e, f, g, L, H, J, K = par[:10]
    x = Poly([0, 1])
    _, _, _, diag, off, h, _ = star.minors(par, F(1), x, F(0), F(1), ambient=3)
    fx = Poly([F(1, 9), F(-2, 3), 1])
    fy = Poly([F(-2, 9), F(2, 3)])
    hp = (F(1, 3) - b / 9) + (2 * a + b) * x + H * fx + (2 * H) * fy
    bx = 2 * (c + f) / 3 + (2 * L) * x + J * fx + (2 * K) * fy
    by = (2 * (2 * e - c) / 3 - 2 * L) + (2 * (2 * g - f) / 3) * x + (-2 * K) * fx + (-J) * fy
    bz = -2 * (e + g) / 3
    d = hp - bx / 3 - by / 3 - (2 * bz / 3) * x
    pred = (d + bx * x + by + (2 * bz) * x, d, d + bx * (1 - x), bx + bz, hp)
    act = (diag[0], diag[1], diag[2], off[1][0], h)
    names = ("entry e0e0", "entry e1e1", "entry e2e2", "entry e0e2 / sqrt(x(1-x))", "h")
    for nm, p_, a_ in zip(names, pred, act):
        print(f"  {nm}: polynomial identity {(p_ - a_).c == [0]}")


# ---------------------------------------------------------------- [3] spare line
def cmul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def conj(a):
    return (a[0], -a[1])


def levi(p):
    p = list(p)
    s = 1
    for i in range(len(p)):
        for k in range(i + 1, len(p)):
            if p[i] > p[k]:
                s = -s
            elif p[i] == p[k]:
                return 0
    return s


def spare_identity():
    print("[3] Spare-line identity E[D Q | X] = (I - X)/8 on an exact example")
    # x: a unit vector with Gaussian-rational entries; Y, Z uniform over a
    # fixed orthonormal basis (mean I/4).  n = conj(*(x ^ y ^ z)).
    x = [(F(1, 2), F(0)), (F(1, 2), F(1, 2)), (F(0), F(-1, 2)), (F(0), F(0))]
    assert sum(t[0]**2 + t[1]**2 for t in x) == 1
    basis = [[(F(int(i == k)), F(0)) for k in range(4)] for i in range(4)]
    # a second, non-standard orthonormal basis for Z
    h = F(1, 2)
    basisZ = [[(h, F(0)), (h, F(0)), (h, F(0)), (h, F(0))],
              [(h, F(0)), (-h, F(0)), (F(0), h), (F(0), -h)],
              [(h, F(0)), (h, F(0)), (-h, F(0)), (-h, F(0))],
              [(h, F(0)), (-h, F(0)), (F(0), -h), (F(0), h)]]
    for bvec in basisZ:
        assert sum(t[0]**2 + t[1]**2 for t in bvec) == 1
    acc = [[(F(0), F(0)) for _ in range(4)] for _ in range(4)]
    for y in basis:
        for z in basisZ:
            n = []
            for l in range(4):
                s = (F(0), F(0))
                for a_, b_, c_ in product(range(4), repeat=3):
                    eps = levi((l, a_, b_, c_))
                    if eps:
                        t = cmul(cmul(conj(x[a_]), conj(y[b_])), conj(z[c_]))
                        s = (s[0] + eps * t[0], s[1] + eps * t[1])
                n.append(s)
            for l1 in range(4):
                for l2 in range(4):
                    t = cmul(n[l1], conj(n[l2]))
                    acc[l1][l2] = (acc[l1][l2][0] + t[0] / 16, acc[l1][l2][1] + t[1] / 16)
    target = [[((F(int(l1 == l2)) - cmul(x[l1], conj(x[l2]))[0]) / 8, -cmul(x[l1], conj(x[l2]))[1] / 8)
               for l2 in range(4)] for l1 in range(4)]
    print("  E[n n*] == (I - x x*)/8 exactly:", acc == target, "; trace =", sum(acc[i][i][0] for i in range(4)))


# ---------------------------------------------------------------- [4] ququart
def q4_example(outer, star, par):
    print("[4] Worked ququart example: profile 3-5_47-50_1-1.json")
    name = "profiles/3-5_47-50_1-1.json"
    d = json.loads(outer.read(name))
    v, ml, mh = F(d["v"]), F(d["ml"]), F(d["mh"])
    P = [F(t) for t in d["P"]]
    S = [F(t) for t in d["S"]]
    sc = d["scale"]
    tab = {tuple(n): tuple(F(z, sc) for z in r) for n, r in zip(d["nodes"], d["values"])}
    mu, nu = (F(t, sc) for t in d["moments"])
    eta, beta, glob = F(d["eta"]), F(d["beta"]), F(d["global"])
    assert d.get("strategy") == "direct"
    a, b, c, e, f, g, L, H, J, K, m_, j_, u_, T_, kap = par
    w0 = c / 2 - e / 4 + f / 8 + 3 * L / 8 + 3 * kap / 32
    hstar = F(1, 3) + 9 * a / 4 + 15 * b / 16 + 27 * H / 16
    gain = 9 * kap / 8
    alpha = (1 - v) / 4
    k = F(1, 3) - alpha
    print("  v =", v, " [m_l, m_h] =", [fs(ml), fs(mh)], " strategy direct, beta =", beta, ", eta =", eta,
          ", gamma =", glob, ", mu =", mu, ", nu =", nu)
    cells = []
    for i, p in enumerate(P[:-1]):
        lo = (1 - v) / (v * (3 - 4 * p))
        hi = (1 + 3 * v) / (1 - v + 4 * v * p)
        if p:
            hi = min(hi, ml + (1 - ml) / p)
        cells += [(i, j) for j in range(len(S) - 1) if S[j] <= hi and S[j + 1] >= lo]
    print("  required cells:", cells, "count", len(cells))

    def row_values(i, j):
        data = [tab[(i + aa, j + bb)] for aa, bb in product(range(2), repeat=2)]
        vals = []
        for aa in range(4):
            x = F(aa, 3)
            p = P[i] * (1 - x) + P[i + 1] * x
            line = []
            for bb in range(3):
                y = F(bb, 2)
                s = S[j] * (1 - y) + S[j + 1] * y
                co = ((1 - x) * (1 - y), (1 - x) * y, x * (1 - y), x * y)
                A_, B_, C_, D_, lam = [sum(cc * dd[t] for cc, dd in zip(co, data)) for t in range(5)]
                # row expression (eq:q4-row), strategy "direct"
                base = (glob * (1 - v / F(4, 5)) + (w0 - v) * s + 3 * v * hstar * s * p * p
                        + gain * beta * v * (1 - mh) / 4
                        + eta * gain * (-F(1, 12) + 4 * p * k * (s - 1)))
                cross = 3 * (A_ * (1 - p) + B_ * (F(1, 4) - p) + C_ / 4 + D_ * (1 - p * s))
                line.append(p * (base + cross + lam * alpha * s - nu * (s - 1) - F(1, 10**11)) - mu * (1 - 16 * p))
            vals.append(line)
        return vals

    worst = None
    for cell in cells:
        coef = tensor_bernstein(row_values(*cell))
        mn = min(min(r) for r in coef)
        assert mn >= 0
        if worst is None or mn < worst[0]:
            worst = (mn, cell, coef)
    mn, (i, j), coef = worst
    print(f"  cell with the least Bernstein coefficient: (i,j) = ({i},{j}), p in [{P[i]}, {P[i+1]}], s in [{S[j]}, {S[j+1]}]")
    for aa, bb in product(range(2), repeat=2):
        print(f"    node {(i+aa, j+bb)}: (A,B,C,D,lambda) =", [fs(t) for t in tab[(i + aa, j + bb)]])
    vals = row_values(i, j)
    for aa in range(4):
        print(f"    values at p = P_i + {aa}/3 (P_i+1 - P_i), s = S_j + b/2 (S_j+1 - S_j), b=0,1,2:", [fs(t) for t in vals[aa]])
    for aa in range(4):
        print(f"    Bernstein coefficients row {aa}:", [fs(t) for t in coef[aa]])
    print("    least coefficient:", mn, "=", float(mn))

    # One pair polynomial: node pair ((0,0),(0,0)).
    U, V, Y, X = star4_polys(star, par, v)
    m1, m2 = (1, 1), (2, 0)
    ii, jj = m1
    kk, ll = m2
    pl, ul = P[max(0, ii - 1)], P[max(0, kk - 1)]
    sl, sh = S[max(0, jj - 1)], S[min(len(S) - 1, jj + 1)]
    tl, th = S[max(0, ll - 1)], S[min(len(S) - 1, ll + 1)]
    c1 = 1 - 3 * alpha - alpha * tl / sh
    c2 = 1 - 3 * alpha - alpha * sl / th
    xmax = min(F(1), (1 - 4 * pl) * (1 - 4 * ul) / (16 * pl * ul)) if pl and ul else F(1)
    p, s, uu, t = P[ii], S[jj], P[kk], S[ll]
    A1, B1, C1, D1, la = tab[m1]
    A2, B2, C2, D2, lb = tab[m2]
    one = Poly([1])
    xp = Poly([0, 1])
    stable = (s * uu + t * p) * U + (s * p + t * uu) * V - (A1 + A2 + D1 * t + D2 * s) * one - (B1 + B2) * xp
    first = (s * uu) * Y + (s * p) * X + (s * gain * eta * uu / 3 - C1 + F(2, 15) * lb * s) * one \
        - ((F(16, 15) * lb + F(4, 3) * glob) * s) * xp
    second = (t * p) * Y + (t * uu) * X + (t * gain * eta * p / 3 - C2 + F(2, 15) * la * t) * one \
        - ((F(16, 15) * la + F(4, 3) * glob) * t) * xp
    factor = gain * eta / 3  # strategy direct
    first = first + (factor * s * uu / 3) * one + (4 * gain * eta * s / 9) * xp
    second = second + (factor * t * p / 3) * one + (4 * gain * eta * t / 9) * xp
    e1 = c1**2 / (c1 + c2 * th / sl)
    e2 = c2**2 / (c2 + c1 * sh / tl)
    r = min(1, sl / th, tl / sh)
    print(f"  pair example: node pair {m1},{m2}: (p,s) = ({p},{s}), (u,t) = ({uu},{t})")
    print("    caps c1 =", c1, ", c2 =", c2, ", eigen slopes e1 =", e1, ", e2 =", e2, ", r =", r, ", x_max =", xmax)
    print("    stable(x) =", [fs(z) for z in stable.c])
    print("    first(x)  =", [fs(z) for z in first.c])
    print("    second(x) =", [fs(z) for z in second.c])
    tables = _load_tables()
    verts = tables.q4_polygon(c1, c2, r, v, xmax, True, e1, e2)
    print("    polygon vertices with nonempty x-domain:", len(verts))
    for y, z, (lo, hi) in sorted(verts, key=lambda q: (q[2][0], q[0], q[1])):
        poly = stable + y[0] * first + y[1] * (xp * first) + z[0] * second + z[1] * (xp * second)
        cf = poly.c + [F(0)] * (4 - len(poly.c))
        log = []
        ok = certify_nonneg(cf, lo, hi, log=log)
        assert ok
        simple = y[1] in (0, -1) and z[1] in (0, -1) and y[0] in (0, 1) and z[0] in (0, 1)
        print(f"    vertex y = {fs(y[0])} + ({fs(y[1])}) x, z = {fs(z[0])} + ({fs(z[1])}) x, x in [{lo}, {hi}]"
              f" ~ [{float(lo):.6f}, {float(hi):.6f}], pieces {len(log)}, least leaf coefficient "
              f"{float(min(min(b) for _, _, b in log if min(b) >= 0)):.3e}")
        if simple:
            print("      cubic coefficients (exact):", [fs(q) for q in cf])
            for a0, b0, bc in log:
                print(f"      Bernstein on [{a0}, {b0}] (exact):", [fs(q) for q in bc])
    print("    all", len(verts), "vertex cubics are nonnegative on their domains")


def star4_polys(star, par, v):
    alpha = (1 - v) / 4
    x = Poly([0, 1])
    _, _, _, diag, off, h, _ = star.minors(par, F(1), x, F(0), F(1), ambient=4)
    d0, ell, d2 = diag
    da = (1 - x) * d0 + x * d2 - 2 * x * (1 - x) * off[1][0]
    return (ell - alpha * (3 * h + ell), 3 * h - ell - alpha * (9 * h - ell),
            (da - ell).div_one_minus_x(), (ell - d2).div_one_minus_x())


def _load_tables():
    import importlib.util
    spec = importlib.util.spec_from_file_location("ququart_tables", Path(__file__).with_name("ququart_tables.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


# ---------------------------------------------------------------- [5] qutrit
def q3_example(outer, star):
    print("[5] Worked 7/10 example: band 7_10-min-337_1000-347_1000.json")
    inner = zipfile.ZipFile(io.BytesIO(outer.read("qutrit.pyz")))
    d = json.loads(inner.read("profiles/7_10-min-337_1000-347_1000.json"))
    v, ml, mh = F(d["v"]), F(d["ml"]), F(d["mh"])
    P = [F(t) for t in d["P"]]
    S = [F(t) for t in d["S"]]
    sc = d["scale"]
    coef = [F(t, sc) for t in d["coefs"]]
    pad = F(d["pad"])
    polar = F(d["polar"], sc)
    nodes = [tuple(n) for n in d["nodes"]]
    tab = {}
    for idx, n in enumerate(nodes):
        a_, b_, c_, d_ = coef[4 * idx:4 * idx + 4]
        tab[n] = (a_ - pad, b_, c_, d_)
    mu, nu = coef[-3], coef[-2]
    par = star.parameters(star.STAR)
    a, b, c, e, k_, g, L, H, J, K = par[:10]
    w = 2 * c / 3 - 4 * e / 9 + 2 * k_ / 9 + 2 * L / 3
    same = F(1, 3) + 2 * a + 8 * b / 9 + 4 * H / 3
    alpha = (1 - v) / 3
    q = F(3, 4)
    aa = F(1, 2) - 3 * q / 4 + q**3 / 2
    bb = 3 * q**3 / 4
    print("  STAR (d=3): w =", w, "=", float(w), "; h_* =", same, "=", float(same))
    print("  v =", v, " [m_l, m_h] =", [fs(ml), fs(mh)], ", polar multiplier pi =", polar, ", pad delta =", pad,
          ", mu =", mu, ", nu =", nu)
    print("  polar tangent at q = 3/4: a =", aa, ", b =", bb)
    cells = []
    for ip, p in enumerate(P[:-1]):
        upper = (1 + 2 * v) / (1 - v + 3 * v * p)
        if p:
            upper = min(upper, ml + (1 - ml) / p)
        lower = (1 - v) / (v * (2 - 3 * p))
        cells += [(ip, js) for js in range(len(S) - 1) if S[js] <= upper and S[js + 1] >= lower]
    print("  required cells:", len(cells))

    def row_values(ip, js):
        verts = [tab[ip + i, js + j] for i, j in product(range(2), repeat=2)]
        vals = []
        for i in range(4):
            x = F(i, 3)
            p = (1 - x) * P[ip] + x * P[ip + 1]
            line = []
            for j in range(3):
                y = F(j, 2)
                s = (1 - y) * S[js] + y * S[js + 1]
                wts = [(1 - x) * (1 - y), (1 - x) * y, x * (1 - y), x * y]
                A_, B_, C_, D_ = [sum(kk * tt[jj] for kk, tt in zip(wts, verts)) for jj in range(4)]
                score = p * ((w - v) * s + 3 * v * same * s * p * p
                             + 3 * (A_ * (1 - p) + B_ * (F(1, 3) - p) + C_ / 3 + D_ * (1 - p * s))
                             - nu * (s - 1) - F(1, 10**12)) - mu * (1 - 9 * p)
                score -= polar * p * (s * (aa - bb * p) - 2 * alpha + v * mh / 3)
                line.append(score)
            vals.append(line)
        return vals

    worst = None
    for cell in cells:
        cf = tensor_bernstein(row_values(*cell))
        mn = min(min(r) for r in cf)
        assert mn >= 0
        if worst is None or mn < worst[0]:
            worst = (mn, cell, cf)
    mn, (ip, js), cf = worst
    print(f"  cell with the least Bernstein coefficient: ({ip},{js}), p in [{P[ip]}, {P[ip+1]}], s in [{S[js]}, {S[js+1]}]")
    for i, j in product(range(2), repeat=2):
        print(f"    node {(ip+i, js+j)}: (A - delta, B, C, D) =", [fs(t) for t in tab[(ip + i, js + j)]])
    vals = row_values(ip, js)
    for i in range(4):
        print(f"    values row {i}:", [fs(t) for t in vals[i]])
    for i in range(4):
        print(f"    Bernstein coefficients row {i}:", [fs(t) for t in cf[i]])
    print("    least coefficient:", mn, "=", float(mn))

    # One pair node (box version of the pair check, Lemma lem:q3-band).
    one = Poly([1])
    xp = Poly([0, 1])
    fx = Poly([F(1, 9), F(-2, 3), 1])
    fy = Poly([F(-2, 9), F(2, 3)])
    h = (F(1, 3) - b / 9) * one + (2 * a + b) * xp + H * fx + (2 * H) * fy
    bx = (2 * (c + k_) / 3) * one + (2 * L) * xp + J * fx + (2 * K) * fy
    by = (2 * (2 * e - c) / 3 - 2 * L) * one + (2 * (2 * g - k_) / 3) * xp + (-2 * K) * fx + (-J) * fy
    bz = -2 * (e + g) / 3
    base = h - bx / 3 - by / 3 - (2 * bz / 3) * xp
    U = base + (v - 1) * h
    V = (1 + 2 * v) * h - base
    print("  d=3 repeated-draw polynomials: b_X =", [fs(t) for t in bx.c], ", b_Y =", [fs(t) for t in by.c],
          ", U =", [fs(t) for t in U.c], ", V =", [fs(t) for t in V.c])
    ni, nj = (1, 1), (2, 1)
    i, a2 = ni
    j, b2 = nj
    pl, sl, sh = P[max(i - 1, 0)], S[max(a2 - 1, 0)], S[min(a2 + 1, len(S) - 1)]
    ul, tl, th = P[max(j - 1, 0)], S[max(b2 - 1, 0)], S[min(b2 + 1, len(S) - 1)]
    cap1 = 1 - 2 * alpha - alpha * tl / sh
    cap2 = 1 - 2 * alpha - alpha * sl / th
    xmax = min(F(1), (1 - 3 * pl) * (1 - 3 * ul) / (9 * pl * ul)) if pl and ul else F(1)
    p, s, u, t = P[i], S[a2], P[j], S[b2]
    A1, B1, C1, D1 = tab[ni]
    A2, B2, C2, D2 = tab[nj]
    constant = (s * u + t * p) * U + (s * p + t * u) * V - (A1 + A2 + D1 * t + D2 * s) * one - (B1 + B2) * xp
    firstp = (s * u) * by - (s * p) * bx - C1 * one
    secondp = (t * p) * by - (t * u) * bx - C2 * one
    print(f"  pair example: nodes {ni},{nj}: (p,s) = ({p},{s}), (u,t) = ({u},{t}); caps c1 = {cap1}, c2 = {cap2},"
          f" x_max = {xmax}")
    print("    constant(x) =", [fs(z) for z in constant.c])
    print("    first(x)    =", [fs(z) for z in firstp.c])
    print("    second(x)   =", [fs(z) for z in secondp.c])
    cuts = sorted({F(0), xmax, min(xmax, 1 - cap1), min(xmax, 1 - cap2)})
    for l, r in zip(cuts, cuts[1:]):
        def up(zp, cap):
            if r <= 1 - cap:
                return cap * zp
            assert l >= 1 - cap
            return zp - xp * zp
        A1p, A2p = up(firstp, cap1), up(secondp, cap2)
        for s1, s2 in product(range(2), repeat=2):
            poly = constant + s1 * A1p + s2 * A2p
            cf = poly.c + [F(0)] * (4 - len(poly.c))
            log = []
            assert certify_nonneg(cf, l, r, log=log)
            print(f"    x in [{l}, {r}], switches {(s1, s2)}: cubic {[fs(q) for q in cf]}, pieces {len(log)},"
                  f" least leaf coefficient {float(min(min(bb_) for _, _, bb_ in log if min(bb_) >= 0)):.3e}")
            if (s1, s2) == (0, 0):
                for a0, b0, bc in log:
                    print(f"      Bernstein on [{a0}, {b0}] (exact):", [fs(q) for q in bc])


def main():
    try_dir = Path(sys.argv[1]).resolve()
    outer = zipfile.ZipFile(io.BytesIO((try_dir / ARCHIVE).read_bytes()))
    small_tails()
    star = star_module(outer)
    par = star4_constants(star)
    star3_repeated_check(outer, star)
    spare_identity()
    q4_example(outer, star, par)
    q3_example(outer, star)
    print("DONE")


if __name__ == "__main__":
    main()
