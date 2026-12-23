"""f2 = a(L) * step for several a(L): fit f1 = polynomial in (2E, L^2) on the same region; residual and minimum."""
import numpy as np
from numpy.polynomial.legendre import leggauss
from twin import *
def nodes1(R, v, c, nz=44, nr=16, na=32):
    m = 1-R*R-v*v-c*R*R*v*v; B = c*m-1+c*c*R*R*v*v; zm = np.sqrt((B+np.sqrt(B*B+4*c*m))/(2*c)); th, wt = leggauss(nz); z = zm*np.sin(np.pi/2*th); wz = wt*np.pi/2*zm*np.cos(np.pi/2*th)
    a = 1+c*z*z; b = 1+c*(z*z+R*R); x0 = c*z*R*v/a; K = np.maximum(1-R*R-z*z-v*v-c*R*R*v*v+a*x0**2, 0); s, ws = leggauss(nr); s = (s+1)/2; ws = ws/2; ph = 2*np.pi*(np.arange(na)+.5)/na; rad = np.sqrt(K[:, None, None]*s[None, :, None])
    vx = x0[:, None, None]+rad*np.cos(ph)/np.sqrt(a)[:, None, None]; vy = rad*np.sin(ph)/np.sqrt(b)[:, None, None]; Z = z[:, None, None]; L2 = (Z*vy)**2+(Z*vx-R*v)**2+(R*vy)**2; w = (wz*K/2/np.sqrt(a*b))[:, None, None]*ws[None, :, None]*(2*np.pi/na)
    return (R*R+Z*Z+v*v+vx*vx+vy*vy).ravel(), L2.ravel(), np.broadcast_to(w, L2.shape).ravel()
def P2a(R, v, c, a, nz=44, nr=16, na=32):
    zm = np.sqrt(W2(v*v, c)-R*R); th, wt = leggauss(nz); z = zm*np.sin(np.pi/2*th); wz = wt*np.pi/2*zm*np.cos(np.pi/2*th); K = np.maximum(W2(R*R+z*z, c)-v*v, 0); s, ws = leggauss(nr); s = (s+1)/2; ws = ws/2; ph = 2*np.pi*(np.arange(na)+.5)/na; rad = np.sqrt(K[:, None, None]*s[None, :, None]); vx, vy = rad*np.cos(ph), rad*np.sin(ph); Z = z[:, None, None]
    L2 = (Z*vy)**2+(Z*vx-R*v)**2+(R*vy)**2; return ((wz*K/2)[:, None, None]*ws[None, :, None]*(2*np.pi/na)*a(L2)).sum()
for c in (1., 2.):
    g = np.sin(np.pi/2*(np.arange(14)+.5)/14); pts = [(R, v) for R in g for v in g*np.sqrt(W2(R*R, c))]; Lc = Lmax(c); T = np.polynomial.chebyshev.chebval; N = [nodes1(R, v, c) for R, v in pts]
    fam = {'1': lambda q: 1+0*q, 'L^2': lambda q: q/Lc**2, 'L^4': lambda q: (q/Lc**2)**2, '1-L^2/Lmax^2': lambda q: 1-q/Lc**2, 'exp(-3L^2/Lmax^2)': lambda q: np.exp(-3*q/Lc**2), 'exp(+2L^2/Lmax^2)': lambda q: np.exp(2*q/Lc**2)}
    for d in (6, 9):
        ij = [(i, j) for i in range(d+1) for j in range(d+1-i)]; I = np.eye(d+1); bas = lambda E2, L2: np.stack([T(2*E2-1, I[i])*T(2*L2/Lc**2-1, I[j]) for i, j in ij], -1); A = np.array([(w[:, None]*bas(e, l)).sum(0) for e, l, w in N]); l = Lc*np.linspace(0, 1, 50)[:, None]; E2 = 2*l+(1-c*l*l-2*l)*np.linspace(0, 1, 50)[None, :]; G = bas(E2, np.broadcast_to(l*l, E2.shape))
        for nm, a in fam.items(): b = np.array([P2a(R, v, c, a) for R, v in pts]); n0 = np.array([P2(R, v, c) for R, v in pts]); x = np.linalg.lstsq(A/n0[:, None], b/n0, rcond=1e-13)[0]; h = G@x; print('c=%g deg %d a(L)=%-18s max residual (relative to a=1) %.1e   min f1 %.4f max f1 %.4f' % (c, d, nm, abs((A@x-b)/n0).max(), h.min(), h.max()))
