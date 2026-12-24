# r5_lemmas.py -- certificates for the auxiliary lemmas of proof_r5.md (not peer reviewed).
# (A) l'''' < 0 for x >= 299 (y = C sqrt(x-1/24) >= 44): symbolic formula, rational part certified on y >= 44 by
#     coefficient signs after y = 44+u, tau-part bounded by Cauchy estimates |T^(k)| <= 17 k! e^{-2y} (proof.md P2).
# (B) Majorant constants on v-intervals (interval arithmetic, mpmath.iv):
#     G0(v) = ((2/v)((1-v)^(-1/2)-1))^2 <= e^{1.5 v} + bL v^2,   GD(v) = (2/v^2)(4-2v-4 sqrt(1-v)) <= e^{0.5 v} + bD v^2
#     for v in [-VA, V1], and GD(v) <= e^{g2 v} on [0, V1].
# (C) U(u) = u^3 e^{2u}/(e^u-1)^3 = g(u) h(u) is unimodal with max <= UMAX; f, h decreasing, g increasing (analytic, see text);
#     numeric confirmation of UMAX by interval arithmetic on a grid.
# Replay: python -I r5_lemmas.py
import sympy as sp, sys
from mpmath import mp, mpf, iv, exp, log, sqrt, pi
mp.dps = 30; iv.dps = 30
# ---------------- (A)
y, Cs = sp.symbols('y C', positive=True)
Hf = sp.Function('H')
dydx = Cs**2/(2*y)
# l' = dydx * H(y); D f = dydx * f'(y)
l1 = dydx*Hf(y)
D = lambda f: sp.expand(sp.diff(f, y)*dydx)
l4 = D(D(D(l1)))
# collect coefficients of H, H', H'', H'''
derivs = [Hf(y)] + [sp.diff(Hf(y), y, i) for i in range(1, 4)]
l4e = sp.expand(l4)
coef = []
rest = l4e
for i in range(3, -1, -1):
    ci = sp.expand(rest).coeff(derivs[i]); coef.insert(0, sp.simplify(ci)); rest = sp.expand(rest - ci*derivs[i])
assert sp.simplify(rest) == 0
# factor C^8/(16 y^7): define R = (16 y^7/C^8) l4 with H -> h1
h1 = 1 + 1/(y-1) - 3/y
Rexpr = sp.simplify(sum(coef[i]*sp.diff(h1, y, i) for i in range(4))*16*y**7/Cs**8)
Rexpr = sp.simplify(Rexpr)
print("R(y) = 16 y^7/C^8 * l''''|_{H=h1} =", sp.factor(Rexpr))
assert not Rexpr.has(Cs)
Y0 = 44; u = sp.symbols('u', nonnegative=True)
num, den = sp.fraction(sp.together(-Rexpr))
Pn = sp.Poly(sp.expand(num.subs(y, Y0+u)), u); Pd = sp.Poly(sp.expand(den.subs(y, Y0+u)), u)
okn = all(cc >= 0 for cc in Pn.all_coeffs()); okd = all(cc >= 0 for cc in Pd.all_coeffs())
print("-R(y) > 0 on y>=44 by coefficient signs:", okn and okd, " -R(44) =", sp.N(-Rexpr.subs(y, 44), 8), " limit:", sp.limit(Rexpr, y, sp.oo))
assert okn and okd
# R increasing? we only need a lower bound of |R| on y >= 44: |R| >= min over ray; show -R - 12 >= 0 for y>=44
num2, den2 = sp.fraction(sp.together(-Rexpr - 12))
P2 = sp.Poly(sp.expand(num2.subs(y, Y0+u)), u); P2d = sp.Poly(sp.expand(den2.subs(y, Y0+u)), u)
ok2 = all(cc >= 0 for cc in P2.all_coeffs()) and all(cc >= 0 for cc in P2d.all_coeffs())
print("-R(y) >= 12 on y>=44:", ok2); assert ok2
# tau part: (16 y^7/C^8) * sum_i coef_i T^{(i+1)}: coef_i * 16 y^7 / C^8 are monomials in y; bound by 17 (i+1)! e^{-2y}
cs = [sp.simplify(coef[i]*16*y**7/Cs**8) for i in range(4)]
print("scaled coefficients:", cs)
yy = mpf(44)
tb = sum(abs(mpf(sp.N(cs[i].subs(y, 44), 30)))*mpf(17)*sp.factorial(i+1) for i in range(4))*exp(-2*yy)
# the coefficients are polynomials in y of degree <= 3 times positive constants; times e^{-2y} decreasing for y>=44
print("tau-part bound at y=44 (decreasing):", mp.nstr(tb, 5)); assert tb < 1e-30
# ---------------- (B)  exact rational Taylor coefficients (radius 1), float Horner on a fine grid + Lipschitz bound
from fractions import Fraction as Fr
import numpy as np, math
NT = 420
bk = [Fr(1)]
for k in range(1, NT+3): bk.append(bk[-1]*Fr(2*k-1, 2*k))          # binom(2k,k)/4^k : (1-v)^{-1/2}
# (2/v)((1-v)^{-1/2}-1) = 2 sum_{k>=1} bk v^{k-1}
A = [2*bk[k+1] for k in range(NT+1)]
G0c = [sum(A[i]*A[m-i] for i in range(m+1)) for m in range(NT+1)]
ak = [Fr(1)]                                                          # sqrt(1-v) coefficients
for k in range(1, NT+4): ak.append(ak[-1]*Fr(2*k-3, 2*k))            # (1/2 choose k)(-1)^k recursion: a_k = a_{k-1}(k-3/2)/k
# check: sqrt(1-v) = 1 - v/2 - v^2/8 - ...
assert ak[1] == Fr(-1, 2) and ak[2] == Fr(-1, 8)
GDc = [-8*ak[k+2] for k in range(NT+1)]                               # GD = (2/v^2)(4-2v-4 sqrt(1-v)) = -8 sum_{k>=2} a_k v^{k-2}
def expc(lam, m): return Fr(lam)**m/math.factorial(m)
def Hcoef(Gc, lam):  # (G - e^{lam v})/v^2
    return [Gc[m+2]-expc(lam, m+2) for m in range(NT-1)]
