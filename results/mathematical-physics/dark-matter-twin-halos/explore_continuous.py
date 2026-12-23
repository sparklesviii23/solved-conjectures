"""Exploration, not a proof: twins whose star density f vanishes continuously at the edge (exponent k > 0).
e1(L)=E0-alpha L^2/2; e2 from the amplitude condition (or a wrong e2 as control). LP: f_i=(e_i(L)-E) h_i(E,L^2), h_i>=0, minimise max |P1/P2 - 1|-like residual."""
import numpy as np, sys
from numpy.polynomial.legendre import leggauss
from numpy.polynomial import chebyshev as Ch
from scipy.optimize import brentq, linprog; from scipy.special import roots_jacobi
c, alpha, k, mode = float(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3]), sys.argv[4]; degs = [2, 4, 6, 8]
C = 1+c; Lc = (np.sqrt(C)-1)/c; W2 = lambda q: (1-q)/(1+c*q)
def s2(l):                                    # second root at angular momentum l, given s1=-alpha l
    # R^2 from R^2 W2(R^2)=l^2:  -q^2+q(1-c l^2)-l^2=0
    B = 1-c*l*l; q1 = (B-np.sqrt(max(B*B-4*l*l, 0)))/2; R1 = np.sqrt(q1); w1 = np.sqrt(W2(q1)); p1 = -R1*C/(1+c*q1)**2/w1; R2, w2, p2 = w1, R1, 1/p1; s1 = -alpha*l
    G = lambda s: .5*np.log((s-p1)/(s-p2))+(k+.5)*np.log((w2-s*R2)/(w1-s*R1)); lo, hi = p1, w2/R2; xs = lo+(hi-lo)*(np.arange(1, 4000)/4000.); g = np.array([G(x) for x in xs])-G(s1); r = [brentq(lambda x: G(x)-G(s1), xs[i], xs[i+1]) for i in np.flatnonzero(g[1:]*g[:-1] < 0)]; r = [x for x in r if abs(x-s1) > 1e-7]
    return r[0] if r else np.nan
n = 24; t = np.cos(np.pi*(np.arange(n)+.5)/n); l2 = Lc**2*(t+1)/2; y = np.array([s2(np.sqrt(q)) for q in l2])/np.sqrt(l2)      # e2'(L)/L as a function of L^2
if np.isnan(y).any(): print('no second root everywhere'); sys.exit()
if mode == 'wrong': y = -alpha+(y+alpha)*.5
co = Ch.chebfit(t, y, n-1); ci = Ch.chebint(co)*Lc**2/4; ci[0] -= Ch.chebval(-1, ci)          # e = E0 + int s dL = E0 + (1/2) int y d(L^2)
E1 = lambda q: -alpha*q/2; E2 = lambda q: Ch.chebval(2*q/Lc**2-1, ci); Ph = [lambda q: E1(q*W2(q))-W2(q)/2, lambda q: E2(q*W2(q))-W2(q)/2]; ee = [E1, E2]
r = np.linspace(.002, .998, 999)
for i in (0, 1):
    F = np.gradient(Ph[i](r*r), r); O2 = F/r; rho = np.gradient(O2*r**3, r)/r**2/3; print('halo %d: Omega^2 centre %.3f, R_c %.3f, edge %.3f; density centre %.3f, min %.3f; density decreases outward: %s, mean density decreases: %s' % (i+1, O2[2], np.interp(np.sqrt(Lc), r, O2), O2[-3], rho[5], rho[5:-5].min(), bool((np.diff(rho[8:-8]) < 1e-4).all()), bool((np.diff(O2[8:-8]) < 1e-5).all())))
