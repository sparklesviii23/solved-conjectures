# Replay: python3 -I rho_pos6.py
# Re-runs rho_sign6.py (m=6, 30 starts, seed 1), keeps the solutions where rho(., J.) has a positive
# eigenvalue, polishes them, and prints structure data, to decide whether Conjecture S' fails.
import sys, numpy as np
from scipy.optimize import least_squares
sys.path.insert(0, __file__.rsplit('/', 1)[0])
sys.argv = [sys.argv[0], '6', '0', '1']
import rho_sign6 as R
import liealg as L
m = 6; J = R.J; E = np.eye(m)
rng = np.random.default_rng(1)
keep = []
for s in range(30):
    x0 = rng.normal(size=len(R.pairs)*m)
    sol = least_squares(R.resid, x0, xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=3000)
    if np.linalg.norm(R.resid(sol.x)) > 1e-9: continue
    C = R.unpack(sol.x); r = L.rho(C)
    H = np.array([[r[i] @ (J @ E[j]) for j in range(m)] for i in range(m)]); H = (H + H.T)/2
    ev = np.linalg.eigvalsh(H)
    if ev.max() > 1e-6: keep.append((s, sol.x, ev))
for s, x, ev in keep:
    C = R.unpack(x)
    print('start', s, 'rho eig', np.array2string(ev, precision=6))
    print('  residuals: Jacobi %.1e  Nijenhuis %.1e  unimod %.1e  solv %.1e' % (
        np.linalg.norm(L.jacobi(C)), np.linalg.norm(L.nijenhuis(C, J)),
        np.linalg.norm(np.einsum('ijj->i', C)), np.linalg.norm(L.killing_solv(C))))
    # derived series dimensions
    def span_rank(vs):
        return np.linalg.matrix_rank(np.array(vs), tol=1e-7) if len(vs) else 0
    D1 = [C[i, j] for i in range(m) for j in range(m)]
    print('  dim [g,g] =', span_rank(D1), '  |C| =', np.linalg.norm(x))
    # eigenvalues of ad for random element
    Y = rng.normal(size=m); print('  eig ad_Y:', np.round(np.linalg.eigvals(L.ad(C, Y)), 4))
    # Killing form eigenvalues
    A = [L.ad(C, E[i]) for i in range(m)]
    B = np.array([[np.trace(A[i] @ A[j]) for j in range(m)] for i in range(m)])
    print('  Killing form eig:', np.round(np.linalg.eigvalsh(B), 5))
