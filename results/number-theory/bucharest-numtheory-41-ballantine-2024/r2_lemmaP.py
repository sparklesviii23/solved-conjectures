# r2_lemmaP.py -- checks for Lemma P (Rademacher main term M, remainder bound, derivative bounds of l = log M).
# Replay: python -I r2_lemmaP.py
import sympy as sp
from mpmath import mp, mpf, sqrt, pi, cosh, sinh, log, exp, zeta
mp.dps = 220
C = pi*sqrt(mpf(2)/3)
# (a) remainder constant  C^3/(6 sqrt2 pi) * (zeta(3/2)-1)
rho = C**3/(6*sqrt(2)*pi)*(zeta(mpf(3)/2)-1)
print('remainder constant =', mp.nstr(rho, 8), '(claimed <= 1.0209)')
assert rho <= mpf('1.0209')
# (b) exact p(k) for k <= KMAX, compare with M(k)
KMAX = 20000
p = [1]+[0]*KMAX
for n in range(1, KMAX+1):
    s = 0; k = 1
    while True:
        g1 = k*(3*k-1)//2
        if g1 > n: break
        sg = 1 if k % 2 else -1
        s += sg*p[n-g1]
        g2 = k*(3*k+1)//2
        if g2 <= n: s += sg*p[n-g2]
        k += 1
    p[n] = s
assert p[100] == 190569292 and p[200] == 3972999029388
def M(k):
    lam = sqrt(mpf(k)-mpf(1)/24); y = C*lam
    return (y*cosh(y)-sinh(y))/(2*sqrt(2)*pi*lam**3)
worst = 0
for k in range(1, KMAX+1):
    lam = sqrt(mpf(k)-mpf(1)/24)
    r = abs(p[k]-M(k))/(mpf('1.0209')*cosh(C*lam/2))
    worst = max(worst, r)
print('max_k<=%d |p(k)-M(k)|/(1.0209 cosh(C lam/2)) =' % KMAX, mp.nstr(worst, 6))
assert worst < 1
# (c) symbolic derivative formulas, variable y = C*sqrt(x-1/24)
y, x, Cs = sp.symbols('y x C', positive=True)
g = y*sp.cosh(y)-sp.sinh(y)
ell_y = sp.log(g) - 3*sp.log(y)          # l(x) up to an additive constant
dydx = Cs**2/(2*y)
D = lambda f: sp.diff(f, y)*dydx
l1 = D(ell_y); l2 = D(l1); l3 = D(l2)
h1 = 1 + 1/(y-1) - 3/y
tau = sp.exp(-2*y)*(y+1)/(y-1)
T = sp.log(1+tau)
H = h1 + sp.diff(T, y)
F1 = Cs**2/(2*y)*H
F2 = Cs**4/(4*y**3)*(y*sp.diff(H, y)-H)
F3 = Cs**6/(8*y**5)*(y**2*sp.diff(H, y, 2)-3*y*sp.diff(H, y)+3*H)
for a, b, name in [(l1, F1, "l'"), (l2, F2, "l''"), (l3, F3, "l'''")]:
    d = a-b
    vals = [abs(complex(sp.N(d.subs({y: yy, Cs: sp.Rational(25650996603, 10**10)}), 30))) for yy in [sp.Rational(7, 2), 7, 20]]
    print(name, 'formula residual at sample points:', max(vals))
    assert max(vals) < 1e-9
# (d) rational inequalities for y >= Y0 (Y0 = 44 <= C*sqrt(299-1/24)), via y = Y0+u and coefficient signs
Y0 = 44
u = sp.symbols('u', nonnegative=True)
def nonneg_on_ray(expr):
    num, den = sp.fraction(sp.together(sp.expand(expr)))
    num = sp.Poly(sp.expand(num.subs(y, Y0+u)), u); den = sp.Poly(sp.expand(den.subs(y, Y0+u)), u)
    ok = lambda P: all(c >= 0 for c in P.all_coeffs()) or all(c <= 0 for c in P.all_coeffs())
    sgn = lambda P: 1 if all(c >= 0 for c in P.all_coeffs()) else -1
    return ok(num) and ok(den) and sgn(num)*sgn(den) > 0
h2 = sp.diff(h1, y); h3 = sp.diff(h1, y, 2)
Q = y**2*h3 - 3*y*h2 + 3*h1
checks = {
 "h1 - (1-2/y) >= 0": h1-(1-2/y),
 "(1-2/y+1/(y(y-1))) - h1 >= 0": (1-2/y+1/(y*(y-1)))-h1,
 "y h'' - h' + 1 >= 0": y*h2-h1+1,
 "-(y h'' - h') >= 0": -(y*h2-h1),
 "3 - Q >= 0": 3-Q,
 "Q - 3 + 24/y >= 0": Q-3+sp.Rational(24)/y,
}
for k, e in checks.items():
    r = nonneg_on_ray(e); print('y>=%d:' % Y0, k, r); assert r
# (e) tau-part sizes at y = C*sqrt(299-1/24) (decreasing in y)
yy = C*sqrt(mpf(299)-mpf(1)/24)
print('y_{299} =', mp.nstr(yy, 8)); tv = exp(-2*yy)*(yy+1)/(yy-1)
print('17 e^{-2y} =', mp.nstr(17*exp(-2*yy), 5), ' 110 y^2 e^{-2y} =', mp.nstr(110*yy**2*exp(-2*yy), 5))
# (f) eta(k) = -log(1 - 1.0209 cosh(C lam/2)/M(k)) at k = 999, 1000 and at k=2500
for k in [299, 300, 2500]:
    lam = sqrt(mpf(k)-mpf(1)/24); r = mpf('1.0209')*cosh(C*lam/2)/M(k)
    print('eta(%d) <=' % k, mp.nstr(-log(1-r), 5))
print('p(299) =', p[299])