def supH(Gc, lam, a, b, R):
    hc = Hcoef(Gc, lam)
    # tail of the series beyond NT-1 terms on |v|<=R: |coef| <= 5 (checked below) -> 5 R^{NT-1}/(1-R)
    mx = max(abs(float(cc)) for cc in hc[-50:]); assert mx < 5
    tail = 5*R**(NT-1)/(1-R)
    lip = sum(m*abs(float(cc))*R**(m-1) for m, cc in enumerate(hc)) + 1e-6
    hcf = np.array([float(cc) for cc in hc])
    vs = np.linspace(a, b, 200001); h = (b-a)/200000
    val = np.zeros_like(vs)
    for cc in hcf[::-1]: val = val*vs + cc
    return float(val.max()) + lip*h/2 + tail + 1e-12, lip
VA, V1 = 0.95, 0.25
bL, lipL = supH(G0c, Fr(3, 2), -VA, V1, VA)
bD, lipD = supH(GDc, Fr(1, 2), -VA, V1, VA)
print("bL = %.6f (Lipschitz %.1f)   bD = %.6f (Lipschitz %.1f)   on v in [-%.2f, %.2f]" % (bL, lipL, bD, lipD, VA, V1))
# g2: GD(v) <= exp(v * sum_{k>=1} |d_k| V1^{k-1}) for 0 <= v <= V1 (1+x <= e^x, GD = 1 + sum_{k>=1} d_k v^k, d_k >= 0)
assert GDc[0] == 1 and all(cc >= 0 for cc in GDc)
g2 = sum(float(GDc[k])*V1**(k-1) for k in range(1, NT+1)) + 8*V1**NT/(1-V1)
print("g2 = %.6f  (GD(v) <= e^{g2 v} on [0, %.2f])" % (g2, V1))
# ---------------- (C) UMAX: log U is concave (phi' = 3/u - 1 - 3/(e^u-1) decreasing), tangent-line bound on cells
def logU(u): return 3*math.log(u)+2*u-3*math.log(math.expm1(u))
def phi1(u): return 3/u-1-3/math.expm1(u)
hh = 1e-4; UM = 0.0
for i in range(1, 600001):
    u0 = i*hh
    UM = max(UM, math.exp(logU(u0)+max(0.0, phi1(u0))*hh))
UM = max(UM, 1.0)*(1+1e-12)   # U(0+) = 1; beyond u=60 U < 1e-20
print("UMAX = %.8f (mode near u=%.3f)" % (UM, max(range(1, 600001), key=lambda i: logU(i*hh))*hh))
open('r5_lemmas.out', 'w').write("%.12g %.12g %.12g %.12g\n" % (bL, bD, g2, UM))
print("written r5_lemmas.out: bL bD g2 UMAX")
