"""Common formulas. Units: outermost tracer radius a = 1, circular frequency of the uniform halo = 1, 0 < c < 3.
Halo 1: Phi1 = r^2/2.            Halo 2: Phi2 = -(1+c)/(2c(1+c r^2)).
Stars 1: f1(E,L) (closed form).  Stars 2: f2 = 1 for E < -1/(2c), else 0."""
import numpy as np
from numpy.polynomial.legendre import leggauss
W2 = lambda q, c: (1-q)/(1+c*q)                                  # squared largest velocity at squared radius q
Lmax = lambda c: (np.sqrt(1+c)-1)/c
def f1(E2, L, c, nr=24, nt=12, na=8):
    """E2 = 2E = r^2+v^2, L = |x cross v|."""
    E2, L = np.broadcast_arrays(np.atleast_1d(np.asarray(E2, float)), np.atleast_1d(np.asarray(L, float))); e = c*E2; l = c*L; C = 1+c
    D = 1+e+l*l; T = np.maximum(C-D, 0); q = np.sqrt(np.maximum(e*e-4*l*l, 0)); a2 = (e+q)/2; b2 = (e-q)/2
    x, w = leggauss(nr); th = np.pi/4*(x+1); s = np.sin(th); wr = w*np.pi/4*s*s
    u, wu = leggauss(2*nt); u, wu = u[nt:], 2*wu[nt:]; ph = np.pi/2*(np.arange(na)+.5)/na
    S, U, F = np.meshgrid(s, u, ph, indexing='ij'); Wt = (wr[:, None, None]*wu[None, :, None]*(2*np.pi/na)*np.ones_like(F)).ravel()
    m3 = (S*U).ravel(); mp = (S*np.sqrt(1-U*U)).ravel(); c2 = np.cos(F.ravel())**2; out = np.zeros(E2.shape); ok = (C > D) & (l < 1)
    for i in np.array_split(np.flatnonzero(ok), max(1, ok.sum()//4000+1)):
        t = T.flat[i][:, None]; ll = l.flat[i][:, None]; im = np.sqrt(t)*m3*ll
        n2 = t*(mp**2*(c2/(1+a2.flat[i][:, None])+(1-c2)/(1+b2.flat[i][:, None]))+m3**2); Z = 1-ll*ll+n2-2j*im
        out.flat[i] = ((2*(1-ll*ll)+3*n2-5j*im)/(2*np.sqrt(Z))).real@Wt/np.pi**2/np.sqrt(D.flat[i])
    return out
class Table:
    """Chebyshev interpolation of f1 in w = (2E-2L)/(1-cL^2-2L) and L/Lmax; .err is the error at random orbits."""
    def __init__(self, c, n=26, seed=0, **kw):
        self.c, self.n = c, n; t = np.cos(np.pi*(np.arange(n)+.5)/n); u = (t+1)/2; L = Lmax(c)*u[None, :]; g = 1-c*L*L-2*L
        F = f1(2*L+g*u[:, None], np.broadcast_to(L, (n, n)), c, **kw); V = np.polynomial.chebyshev.chebvander(t, n-1); I = np.linalg.inv(V); self.K = I@F@I.T
        r = np.random.default_rng(seed); L = Lmax(c)*r.random(400); E2 = 2*L+(1-c*L*L-2*L)*r.random(400); self.err = abs(self(E2, L)-f1(E2, L, c, **kw)).max()
    def __call__(self, E2, L):
        c, n = self.c, self.n; g = np.maximum(1-c*L*L-2*L, 1e-300); w = np.clip((E2-2*L)/g, 0, 1); sh = np.shape(E2); A = np.arccos(2*w.ravel()-1); B = np.arccos(np.clip(2*L/Lmax(c)-1, -1, 1)).ravel(); out = np.empty(A.size)
        for i in range(0, A.size, 100000):
            k = np.arange(n); out[i:i+100000] = np.einsum('ij,ij->i', np.cos(np.outer(A[i:i+100000], k))@self.K, np.cos(np.outer(B[i:i+100000], k)))
        return out.reshape(sh)
def P2(R, v, c):
    """Exact projected density of model 2: pi * int dz (W2(R^2+z^2)-v^2)_+ in closed form."""
    zm = np.sqrt(np.maximum(W2(v*v, c)-R*R, 0)); k = 1+c*R*R
    return np.pi*(2*(1+c)/c*np.arctan(zm*np.sqrt(c/k))/np.sqrt(c*k)-2*zm*(1/c+v*v))
def P1(R, v, c, F, nz=48, nr=18, na=36):
    """Projected density of model 1 (star density F(2E,L)) by quadrature over z and the two unseen velocities."""
    m = 1-R*R-v*v-c*R*R*v*v; B = c*m-1+c*c*R*R*v*v; zm = np.sqrt((B+np.sqrt(B*B+4*c*m))/(2*c)); th, wt = leggauss(nz); z = zm*np.sin(np.pi/2*th); wz = wt*np.pi/2*zm*np.cos(np.pi/2*th)
    a = 1+c*z*z; b = 1+c*(z*z+R*R); x0 = c*z*R*v/a; K = np.maximum(1-R*R-z*z-v*v-c*R*R*v*v+a*x0**2, 0)
    s, ws = leggauss(nr); s = (s+1)/2; ws = ws/2; ph = 2*np.pi*(np.arange(na)+.5)/na; rad = np.sqrt(K[:, None, None]*s[None, :, None])
    vx = x0[:, None, None]+rad*np.cos(ph)/np.sqrt(a)[:, None, None]; vy = rad*np.sin(ph)/np.sqrt(b)[:, None, None]; Z = z[:, None, None]
    L = np.sqrt((Z*vy)**2+(Z*vx-R*v)**2+(R*vy)**2); E2 = R*R+Z*Z+v*v+vx*vx+vy*vy
    return float(((wz*K/2/np.sqrt(a*b))[:, None, None]*ws[None, :, None]*(2*np.pi/na)*F(E2, L)).sum())
