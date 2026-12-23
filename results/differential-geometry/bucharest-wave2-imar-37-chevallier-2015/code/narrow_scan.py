import numpy as np, sys
from narrow_pyr import R
from scipy.optimize import minimize
d = int(sys.argv[1]); rng = np.random.default_rng(0)
for s0 in [float(x) for x in sys.argv[2].split(',')]:
    cands = [np.eye(d)[0]] + [np.r_[np.ones(k), np.zeros(d-k)] for k in range(2, d+1)]
    cands += [np.abs(rng.normal(size=d))*(rng.random(d) < rng.uniform(.2,1)) + 1e-9 for _ in range(40)]
    vals = sorted([(R(u, s0), i) for i, u in enumerate(cands)])
    best = vals[0][0]; ub = cands[vals[0][1]]
    # local refinement from 3 worst
    for v, i in vals[:3]:
        r = minimize(lambda x: R(x, s0), cands[i], method='Nelder-Mead', options={'maxiter': 300, 'xatol':1e-4, 'fatol':1e-5})
        if r.fun < best: best, ub = r.fun, np.abs(r.x)/np.linalg.norm(r.x)
    print(d, s0, 'min R', round(best,4), 'at', np.round(np.sort(ub)[::-1],3), flush=True)
