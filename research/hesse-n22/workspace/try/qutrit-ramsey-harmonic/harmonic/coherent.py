"""Float numerics (Metropolis MCMC). Coherent weights w_m(U) = prod_i |<u_i,b_i>|^{2m} (flag degree 3m, a sum-of-squares
polynomial density) centred on a best basis b; value of the hard-max score. Usage: coherent.py hesse|m63"""
import sys, numpy as np
from common import *
from degree_caps import hesse_best_basis, unitary
from scipy.optimize import minimize
from scipy.linalg import expm

def chain(score, B, m, rng, nch=4000, steps=600, burn=200):
    U = np.repeat(B[None], nch, 0)
    lw = lambda U: 2*m*np.log(np.abs(np.einsum('ji,nji->ni', B.conj(), U))+1e-300).sum(-1)
    cur = lw(U); eps = 0.5/np.sqrt(m); acc = []; vals = []
    for s in range(steps):
        H = rng.normal(size=(nch, 3, 3))+1j*rng.normal(size=(nch, 3, 3)); H = (H+np.conj(np.swapaxes(H, 1, 2)))/2
        ev, V = np.linalg.eigh(H)
        R = np.einsum('nij,nj,nkj->nik', V, np.exp(1j*eps*ev), V.conj())
        U2 = R@U; new = lw(U2); ok = np.log(rng.random(nch)) < new-cur
        U[ok] = U2[ok]; cur[ok] = new[ok]
        if s >= burn: vals.append(score(U).mean())
    return np.mean(vals), np.std(vals)/np.sqrt(len(vals))*5

if __name__ == '__main__':
    rng = np.random.default_rng(3)
    which = sys.argv[1]
    if which == 'hesse':
        rays, c, A = hesse_tuple(); B, mb = hesse_best_basis()
        score = lambda U: (abs(np.einsum('nji,aj->nia', U, rays.conj()))**2).max(-1).sum(-1)
        for m in (1, 2, 4, 8, 12, 16, 20, 24, 32, 48, 64, 96):
            val, err = chain(score, B, m, rng)
            print(f'm={m:3d} flag degree {3*m:3d}: threshold v = {(val-1)/2:.4f} (+- ~{err/2:.4f})', flush=True)
    else:
        rays, c, A = m63_tuple(); v = 0.75; t = (1-v)/3; best = None
        for _ in range(40):
            r = minimize(lambda p: -phi(unitary(p).T, A, t).sum(), rng.normal(size=18), method='Nelder-Mead', options={'maxiter': 8000, 'xatol': 1e-10, 'fatol': 1e-13})
            if best is None or r.fun < best.fun: best = r
        B = unitary(best.x); print('max_U sum phi at v=3/4:', -best.fun)
        score = lambda U: phi(np.swapaxes(U, 1, 2), A, t).sum(-1)
        for m in (1, 2, 4, 8, 16, 32, 64):
            val, err = chain(score, B, m, rng)
            print(f'm={m:3d} flag degree {3*m:3d}: E sum phi at v=3/4 = {val:+.4f} (+- ~{err:.4f})', flush=True)
