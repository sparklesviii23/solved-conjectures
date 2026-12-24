# Replay: OMP_NUM_THREADS=1 python3 -I r4_lie.py m starts solv seed [delta]
# Round 4, Lie-algebra necessary condition of Theorem R3.2 (no LCK condition on the algebra):
#   (C1) rho = d^c vartheta for a closed invariant 1-form vartheta   (Theorem R3.2(a), vartheta = w theta_inv)
#   (C2) tr_h rho >= delta > 0 for the invariant metric h              (deg_h K < 0, Theorem R3.2(d))
# J and h standard, brackets free (every invariant Hermitian structure is of this form after a change of basis).
# Hopf calibration (liealg.py): on R + su(2), rho = d^c theta and tr rho > 0, so (C2) is the Hopf sign.
import sys, numpy as np
from scipy.optimize import least_squares
sys.path.insert(0, __file__.rsplit('/', 1)[0])
import liealg as L

m = int(sys.argv[1]) if len(sys.argv) > 1 else 6
N = int(sys.argv[2]) if len(sys.argv) > 2 else 20
solv = int(sys.argv[3]) if len(sys.argv) > 3 else 1
seed = int(sys.argv[4]) if len(sys.argv) > 4 else 0
delta = float(sys.argv[5]) if len(sys.argv) > 5 else 0.05
J = L.Jmat(m)
pairs = [(i, j) for i in range(m) for j in range(i+1, m)]
nC = len(pairs)*m

def trace_h(b):          # sum_k b(e_{2k}, J e_{2k}),  J e_{2k} = e_{2k+1}
    return sum(b[2*k, 2*k+1] for k in range(m//2))

def unpack(x):
    C = np.zeros((m, m, m))
    for p, (i, j) in enumerate(pairs):
        C[i, j] = x[p*m:(p+1)*m]; C[j, i] = -x[p*m:(p+1)*m]
    return C, x[nC:nC+m]

def resid(x):
    C, vt = unpack(x)
    r = [L.jacobi(C), L.nijenhuis(C, J), np.einsum('ijj->i', C),
         np.einsum('ijk,k->ij', C, vt).ravel(),            # d vartheta = 0
         (L.rho(C) - L.dc_theta(C, vt, J)).ravel(),        # (C1)
         [np.sum(x[:nC]**2) - 1.0],
         [10.0*max(0.0, delta - trace_h(L.rho(C)))]]       # (C2)
    if solv: r.append(L.killing_solv(C))
    return np.concatenate([np.ravel(t) for t in r])

if __name__ == '__main__':
    C = L.hopf_surface(); th = np.array([1.0, 0, 0, 0])
    print('Hopf check: tr rho = %+.4f (positive = Hopf sign, deg K < 0)' % (sum(L.rho(C)[2*k, 2*k+1] for k in range(2))))
    rng = np.random.default_rng(seed); good = []
    for s in range(N):
        sol = least_squares(resid, rng.normal(size=nC + m), xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=4000)
        res = np.linalg.norm(resid(sol.x))
        C, vt = unpack(sol.x)
        if res < 1e-8:
            good.append((res, trace_h(L.rho(C)), np.linalg.norm(L.rho(C)), C, vt))
    print('m=%d solv=%d delta=%g starts=%d converged=%d' % (m, solv, delta, N, len(good)))
    for g in good:
        print('  residual %.1e  tr rho %+.4f  |rho| %.4f' % g[:3])
    if good:
        np.save('r4_lie_sol_m%d_s%d.npy' % (m, solv), np.array([np.concatenate([g[3].ravel(), g[4]]) for g in good]))
