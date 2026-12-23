# Perturbative (first-order in eps, alpha->1/2) LP test for symmetric bodies of revolution in R^d.
# rho_K = rho_L (1 - eps psi), psi>=0. Need R[rho^{d-1}((d-1)psi - d c)] > 0 for all theta, c = <psi>_{rho^d}.
import numpy as np, sys
from scipy.optimize import linprog
from numpy.polynomial.legendre import leggauss
def build(rhoL, d, nphi=200, nth=200, nt=400):
    phi = np.linspace(0, np.pi/2, nphi)
    th = np.linspace(0, np.pi/2, nth)
    t, w = leggauss(nt); w = w*(1-t**2)**((d-4)/2)
    M = np.zeros((nth, nphi)); base = np.zeros(nth)
    for i, a in enumerate(th):
        p = np.arccos(np.clip(np.sin(a)*t, -1, 1)); p = np.minimum(p, np.pi-p)
        r = rhoL(p)**(d-1)
        # linear interpolation weights
        x = p/(np.pi/2)*(nphi-1); j = np.minimum(np.floor(x).astype(int), nphi-2); fr = x-j
        np.add.at(M[i], j, w*r*(1-fr)); np.add.at(M[i], j+1, w*r*fr)
        base[i] = np.sum(w*r)
    # sphere weights for <.>_{rho^d}: sin^{d-2} phi dphi, trapezoid on grid (for linear interp psi)
    sw = np.sin(phi)**(d-2)*rhoL(phi)**d; tw = np.full(nphi, np.pi/2/(nphi-1)); tw[[0,-1]] /= 2
    # use fine quadrature for exactness of c functional
    pf = np.linspace(0, np.pi/2, 20001); wf = np.sin(pf)**(d-2)*rhoL(pf)**d
    x = pf/(np.pi/2)*(nphi-1); j = np.minimum(np.floor(x).astype(int), nphi-2); fr = x-j
    cvec = np.zeros(nphi); np.add.at(cvec, j, wf*(1-fr)); np.add.at(cvec, j+1, wf*fr)
    cvec /= wf.sum()
    return phi, th, M, base, cvec
def lp(rhoL, d, **kw):
    phi, th, M, base, cvec = build(rhoL, d, **kw)
    n = len(phi)
    # constraint: (d-1) M psi - d (cvec.psi) base >= s base   ->  -( (d-1)M - d base cvec^T ) psi + s base <= 0
    A = (d-1)*M - d*np.outer(base, cvec)
    Aub = np.c_[-A/base[:,None], np.ones(len(th))]
    res = linprog(np.r_[np.zeros(n), -1], A_ub=Aub, b_ub=np.zeros(len(th)), bounds=[(0,1)]*n+[(None,None)], method='highs')
    return -res.fun, res.x[:n], phi
if __name__ == '__main__':
    for d in [3,4,5,6,7,8,10,12]:
        out = []
        for a in [0.3, 0.6, 1.0, 1.5, 3.0]:
            cyl = lambda p, a=a: np.minimum(1/np.maximum(np.cos(p),1e-300), a/np.maximum(np.sin(p),1e-300))
            s, psi, phi = lp(cyl, d)
            out.append(round(s,5))
        print('cyl d', d, out)
