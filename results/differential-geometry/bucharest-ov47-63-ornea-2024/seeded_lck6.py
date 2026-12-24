# Replay: python3 -I seeded_lck6.py
# The solvable algebras of rho_pos6.py (positive eigenvalue of rho, start 29 of seed 1) are used
# as seeds for the LCK + (H_a) search with the penalty a <= -0.1 (search_free.py residual, neg=1).
import sys, numpy as np
from scipy.optimize import least_squares
sys.path.insert(0, __file__.rsplit('/', 1)[0])
sys.argv = [sys.argv[0], '6', '0', '1']
import rho_sign6 as R
sys.argv = [sys.argv[0], '6', '0', '1', '0', '1']
import search_free as S
import liealg as L
m = 6; E = np.eye(m); J = R.J
rng = np.random.default_rng(1); seeds = []
for s in range(30):
    x0 = rng.normal(size=len(R.pairs)*m)
    if s not in (2, 26, 29): continue
    sol = least_squares(R.resid, x0, xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=3000)
    seeds.append((s, sol.x))
rng2 = np.random.default_rng(11); best = []
for s, xc in seeds:
    for k in range(8):
        scale = rng2.uniform(1, 20)
        x0 = np.concatenate([xc*scale + 0.05*rng2.normal(size=xc.size), rng2.normal(size=m), [-0.2]])
        sol = least_squares(S.resid, x0, xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=3000)
        res = np.linalg.norm(S.resid(sol.x)); C, th, a = S.unpack(sol.x)
        best.append((res, a, s))
        print('seed alg %d try %d: residual %.2e  a = %+.4f' % (s, k, res, a))
print('converged (res<1e-8):', sum(1 for b in best if b[0] < 1e-8), 'of', len(best))
