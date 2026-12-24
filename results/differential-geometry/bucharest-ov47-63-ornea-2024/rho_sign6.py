# Replay: python3 -I rho_sign6.py m starts seed
# Random unimodular SOLVABLE Lie algebras in real dimension m with integrable standard J (no LCK
# condition): solve Jacobi + Nijenhuis + unimodular + Cartan solvability from random starts, then
# print the eigenvalues of rho(., J.) for the invariant volume form (Chern-Ricci of the standard
# invariant metric). Lemma N needs rho <= 0. Brackets are normalised (|C| = 1).
import sys, numpy as np
from scipy.optimize import least_squares
sys.path.insert(0, __file__.rsplit('/', 1)[0])
import liealg as L
m = int(sys.argv[1]) if len(sys.argv) > 1 else 6
N = int(sys.argv[2]) if len(sys.argv) > 2 else 20
seed = int(sys.argv[3]) if len(sys.argv) > 3 else 0
J = L.Jmat(m); pairs = [(i, j) for i in range(m) for j in range(i+1, m)]
def unpack(x):
    C = np.zeros((m, m, m))
    for p, (i, j) in enumerate(pairs):
        C[i, j] = x[p*m:(p+1)*m]; C[j, i] = -x[p*m:(p+1)*m]
    return C
def resid(x):
    C = unpack(x)
    return np.concatenate([L.jacobi(C), L.nijenhuis(C, J), np.einsum('ijj->i', C),
                           L.killing_solv(C), [np.sum(x**2) - 1.0]])
rng = np.random.default_rng(seed); worst = -np.inf; cnt = 0
for s in range(N):
    sol = least_squares(resid, rng.normal(size=len(pairs)*m), xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=3000)
    if np.linalg.norm(resid(sol.x)) > 1e-9: continue
    C = unpack(sol.x); r = L.rho(C)
    H = np.array([[r[i] @ (J @ np.eye(m)[j]) for j in range(m)] for i in range(m)]); H = (H + H.T)/2
    ev = np.linalg.eigvalsh(H); cnt += 1; worst = max(worst, ev.max())
    print('max eig %+.3e  min eig %+.3e  tr %+.3e' % (ev.max(), ev.min(), ev.sum()))
print('converged %d of %d; largest eigenvalue of rho(.,J.) seen: %.3e' % (cnt, N, worst))
