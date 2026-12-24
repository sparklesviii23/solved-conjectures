"""Independent re-check of gf_constants.py in rigorous interval arithmetic (mpmath.iv,
outward rounding), inputs entered as exact rationals.

Regime B, interval i, at m = M0 = 160 (worst case, since m*sigma - 0.5 log m increases
for m >= 1/(2 sigma) and 1/(12m) decreases):
   lower(m*sigma) > upper(0.5*log(2*pi*m*r_{i+1}/(1-r_{i+1})^2) + 1/(12m) + 1/12).
Regime A at m = 160 (left side increases, right side decreases in m):
   lower(exp((3/2)/(1+m^{-1/2})^2)) > upper((pi/sqrt 2)(10/9) exp(1/(12m) + 1/(12 sqrt m))).
Also checks the monotonicity hypotheses M0 >= 1/(2 sigma_i) exactly and
(M0+1)/(2M0+1) <= 51/100 exactly.
"""
from mpmath import iv
from fractions import Fraction as Fr
iv.dps = 30
INTERVALS = [('1/10', '3/25', '17/1000'), ('3/25', '3/20', '23/1000'), ('3/20', '1/5', '35/1000'),
             ('1/5', '1/4', '62/1000'), ('1/4', '3/10', '95/1000'), ('3/10', '7/20', '11/100'),
             ('7/20', '2/5', '12/100'), ('2/5', '9/20', '11/100'), ('9/20', '51/100', '9/100')]
def I(fr): fr = Fr(fr); return iv.mpf(fr.numerator) / fr.denominator
M0 = 160
ok = True
mins = []
for a, b, s in INTERVALS:
    assert Fr(M0) >= 1 / (2 * Fr(s))
    sig, rb, m = I(s), I(b), iv.mpf(M0)
    lhs = m * sig
    rhs = iv.log(2 * iv.pi * m * rb / (1 - rb)**2) / 2 + 1 / (12 * m) + iv.mpf(1) / 12
    marg = lhs - rhs
    print('r <= %-7s margin %s' % (b, iv.nstr(marg, 8)))
    ok &= marg.a > 0; mins.append(marg.a)
m = iv.mpf(M0)
lhs = iv.exp(iv.mpf(3) / 2 / (1 + 1 / iv.sqrt(m))**2)
rhs = iv.pi / iv.sqrt(iv.mpf(2)) * iv.mpf(10) / 9 * iv.exp(1 / (12 * m) + 1 / (12 * iv.sqrt(m)))
print('Regime A: lhs %s, rhs %s' % (iv.nstr(lhs, 8), iv.nstr(rhs, 8)))
ok &= lhs.a > rhs.b
ok &= Fr(M0 + 1, 2 * M0 + 1) <= Fr(51, 100)
print('smallest Regime B margin >=', iv.nstr(min(mins), 6))
print('INTERVAL CHECK:', 'PASS' if ok else 'FAIL')
