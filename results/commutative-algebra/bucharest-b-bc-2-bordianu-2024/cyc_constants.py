"""One-variable conditions for the cycle (proof.md, Section 3c).
Same as B-BC-1/gf_constants.py, with the extra factor |g(w)| <= (1-2r^2)^(-1/2),
g(w) = (1+2w)/(1+w)^2, and with k <= m (so r <= 1/2 <= 51/100).
Regime B, interval i:  m*sigma_i >= 0.5*log(2*pi*m*r1/(1-r1)^2) + 1/(12m) + 1/12
                                    - 0.5*log(1-2*r1^2),   r1 = r_{i+1}.
Regime A: exp(C1/(1+m^-1/2)^2) >= (pi/(2 sqrt C2))*(10/9)*exp(1/(12m)+1/(12 sqrt m))/sqrt(1-2/100).
"""
import sys
sys.path.insert(0, '../B-BC-1')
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
    rhs = log(2*pi*M0*b/(1-b)**2)/2 + mpf(1)/(12*M0) + mpf(1)/12 - log(1-2*b*b)/2
    print('interval up to r=%s: m*sigma=%.4f needed=%.4f margin=%.4f' % (b, lhs, rhs, lhs-rhs))
    ok &= lhs > rhs
C1, C2 = mpf(3)/2, mpf(1)/2
lhs = exp(C1/(1+1/sqrt(M0))**2)
rhs = pi/(2*sqrt(C2))*mpf(10)/9*exp(mpf(1)/(12*M0)+1/(12*sqrt(M0)))/sqrt(1-mpf(2)/100)
print('Regime A at m=M0: %.4f >= %.4f' % (lhs, rhs)); ok &= lhs > rhs
print('M0 =', M0, 'OK' if ok else 'FAIL')
