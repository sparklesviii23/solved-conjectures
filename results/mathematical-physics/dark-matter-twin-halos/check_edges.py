"""Certificate 3: the edge law, the two roots of Theorem 2, and the monotonicity statements of Theorem 3."""
import numpy as np, sympy as sp, sys
from scipy.special import gamma as Ga; from scipy.optimize import brentq; from scipy.stats import qmc
bad = 0
def rep(ok, t): global bad; bad += not ok; print('PASS' if ok else 'FAIL', t)
# edge law with a cut-off e(L) that is not constant
Phi = lambda r: np.log(1+r*r)/2+.3*r*r/(1+r); dPhi = lambda r: r/(1+r*r)+.3*(2*r/(1+r)-r*r/(1+r)**2)
e = lambda L: 1.+.12*L-.05*L*L; de = lambda L: .12-.1*L; a = lambda L: 1+.5*L; W = lambda R: brentq(lambda w: w*w/2+Phi(R)-e(R*w), 1e-9, 9.)
q = qmc.Sobol(3, seed=3).random_base2(19); x = 2*q-1; x = x[(x**2).sum(1) < 1]; err = []
for k in (0, .5, 1, 2):
    Ck = (2*np.pi)**1.5*Ga(k+1)/Ga(k+2.5)
    for R in (.15, .5, .9, 1.3):
        w = W(R); s = de(R*w); h = 1e-5; w1 = (W(R+h)-W(R-h))/2/h; O2 = dPhi(R)/R; assert abs((O2-s*s)-(w-s*R)*(s-w1)/R) < 1e-6; A = Ck*a(R*w)*(w-s*R)**(k+.5)*(R*w)**.5*(s-w1)**-.5; u = 1e-4
        H = np.array([[O2, s, 0], [s, 1, 0], [0, 0, 1-s*R/w]]); T = np.linalg.inv(np.linalg.cholesky(H)).T*np.sqrt(2*(w-s*R)*u)*1.15; z, vx, vy = (x@T.T).T; v = w-u; r = np.sqrt(R*R+z*z); L = np.sqrt((z*vy)**2+(z*vx-R*v)**2+(R*vy)**2); g = e(L)-(v*v+vx*vx+vy*vy)/2-Phi(r)
        err.append(abs((np.where(g > 0, np.maximum(g, 1e-300)**k*a(L), 0)).mean()*4*np.pi/3*abs(np.linalg.det(T))/(A*u**(k+1.5))-1))
rep(max(err) < 2e-3, 'edge law at depth u=1e-4, k = 0, 0.5, 1, 2: largest relative error %.1e' % max(err))
# Theorem 2: quadratic in s, roots 0 and -cL (exact)
c, R, s = sp.symbols('c R s', positive=True); s = sp.Symbol('s', real=True); w = sp.sqrt((1-R**2)/(1+c*R**2)); wp = sp.diff(w, R); amp2 = lambda s, w, wp, R: (w-s*R)/(s-wp)      # squared amplitude ratio without a(L), k = 0 (factor RW = L cancels)
L = R*w; R2 = w; w2 = R; wp2 = 1/wp                                 # swap symmetry: partner radius W(R), slope 1/W'
rep(sp.simplify(w.subs(R, R2)-R) == 0 and sp.simplify(wp.subs(R, R2)-wp2) == 0, 'partner radius of R is W(R) (exact)')
quad = sp.together(amp2(s, w, wp, R)*amp2(0, w2, wp2, R2)-amp2(s, w2, wp2, R2)*amp2(0, w, wp, R)); num = sp.numer(quad); v = {c: sp.Rational(3, 2), R: sp.Rational(3, 10)}
P = sp.Poly(sp.expand(sp.simplify(num.subs(v))), s); rt = [sp.N(t, 30) for t in P.all_roots(multiple=True)] if False else [sp.N(t, 30) for t in sp.roots(P)]; tgt = [0, sp.N(-(c*L).subs(v), 30)]
rep(P.degree() == 2 and max(min(abs(t-g) for t in rt) for g in tgt) < 1e-25, 'Theorem 2: degree 2, roots 0 and -cL')
rep(sp.simplify(num.subs(s, -c*L)) == 0 and sp.simplify(num.subs(s, 0)) == 0, 'Theorem 2: both roots exact for all c, R')
# Theorem 3: random haloes with density >= 0 and Omega^2 non-increasing; constant cut-off
rng = np.random.default_rng(2); nD = nm = bad3 = 0
for _ in range(400):
    al = rng.uniform(0, 1.9); be = rng.uniform(max(al, .1), 3); rs = 10**rng.uniform(-1, .7); r = np.linspace(1e-4, 1, 6001); O2 = (r/rs)**-al*(1+r/rs)**(al-be); Vc2 = O2*r*r; F = O2*r; ph = np.concatenate([[0], np.cumsum((F[1:]+F[:-1])/2*np.diff(r))]); w = np.sqrt(np.maximum(2*(ph[-1]-ph), 0)); L = r*w; j = L.argmax()
    for l in L[j]*np.array([.1, .3, .6, .9, .99]):
        R1 = np.interp(l, L[:j+1], r[:j+1]); R2 = np.interp(-l, -L[j:], r[j:]); g = lambda y, R: np.interp(R, r, y); V1, V2 = g(Vc2, R1), g(Vc2, R2); nD += 1; bad3 += not (l*l*(1/V1-1/V2) <= (R2*R2-R1*R1)*(1+1e-6)+1e-7)
        k = rng.uniform(0, 3); w1, w2 = l/R1, l/R2; p1, p2 = -V1/l, -V2/l; lo, hi = max(p1, p2), w2/R2; S = lo+(hi-lo)*(np.arange(1, 4000)/4000); G = .5*np.log((S-p1)/(S-p2))-(k+.5)*np.log((w1-S*R1)/(w2-S*R2))*-1*-1; G = .5*np.log((S-p1)/(S-p2))-(k+.5)*(np.log(w1-S*R1)-np.log(w2-S*R2))*1
        dG = np.diff(.5*np.log((S-p1)/(S-p2))-(k+.5)*np.log((w1-S*R1)/(w2-S*R2)))
        G2 = -.5*np.log((S-p1)/(S-p2))+(k+.5)*np.log((w1-S*R1)/(w2-S*R2)); sg = np.sign(np.diff(G2)); ch = (np.diff(sg) != 0).sum(); nm += p1 <= p2; bad3 += (ch > 1) or (p1 <= p2 and ch > 0)
rep(bad3 == 0, 'Theorem 3: inequality for D and root count at %d (halo, L) pairs; %d pairs with falling rotation curve are monotone' % (nD, nm))
sys.exit(bad > 0)
