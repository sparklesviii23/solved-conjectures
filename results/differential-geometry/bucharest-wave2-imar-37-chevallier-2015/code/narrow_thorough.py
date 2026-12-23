import numpy as np, sys
from narrow_pyr import R
from scipy.optimize import minimize
d, s0, n = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]); rng = np.random.default_rng(int(sys.argv[4]))
vals = []
for k in range(n):
    m = rng.integers(1, d+1); u = np.zeros(d); u[:m] = np.abs(rng.normal(size=m)) + rng.uniform(0, 2)*rng.random()
    vals.append((R(u, s0), u))
vals.sort(key=lambda z: z[0])
print('raw min over', n, 'random dirs', round(vals[0][0],4), np.round(np.sort(vals[0][1]/np.linalg.norm(vals[0][1]))[::-1],3), flush=True)
best = vals[0][0]
for v, u in vals[:4]:
    r = minimize(lambda x: R(x, s0), u, method='Nelder-Mead', options={'maxiter': 400, 'xatol':1e-4, 'fatol':1e-6})
    print(' local', round(r.fun,4), np.round(np.sort(np.abs(r.x)/np.linalg.norm(r.x))[::-1],3), flush=True); best = min(best, r.fun)
print('d', d, 's0', s0, 'min R', round(best,4))
