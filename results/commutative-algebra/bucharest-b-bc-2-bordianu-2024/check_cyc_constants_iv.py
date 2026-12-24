"""Independent re-check of the one-variable constants of proof.md Section 3, in interval arithmetic
(mpmath.iv, outward rounding, exact rational inputs), plus symbolic checks of Section 3a and of
the bound |g| <= (1-2r^2)^(-1/2), g = (1+2w)/(1+w)^2. Independent of cyc_constants.py.
Optional argument: M0 (default 160). A negative control at M0 = 100 is run as well.
"""
import sys
from fractions import Fraction as Fr
from mpmath import iv, mp, mpf, cos, pi as mpi
import sympy as sp

iv.dps = 40
INTERVALS = [('1/10', '3/25', '17/1000'), ('3/25', '3/20', '23/1000'), ('3/20', '1/5', '35/1000'),
             ('1/5', '1/4', '62/1000'), ('1/4', '3/10', '95/1000'), ('3/10', '7/20', '11/100'),
             ('7/20', '2/5', '12/100'), ('2/5', '9/20', '11/100'), ('9/20', '51/100', '9/100')]


def q(x):
    f = Fr(x); return iv.mpf(f.numerator) / f.denominator


def check(M0, verbose=True):
    ok = True; mins = []
    m = iv.mpf(M0)
    for a, b, s in INTERVALS:
        r1 = q(b); sg = q(s)
        assert Fr(M0) >= 1 / (2 * Fr(s))          # m*sigma - log(m)/2 increasing from M0 on
        assert 1 - 2 * Fr(b) ** 2 > 0
        need = iv.log(2 * iv.pi * m * r1 / (1 - r1) ** 2) / 2 + 1 / (12 * m) + iv.mpf(1) / 12 \
            - iv.log(1 - 2 * r1 * r1) / 2
        marg = m * sg - need
        mins.append((marg.a, a, b))
        if verbose:
            print('  B\' r in [%s,%s]: log-margin in [%s, %s]' % (a, b, iv.nstr(marg.a, 8), iv.nstr(marg.b, 8)))
        ok &= marg.a > 0
    # (A'): bound = exp(-1.5/(1+m^-1/2)^2) * (pi/sqrt2)*(10/9)*exp(1/(12m)+1/(12 sqrt m)) / sqrt(1-2/100)
    lhs = iv.exp(iv.mpf(3) / 2 / (1 + 1 / iv.sqrt(m)) ** 2)
    rhs = iv.pi / iv.sqrt(2) * iv.mpf(10) / 9 * iv.exp(1 / (12 * m) + 1 / (12 * iv.sqrt(m))) / iv.sqrt(iv.mpf(98) / 100)
    if verbose:
        print('  A\' at m=%d: exp(..) in [%s,%s], needed <= [%s,%s]' % (M0, iv.nstr(lhs.a, 10), iv.nstr(lhs.b, 10),
                                                                   iv.nstr(rhs.a, 10), iv.nstr(rhs.b, 10)))
    ok &= lhs.a > rhs.b
    return ok, min(mins)


ok160, mn = check(int(sys.argv[1]) if len(sys.argv) > 1 else 160)
print('interval check at M0:', 'PASS' if ok160 else 'FAIL', '; smallest B\' log-margin', iv.nstr(mn[0], 8), 'on', mn[1:])
okneg, _ = check(100, verbose=False)
print('negative control M0 = 100:', 'fails as expected' if not okneg else 'UNEXPECTED PASS')

# Section 3a polynomial algebra
x, mm, M, K = sp.symbols('x m M K')
F = (2 * mm + 2 - x) * (x - 2) * (x - 3)
G = (2 * mm - 4 - x) * (mm - x + 1)
d = sp.expand((G - F).subs(mm, x ** 2))
print('3a: G-F at m=x^2 =', d, '; value at x=2:', d.subs(x, 2), '; disc of derivative:', sp.discriminant(sp.diff(d, x), x))
print('3a: dG/dx =', sp.expand(sp.diff(G, x)), '; dF/dx =', sp.expand(sp.diff(F, x)))

# |g|^2 on |w| = r: (1+4r^2+2X)/(1+r^2+X)^2, X = 2 r cos t; sup over real X
r = sp.symbols('r', positive=True); X = sp.symbols('X', real=True)
h = (1 + 4 * r ** 2 + 2 * X) / (1 + r ** 2 + X) ** 2
crit = sp.solve(sp.diff(h, X), X)
print('|g|^2 critical X:', crit, '; value there:', sp.simplify(h.subs(X, crit[0])))
# numerical sup on the circle for r used (r <= 51/100)
mp.dps = 30
worst = 0
for i in range(1, 52):
    rr = mpf(i) / 100
    sup = max(abs((1 + 2 * w) / (1 + w) ** 2) for w in [rr * mp.expj(2 * mpi * t / 4000) for t in range(4000)])
    worst = max(worst, sup * mp.sqrt(1 - 2 * rr * rr))
print('max over r=0.01..0.51 of sup|g| * sqrt(1-2r^2) (should be <= 1):', mp.nstr(worst, 12))
