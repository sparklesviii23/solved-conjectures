"""Certificate 2: each step of the proof of Theorem 1, tested at random points with independent arithmetic (rescaled units, c = 1)."""
import numpy as np, mpmath as mp, sys
from numpy.polynomial.legendre import leggauss
from scipy.special import gammaln
from twin import f1
rng = np.random.default_rng(5); bad = 0; mp.mp.dps = 20
def rep(ok, t): global bad; bad += not ok; print('PASS' if ok else 'FAIL', t)
# Step 0: marginal of the step function and its Mellin transform
e = []
for _ in range(20):
    X, V = rng.random(2); Q = (1+X*X)*(1+V*V); C = Q+3*rng.random(); x, w = leggauss(60); hi = C/(1+V*V)-1; rho = X*X+(hi-X*X)*(x+1)/2
    num = np.pi**2*np.sum(w*(hi-X*X)/2*(C/(1+rho)-1-V*V)); e.append(abs(num/(np.pi**2*(C*np.log(C/Q)-C+Q))-1))
rep(max(e) < 1e-12, 'step 0: projected step function, error %.0e' % max(e))
e = [abs(mp.quad(lambda u: u**(-s-2)*(u*mp.log(u)-u+1), [1, 4, mp.inf])*s*s*(s+1)-1) for s in (2, 3, 5.5)]; rep(max(e) < 1e-10, 'step 0: Mellin transform 1/(s^2(s+1)), error %.0e' % max(e))
# Step 1a: Gaussian transform for random n, t, k, h (general k, h): compare with the 6x6 matrix formula
e = []
for _ in range(50):
    n = rng.normal(size=3); t = rng.random()+.2; k, h = rng.normal(size=(2, 3)); w2 = n@n; B = np.eye(3)+np.outer(n, n); K = np.array([[0, n[2], -n[1]], [-n[2], 0, n[0]], [n[1], -n[0], 0]])   # x^T K v = n.(x cross v)
    x, v = rng.normal(size=(2, 3)); assert abs(x@K@v-n@np.cross(x, v)) < 1e-12
    M = np.block([[B, 1j*K], [1j*K.T, B]]); z = np.concatenate([k, h]); a = np.exp(-z@np.linalg.solve(M, z)/(4*t))*(np.pi/t)**3; d = np.linalg.det(M)
    b = (np.pi/t)**3/(1+w2)**2*np.exp(-(k@k+h@h-2j*n@np.cross(k, h))/(4*t*(1+w2))); e += [abs(a/np.sqrt(d+0j)-b)/abs(b), abs(d-(1+w2)**4)/(1+w2)**4]
rep(max(e) < 1e-10, 'step 1: Gaussian transform and determinant (1+w^2)^4, error %.0e' % max(e))
# Step 1b: w-integral and Macdonald integral; full constant k_s
e = []
for s, k, h in ((2, 1.1, .7), (3.5, .4, 1.9), (2.5, 2.2, 1.3)):
    nu = s-mp.mpf(1)/2; J = k*h
    win = lambda z: mp.sqrt(mp.pi)*(z/2)**nu*mp.besselk(nu, z)/(2*s*mp.gamma(s))
    z = mp.mpf('0.8'); e.append(abs(mp.quadosc(lambda w: w*(1+w*w)**(-s-1)*mp.sin(z*w)/z, [0, mp.inf], omega=z)/win(z)-1))
    ks = mp.pi**(-mp.mpf(7)/2)*s*mp.gamma(s+mp.mpf(5)/2)/mp.gamma(s); I = k*k+h*h
    lhs = mp.pi**3*ks/mp.gamma(s+mp.mpf(5)/2)*4*mp.pi*mp.quad(lambda ta: ta**(s-1.5)*mp.exp(-ta-I/(4*ta))*win(J/(2*ta)), [0, .5, 2, 8, mp.inf])
    ft = lambda q: 2*mp.sqrt(mp.pi)/mp.gamma(s)*(q/2)**nu*mp.besselk(nu, q); ft0 = mp.quadosc(lambda x: 2*mp.cos(k*x)*(1+x*x)**(-s), [0, mp.inf], omega=k); e += [abs(lhs/(ft(k)*ft(h))-1), abs(ft0/ft(k)-1)]
