# r2_saddle_heuristic.py -- NON-RIGOROUS leading-order saddle-point prediction (proof.md, Section 7).
# For j = alpha*sqrt(n): log a_j(n) ~ (j/2) log n + sqrt(n) Phi(alpha); the n^2-normalized log-margin of (ii)
# divided by (j-1) tends to -K(alpha)/(4 alpha), K = alpha^2 Phi'' + alpha Phi' - Phi - 2 alpha.
# Parametrized by w in (0,1): G(w) = int_0^oo -log(1-(1+wx)e^{-x}) dx, tau^2 = G + wG', alpha = wG'/tau.
# Replay: python -I r2_saddle_heuristic.py
from mpmath import mp, quad, log, exp, expm1, sqrt, pi, inf, mpf
mp.dps = 50
def den(w, x): return -expm1(-x)-w*x*exp(-x)
def pts(w):
    e = 1-w; return [0]+[e*10**k for k in range(-1, 4) if e*10**k < 1]+[1, 5, inf]
def G(w): return quad(lambda x: -log(den(w, x)), pts(w))
def Gp(w): return quad(lambda x: x*exp(-x)/den(w, x), pts(w))
c0 = 2*pi/sqrt(6)
def pt(w):
    g = G(w); gp = Gp(w); tau = sqrt(g+w*gp); al = w*gp/tau
    return al, 2*tau-al-al*log(w*tau)-c0, -log(w*tau)
for w in [mpf(x) for x in ['0.01', '0.1', '0.3', '0.5', '0.7', '0.9', '0.99', '0.999', '0.9999', '0.999999', '0.99999999']]:
    h = (1-w)/1000
    a1, P1, d1 = pt(w-h); a2, P2, d2 = pt(w+h); a, P, d = pt(w)
    K = a*a*(d2-d1)/(a2-a1)+a*d-P-2*a
    print('alpha=%.4f  predicted normalized margin -K/(4 alpha) = %.4f' % (float(a), float(-K/(4*a))))
