# sanity: BP-type LP (no containment): find q (g=rho^{d-1} q) with R g >= s R rho^{d-1}, <q>_{rho^d} = -1, |q|<=Q
import numpy as np
from scipy.optimize import linprog
from lp1 import build
def bp(rhoL, d, Q=10, **kw):
    phi, th, M, base, cvec = build(rhoL, d, **kw)
    n = len(phi)
    Aub = np.c_[-M/base[:,None], np.ones(len(th))]
    res = linprog(np.r_[np.zeros(n), -1], A_ub=Aub, b_ub=np.zeros(len(th)), A_eq=np.r_[cvec,0][None], b_eq=[-1],
                  bounds=[(-Q,Q)]*n+[(None,None)], method='highs')
    return -res.fun, res.x[:n], phi
for d in [3,4,5,6,8]:
    for a in [0.5,1.0,2.0]:
        cyl = lambda p, a=a: np.minimum(1/np.maximum(np.cos(p),1e-300), a/np.maximum(np.sin(p),1e-300))
        s, q, phi = bp(cyl, d, nphi=400, nth=400, nt=800)
        print(d, a, round(s,5), 'min q', q.min().round(2))
