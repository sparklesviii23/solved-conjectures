"""Float numerics. Upper cap for 'Haar reweighted by a degree<=D polynomial density' on a tuple:
   E_mu[sum_i phi(u_i)] = E_mu[sum_i phi_{<=D}(u_i)] <= max_U sum_i phi_{<=D}(u_i).
Usage: degree_caps.py hesse|m63 [Dmax] [na nth]"""
import sys, numpy as np, time, json
from scipy.optimize import minimize
from common import *

def unitary(p):
    z = p[:9].reshape(3, 3)+1j*p[9:].reshape(3, 3)
    q, _ = np.linalg.qr(z); return q

def max_basis_sum(C, D, idx, rng, starts=24, seeds=()):
    f = lambda p: -lower(C, unitary(p).T, D, idx).sum()
    best = (-np.inf, None)
    inits = [np.concatenate([U.real.ravel(), U.imag.ravel()]) for U in seeds]+[rng.normal(size=18) for _ in range(starts)]
    for p0 in inits:
        r = minimize(f, p0, method='BFGS', options={'gtol': 1e-9})
        if -r.fun > best[0]: best = (-r.fun, unitary(r.x))
    return best

def hesse_best_basis():
    # archive: phase-aligned flat vector and modulations for cyclic triple shifts of (0,1,-e^{2 pi i/9})
    rays, c, A = hesse_tuple(); rng = np.random.default_rng(0)
    g = lambda U: -(abs(U.T@rays.conj().T)**2).max(-1).sum()
    best = None
    for _ in range(40):
        r = minimize(lambda p: g(unitary(p)), rng.normal(size=18), method='BFGS')
        if best is None or r.fun < best.fun: best = r
    return unitary(best.x), -best.fun

if __name__ == '__main__':
    which = sys.argv[1]; Dmax = int(sys.argv[2]) if len(sys.argv) > 2 else 10
    na = int(sys.argv[3]) if len(sys.argv) > 3 else 40; nth = int(sys.argv[4]) if len(sys.argv) > 4 else 48
    rng = np.random.default_rng(5)
    tr = Truncator(Dmax); idx = tr.idx
    print('Berezin eigenvalue max rel deviation', tr.maxdev, flush=True)
    out = {}
    if which == 'hesse':
        rays, c, A = hesse_tuple()
        g = lambda v: (abs(v@rays.conj().T)**2).max(-1)
        Q = toeplitz(g, Dmax, na, na, nth)
        mean = np.trace(Q).real/len(Q)
        print('E max_a x_a =', mean, ' Haar hard-max threshold v =', (3*mean-1)/2)
        print('component norms^2', tr.component_norms(Q))
        Ub, mb = hesse_best_basis(); print('true max sum', mb, 'v', (mb-1)/2)
        for D2 in range(0, Dmax+1):
            C = tr.solve(Q, D2)
            m, U = max_basis_sum(C, Dmax, idx, rng, seeds=[Ub])
            pt = lower(C, haar_vectors(20000, rng), Dmax, idx).max()
            print(f'D={D2:2d}  max_U sum g_<=D = {m:.6f}  cap v_D = {(m-1)/2:.6f}   (at true-opt basis {(lower(C,Ub.T,Dmax,idx).sum()-1)/2:.6f}; sampled max g_<=D {pt:.4f})', flush=True)
            out[D2] = (m-1)/2
    else:
        rays, c, A = m63_tuple()
        vs = [0.60, 0.65, 0.70, 0.75, 0.80, 0.85, 0.90, 0.95]
        table = {}
        for v in vs:
            t = (1-v)/3
            Q = toeplitz(lambda w: phi(w, A, t), Dmax, na, na, nth)
            print(f'v={v}: Haar mean of phi = {np.trace(Q).real/len(Q):+.6f}', flush=True)
            for D2 in range(1, Dmax+1):
                C = tr.solve(Q, D2)
                m, U = max_basis_sum(C, Dmax, idx, rng, starts=12)
                table.setdefault(D2, []).append(m)
        # true max
        def true(v):
            t = (1-v)/3; best = -9
            for _ in range(30):
                r = minimize(lambda p: -phi(unitary(p).T, A, t).sum(), rng.normal(size=18), method='Nelder-Mead', options={'maxiter': 6000, 'xatol': 1e-9, 'fatol': 1e-12})
                best = max(best, -r.fun)
            return best
        print('true max_U sum phi:', [(v, round(true(v), 5)) for v in vs])
        for D2 in table:
            print(f'D={D2:2d} max_U sum phi_<=D at v={vs}:', np.round(table[D2], 5))
            out[D2] = table[D2]
    json.dump(out, open(f'degree_caps_{which}.json', 'w'))
