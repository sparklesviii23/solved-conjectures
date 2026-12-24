"""One-variable conditions on m used in proof_gf.md (Regimes A and B).
Regime B, interval i (r in [r_i, r_{i+1}], margin sigma_i) needs, for m >= M0,
   m*sigma_i >= 0.5*log(2*pi*m*r_{i+1}/(1-r_{i+1})^2) + 1/(12m) + 1/12.     (*)
h(m) = m*sigma - 0.5*log m is increasing for m >= 1/(2 sigma), so (*) at
m = M0 (with M0 >= 1/(2 sigma_i)) gives (*) for all m >= M0.
Regime A needs, for m >= M0,
   exp(C1/(1+m^{-1/2})^2) >= (pi/(2 sqrt(C2)))*(10/9)*exp(1/(12m)+1/(12 sqrt m)),
whose left side increases and right side decreases in m.
Evaluated with 50-digit mpmath; the printed margins are far from rounding level.
"""
from mpmath import mp, mpf, log, pi, sqrt, exp
from fractions import Fraction as Fr
from gf_certify import INTERVALS
mp.dps = 50
M0 = 160
ok = True
for a, b, s in INTERVALS:
    s = mpf(Fr(s).numerator)/Fr(s).denominator
    b = mpf(Fr(b).numerator)/Fr(b).denominator
    assert M0 >= 1/(2*s)
    lhs = M0*s
    rhs = log(2*pi*M0*b/(1-b)**2)/2 + mpf(1)/(12*M0) + mpf(1)/12
    print('interval up to r=%s: m*sigma=%.4f  needed=%.4f  margin=%.4f' % (b, lhs, rhs, lhs-rhs))
    ok &= lhs > rhs
C1, C2 = mpf(3)/2, mpf(1)/2
lhs = exp(C1/(1+1/sqrt(M0))**2)
rhs = pi/(2*sqrt(C2))*mpf(10)/9*exp(mpf(1)/(12*M0)+1/(12*sqrt(M0)))
print('Regime A at m=M0: %.4f >= %.4f' % (lhs, rhs)); ok &= lhs > rhs
# r <= 51/100 for k <= m+1 needs (m+1)/(2m+1) <= 51/100, i.e. m >= 49
ok &= Fr(M0+1, 2*M0+1) <= Fr(51, 100)
print('M0 =', M0, 'OK' if ok else 'FAIL')