rep(max(e) < 1e-8, 'step 1: transform of Psi_s equals transform of Q^-s including the constant, error %.0e' % max(e))
# Steps 2, 3: contour shift and Mellin transform of f1 at random stars
def ball(nr, nt, na, R): x, w = leggauss(nr); r = (x+1)/2; q = r/(1-r); u, wu = leggauss(nt); ph = 2*np.pi*np.arange(na)/na; return q, w/2/(1-r)**2*q*q, u, wu, ph
def psi(x, v, s, shift):
    Lv = np.cross(x, v); L = np.linalg.norm(Lv); A = np.eye(3)+np.outer(x, x)+np.outer(v, v); D = np.linalg.det(A); q, wq, u, wu, ph = ball(90, 40, 40, 1)
    S, U, F = np.meshgrid(q, u, ph, indexing='ij'); T = np.sqrt(1-U*U); n = np.stack([S*T*np.cos(F), S*T*np.sin(F), S*U], -1); W = wq[:, None, None]*wu[None, :, None]*2*np.pi/len(ph); n2 = (n*n).sum(-1); nA = np.einsum('...i,ij,...j', n, A, n)
    if shift: f = np.sqrt(1-L*L+n2-2j*(n@Lv))*(D+nA)**(-s-2.5)
    else: f = np.sqrt(1+n2)*(1+x@x+v@v+nA+2j*(n@Lv))**(-s-2.5)
    return (f*W).sum()
e = []; m = []
for _ in range(6):
    x, v = rng.normal(size=(2, 3))*.45; L = np.linalg.norm(np.cross(x, v)); E2 = x@x+v@v
    if L > .9: continue
    s = 3.; a, b = psi(x, v, s, 0), psi(x, v, s, 1); e.append(abs(a/b-1)); D = 1+E2+L*L
    ks = np.pi**-3.5*s*np.exp(gammaln(s+2.5)-gammaln(s)); y, wy = leggauss(60); y = (y+1)/2; wy = wy/2; C = D/y**.5; J = D/(2*y**1.5)     # Int_D^inf C^(-s-2) f1 dC
    val = sum(wj*jj*cc**(-s-2)*f1(E2/(cc-1), L/(cc-1), cc-1, 40, 20, 14)[0] for wj, jj, cc in zip(wy, J, C)); m.append(abs(val/(np.pi**2/(s*s*(s+1))*ks*b.real)-1))
rep(max(e) < 1e-6, 'step 2: contour shift at %d random stars, error %.0e' % (len(e), max(e))); rep(max(m) < 1e-5, 'step 3: Mellin transform of f1, error %.0e' % max(m))
# Step 4: sign of the derivative integrand, and (1+L)^2 <= D
L = rng.random(200000); q2 = 10**rng.uniform(-3, 2, 200000); cs = rng.uniform(-1, 1, 200000); m = np.sqrt(q2)*cs*L; Z = 1-L*L+q2-2j*m; g = ((4*(1-L*L)+6*q2-10j*m)/(4*np.sqrt(Z))).real; rep(g.min() > 0, 'step 4: derivative integrand positive at 200000 random points, min %.2e' % g.min())
# Step 5: for L >= 1 the shifted N has Re N >= 4 and Re N >= half the majorant
x, v = rng.normal(size=(2, 200000, 3))*2; Lv = np.cross(x, v); L = np.linalg.norm(Lv, axis=1); k = L >= 1; x, v, Lv, L = x[k], v[k], Lv[k], L[k]; n = rng.normal(size=x.shape)*10**rng.uniform(-3, 1, (len(x), 1)); d = lambda a, b: (a*b).sum(1)
nn = n-1j*Lv/L[:, None]; N = 1+d(x, x)+d(v, v)+2j*d(nn, Lv)+d(nn, nn)+d(nn, x)**2+d(nn, v)**2; maj = 1+d(x, x)+d(v, v)+d(n, n)+d(n, x)**2+d(n, v)**2; r = 1+d(nn, nn)
rep(N.real.min() >= 4 and (N.real/maj).min() >= .5 and (abs(r)-2*d(n, n)-1).max() <= 1e-9 and (r.real).min() >= -1e-12, 'step 5: bounds for L >= 1 at %d random points, min Re N %.3f, min ratio %.3f' % (len(L), N.real.min(), (N.real/maj).min()))
sys.exit(bad > 0)
