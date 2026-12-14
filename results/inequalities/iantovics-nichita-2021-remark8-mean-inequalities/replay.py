"""Exact / interval replay for Iantovics-Nichita (2021), Theorem 4 and Remark 8.

Source: L. B. Iantovics, F. F. Nichita, "On the Colored and the Set-Theoretical Yang-Baxter
Equations", Axioms 10(3) (2021) 146, Section 3, doi:10.3390/axioms10030146.
Run:  python replay.py   (needs sympy, mpmath)
"""
import itertools, random
import sympy as sp
import mpmath
from mpmath import iv
iv.dps = 50
ok = True
def check(name, cond):
    global ok
    ok &= bool(cond)
    print(("PASS " if cond else "FAIL ") + name)

# 1. Remark 8 lower bound is false: (a,b,c) = (1/8, 8, 8)
a, b, c = sp.Rational(1, 8), sp.Integer(8), sp.Integer(8)
cr = lambda t: sp.root(t, 3)
E = 3**cr(a*b) + 3**cr(b*c) + 3**cr(c*a) - 3**cr(a) - 3**cr(b) - 3**cr(c) + 1
check("Remark 8 at (1/8,8,8): argument equals 70 - sqrt(3)", sp.simplify(E - (70 - sp.sqrt(3))) == 0)
check("Remark 8 at (1/8,8,8): 70 - sqrt3 > 27 = 3^3, so LHS > 3 > 2 = cbrt(abc)",
      sp.simplify(cr(a*b*c)) == 2 and (43**2 > 3))
check("value: log_3(70 - sqrt 3) = 3.844341...", abs(sp.N(sp.log(70 - sp.sqrt(3), 3), 20) - sp.Float('3.844341', 20)) < 1e-6)

# 2. Theorem 4, first inequality, is false at (a,b) = (1,1): log2(3) > 1
check("Theorem 4 at (1,1): 2^1 + 2^1 - 1 = 3 > 2 = 2^sqrt(1*1)", 2 + 2 - 1 > 2)
# exact region: x = sqrt a, y = sqrt b. Fails whenever min(x,y) <= 1; for x > 1 holds iff y >= y*(x).
def ystar(x):
    f = lambda y: 2**(x*y) - 2**y - 2**x + 1
    return mpmath.findroot(f, (mpmath.mpf(1), mpmath.mpf(40)), solver='bisect')
good = True
for x in [mpmath.mpf('1.05'), mpmath.mpf(2), mpmath.mpf(10)]:
    ys = ystar(x)
    good &= ys > 1
    for y in [ys*mpmath.mpf('0.999'), ys*mpmath.mpf('1.001')]:
        holds = 2**y + 2**x - 1 <= 2**(x*y)
        good &= (holds == (y >= ys))
check("two-variable region: holds exactly for y >= y*(x) > 1 (samples x = 1.05, 2, 10)", good)

# 3. Sharp n-variable inequality H_n(x) = sum_{S subset [n]} (-1)^{n-|S|} B^{prod_S x} >= 0 on [1,inf)^n
Bs = sp.Symbol('B', positive=True)
def H(xs, B):
    n = len(xs); tot = 0
    for r in range(n+1):
        for S in itertools.combinations(range(n), r):
            pr = 1
            for i in S: pr *= xs[i]
            tot += (-1)**(n - r) * B**pr
    return tot
for n in range(1, 7):
    xs = sp.symbols(f'x1:{n+1}', positive=True)
    face = sp.simplify(H(list(xs[:-1]) + [1], Bs))
    check(f"n={n}: H_n vanishes identically on the face x_n = 1", face == 0)
# psi(v) = B^{e^v} has all derivatives positive: psi^(k)/psi is a polynomial in u = ln(B) e^v with
# nonnegative coefficients (Touchard polynomials).
v = sp.Symbol('v'); u = sp.Symbol('u', positive=True)
psi = sp.exp(sp.log(Bs)*sp.exp(v))
allpos = True
for k in range(1, 9):
    ratio = sp.simplify(sp.diff(psi, v, k)/psi)
    poly = sp.Poly(sp.expand(ratio.subs(sp.log(Bs)*sp.exp(v), u).subs(sp.exp(v), u/sp.log(Bs))), u)
    allpos &= all(cf >= 0 for cf in poly.all_coeffs()) and poly.degree() == k
check("psi(v) = B^(e^v): psi^(k) = psi * T_k(ln B e^v), T_k with nonnegative coefficients, k <= 8", allpos)

# 3b. interval-certified spot checks H_n > 0 for x_i > 1 and the log form for n = 3, B = 3
random.seed(1)
spot = True
for n in range(2, 6):
    for _ in range(200):
        xs = [iv.mpf(1) + iv.mpf(random.random()*2) for _ in range(n)]
        spot &= H(xs, iv.mpf(n)).a > 0
check("H_n > 0 at 800 random interior points (n = 2..5, B = n), interval arithmetic", spot)

# 4. Remark 8 as printed holds on a,b,c >= 1, strictly; sharpened constant +3 gives equality iff min = 1
def F3(x, y, z, const, B=3):
    return B**(x*y) + B**(y*z) + B**(z*x) - B**x - B**y - B**z + const
x, y, z = sp.symbols('x y z', positive=True)
check("n = 3 face: F3(1,y,z; +3) = 3^(yz) exactly", sp.simplify(F3(1, y, z, 3) - 3**(y*z)) == 0)
check("n = 3 face: F3(1,y,z; +1) = 3^(yz) - 2 < 3^(yz)", sp.simplify(F3(1, y, z, 1) - (3**(y*z) - 2)) == 0)
spot = True
for _ in range(500):
    p = [iv.mpf(1) + iv.mpf(random.random()*3) for _ in range(3)]
    spot &= (iv.mpf(3)**(p[0]*p[1]*p[2]) - F3(*p, iv.mpf(3))).a >= 0
check("Remark 8 (sharpened, +3) holds at 500 random points of [1,4]^3 (interval)", spot)

# 5. Right-hand chain: G <= A <= n log_n((1/n) sum n^{a_i/n}) = log_{n^{1/n}}(sum (n^{1/n})^{a_i}) - n
nn = 3
lhs_form = sp.log(sum(sp.root(3, 3)**sp.Symbol(f'a{i}') for i in range(3)), sp.root(3, 3)) - 3
rhs_form = 3*sp.log(sum(3**(sp.Symbol(f'a{i}')/3) for i in range(3))/3, 3)
check("base-cbrt(3) form equals 3 log_3(mean 3^(a_i/3))",
      sp.simplify(sp.expand_log((lhs_form - rhs_form).subs({sp.Symbol('a0'): 1, sp.Symbol('a1'): 2, sp.Symbol('a2'): 5}), force=True)) == 0)
spot = True
for n in range(2, 7):
    for _ in range(200):
        aa = [iv.mpf(random.random()*10 + 1e-3) for _ in range(n)]
        G = iv.exp(sum(iv.log(t) for t in aa)/n); A = sum(aa)/n
        R = n*iv.log(sum(iv.mpf(n)**(t/n) for t in aa)/n)/iv.log(n)
        spot &= (A - G).a >= -1e-40 and (R - A).a >= -1e-40
check("G <= A <= n log_n(mean n^(a_i/n)) at 1000 random points (n = 2..6)", spot)

print("ALL CHECKS PASSED" if ok else "SOME CHECKS FAILED")
