# Region R2 of proof_H.md: 0.2 sqrt(n) < k <= KAP1 n, n >= N2 (both path and cycle ideals).
# Checks (a) the polynomial inequality behind log Lam(r) <= -r^2 + 2 r^3 on [0, 1/20];
#        (b) the cosine-sum facts S1 in {0,-1/2}, |S2| <= 1 (path), S1' >= 0, |S2'| <= 1 (cycle).  These are exact
#            identities for every n (geometric sums): path S1 = 0 (n even), -1/2 (n odd); S2 = -1 (n even), -1/2 (n odd);
#            cycle S1' = 0 (n even), 1/2 (n odd); S2' = 0 (n even), -1/2 (n odd).  The loop below is a numerical sanity
#            check of these closed forms for n <= 3000; the proof uses the closed forms;
#        (c) the final one-variable inequality  Bmax(r) < 0  on (0, r_max]  (interval arithmetic).
# Replay: python3 r2_cert.py    (needs mpmath, sympy)
import math
import sympy as sp
import mpmath as mp
from mpmath import iv
iv.dps = 30
r = sp.symbols('r')
poly = sp.expand((1 + r - 2*r**2 + 4*r**3)**2 - (1-r)*(1+3*r))
q3 = sp.Poly(sp.cancel(poly/r**3), r)
print('(a) (1+r-2r^2+4r^3)^2 - (1-r)(1+3r) = r^3 *', q3.as_expr())
# q3 on [0,1/20]: constant term minus sum of |higher coefficients| * (1/20)^i > 0
cs = q3.all_coeffs()[::-1]
low = cs[0] - sum(abs(cs[i])*sp.Rational(1,20)**i for i in range(1, len(cs)))
assert low > 0; print('    positive on [0,1/20]: lower bound', low)
assert all(1 - x**2 + 2*x**3 > 0 for x in [0, sp.Rational(1,20)])  # monotone part: 1 - r^2 + 2r^3 >= 1 - r^2 > 0
# (b) cosine sums
worst = 0
for n in range(3, 3001):
    D = (n+1)//2; N1 = n+2
    S1 = sum(math.cos(2*math.pi*l/N1) for l in range(1, D+1)); S2 = sum(math.cos(4*math.pi*l/N1) for l in range(1, D+1))
    assert min(abs(S1), abs(S1+0.5)) < 1e-9 and abs(S2) <= 1+1e-9
    Dc = n//2
    S1c = sum(math.cos((2*l-1)*math.pi/n) for l in range(1, Dc+1)); S2c = sum(math.cos(2*(2*l-1)*math.pi/n) for l in range(1, Dc+1))
    assert S1c >= -1e-9 and abs(S2c) <= 1+1e-9
print('(b) closed-form cosine sums (exact for all n) agree numerically for 3 <= n <= 3000')
# (c)
N2 = 10**5
C0 = mp.mpf('0.784240817821717608645460823553078613436')
c_lo, c_hi = iv.mpf(C0 - mp.mpf('0.00003')), iv.mpf(C0 + mp.mpf('0.00003'))
KAP1 = iv.mpf('0.006')
r_max = KAP1/((1-c_hi)+KAP1)
s_min = iv.mpf('0.04')/((1-c_lo) + iv.mpf('0.2')/iv.sqrt(N2))**2
small = 1/(12*iv.mpf('0.2')*iv.sqrt(N2)) + 1/(12*(1-c_hi)*N2) + iv.mpf(10)**-100
def Bmax(R):
    epsf = 1/((1-c_hi)*N2) + 2*R*(1 + c_hi + iv.mpf(4)/N2)/(1-c_hi) + iv.mpf('3.55')*c_hi*R**2/(1-c_hi)
    assert epsf.b < 1
    s = iv.mpf([max(mp.mpf(s_min.a), mp.mpf((N2*R**2).a)), mp.inf])
    return -s.a*(1-2*R) + iv.log(iv.pi/2) - iv.mpf(5)/2*iv.log(1-R) - iv.log(1-epsf)/2 + small
NS = 4000; worstB = -mp.inf
for i in range(NS):
    R = iv.mpf([mp.mpf(r_max.b)*i/NS, mp.mpf(r_max.b)*(i+1)/NS])
    b = Bmax(R).b; worstB = max(worstB, b)
    assert b < 0, 'R2 fails near r = %s' % R
print('(c) r_max = %s, s_min = %s;  max over (0, r_max] of the log-ratio bound = %s < 0' % (mp.nstr(r_max.b, 6), mp.nstr(s_min.a, 6), mp.nstr(worstB, 6)))
print('r2_cert: OK')