g = np.sin(np.pi/2*(np.arange(13)+.5)/13); pts = [(R, v) for R in g for v in g*np.sqrt(W2(R*R))]
nr, nt, na = 14, 14, 24; xr, wr = roots_jacobi(nr, k, 0); xr, wr = (xr+1)/2, wr/2**(k+1); u, wu = leggauss(nt); ph = 2*np.pi*(np.arange(na)+.5)/na; U, F = np.meshgrid(u, ph, indexing='ij'); dirs = np.stack([U, np.sqrt(1-U*U)*np.cos(F), np.sqrt(1-U*U)*np.sin(F)], -1).reshape(-1, 3); wd = (wu[:, None]*2*np.pi/na*np.ones(na)).ravel()
def nodes(i, R, v):
    def G(rh):
        z, vx, vy = (rh[..., None]*dirs[:, None, :]).transpose(2, 0, 1); q = R*R+z*z; L2 = (z*vy)**2+(z*vx-R*v)**2+(R*vy)**2; E = (v*v+vx*vx+vy*vy)/2+Ph[i](np.minimum(q, 1.)) + 5*np.maximum(q-1, 0); return ee[i](np.minimum(L2, Lc**2))-E, E, L2
    m = np.linspace(0, 1.6, 41)*np.ones((len(dirs), 1)); g0 = G(m)[0]; j = (g0 < 0).argmax(1); a, b = m[0][j-1], m[0][j]
    for _ in range(45): h = (a+b)/2; ok = G(h[:, None])[0][:, 0] > 0; a = np.where(ok, h, a); b = np.where(ok, b, h)
    rh = a[:, None]*xr[None, :]; g1, E, L2 = G(rh); return (np.maximum(g1, 0)/(1-xr)).ravel(), E.ravel(), L2.ravel(), (wd[:, None]*a[:, None]**3*wr[None, :]*xr[None, :]**2).ravel()
N = [[nodes(i, R, v) for R, v in pts] for i in (0, 1)]; Emin = [Ph[i](0.) for i in (0, 1)]
grid = []
for i in (0, 1):
    l = Lc*np.linspace(0, 1, 26); g_ = []
    for L in l:
        q = np.linspace(1e-6, 1, 4000); eff = Ph[i](q)+L*L/2/q; lo = eff.min() if L > 0 else Emin[i]; g_.append(np.stack([np.linspace(lo, ee[i](L*L), 26), np.full(26, L*L)], -1))
    grid.append(np.concatenate(g_))
for d in degs:
    ij = [(a, b) for a in range(d+1) for b in range(d+1-a)]; I = np.eye(d+1); T = Ch.chebval; bas = lambda i, E, L2: np.stack([T(2*(E-Emin[i])/(0-Emin[i])-1, I[a])*T(2*L2/Lc**2-1, I[b]) for a, b in ij], -1)
    A = [np.array([((w*g1**k)[:, None]*bas(i, E, L2)).sum(0) for g1, E, L2, w in N[i]]) for i in (0, 1)]; sc = np.array([(w*g1**k).sum() for g1, E, L2, w in N[0]]); B = [bas(i, *grid[i].T) for i in (0, 1)]; m = len(ij); K = np.hstack([A[0], -A[1]])/sc[:, None]; one = np.ones((len(sc), 1)); Z = np.zeros((len(B[0]), m))
    res = linprog(np.r_[np.zeros(2*m), 1], A_ub=np.vstack([np.hstack([K, -one]), np.hstack([-K, -one]), np.hstack([-B[0], Z, np.zeros((len(Z), 1))]), np.hstack([Z, -B[1], np.zeros((len(Z), 1))])]), b_ub=np.zeros(2*len(sc)+2*len(Z)), A_eq=np.r_[(A[0]/sc[:, None]).mean(0), np.zeros(m+1)][None], b_eq=[1], bounds=(None, None), method='highs')
    if res.x is None: print('deg', d, res.message[:60]); continue
    x = res.x; h = [B[i]@x[i*m:(i+1)*m] for i in (0, 1)]; print('%s c=%g alpha=%g k=%g degree %d: largest relative mismatch %.1e   min h1 %.3f min h2 %.3f (mean %.2f %.2f)' % (mode, c, alpha, k, d, x[-1], h[0].min(), h[1].min(), h[0].mean(), h[1].mean()), flush=True)
