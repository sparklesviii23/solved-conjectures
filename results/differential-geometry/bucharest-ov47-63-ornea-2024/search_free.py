# Replay: python3 -I search_free.py m starts solv seed [neg [thr]]
# neg = 1 adds the penalty 10*max(0, a + thr) (thr = 6th argument, default 0.1): pushes the solver to a <= -thr.
# Like search6.py but in real dimension m and with the exponent a as a free unknown.
# Reports the exponents a reached by unimodular (solvable if solv=1) Hermitian Lie algebras with
# invariant LCK structure (J, g standard) and rho = -a d^c theta, d^c theta normalised.
import sys, numpy as np
from scipy.optimize import least_squares
sys.path.insert(0, __file__.rsplit('/', 1)[0])
import liealg as L

m = int(sys.argv[1]) if len(sys.argv) > 1 else 4
N = int(sys.argv[2]) if len(sys.argv) > 2 else 20
solv = int(sys.argv[3]) if len(sys.argv) > 3 else 1
seed = int(sys.argv[4]) if len(sys.argv) > 4 else 0
neg = int(sys.argv[5]) if len(sys.argv) > 5 else 0
thr = float(sys.argv[6]) if len(sys.argv) > 6 else 0.1
J = L.Jmat(m); W = L.omega(m)
pairs = [(i, j) for i in range(m) for j in range(i+1, m)]
nC = len(pairs)*m

def unpack(x):
    C = np.zeros((m, m, m))
    for p, (i, j) in enumerate(pairs):
        C[i, j] = x[p*m:(p+1)*m]; C[j, i] = -x[p*m:(p+1)*m]
    return C, x[nC:nC+m], x[-1]

def resid(x):
    C, th, a = unpack(x)
    dct = L.dc_theta(C, th, J)
    r = [L.jacobi(C), L.nijenhuis(C, J), np.einsum('ijj->i', C),
         np.einsum('ijk,k->ij', C, th).ravel(), (L.d2(C, W) - L.wedge12(th, W)).ravel(),
         (L.rho(C) + a*dct).ravel(), [np.sum(dct**2) - 1.0]]
    if solv: r.append(L.killing_solv(C))
    if neg: r.append([10.0*max(0.0, a + thr)])
    return np.concatenate([np.ravel(t) for t in r])

if __name__ == '__main__':
    rng = np.random.default_rng(seed); out = []
    for s in range(N):
        x0 = rng.normal(size=nC + m + 1)
        sol = least_squares(resid, x0, xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=3000)
        res = np.linalg.norm(resid(sol.x))
        C, th, a = unpack(sol.x)
        A = L.ad(C, th)
        out.append((res, a, np.linalg.norm(A + A.T)))
    good = [o for o in out if o[0] < 1e-8]
    print('m=%d solv=%d neg=%d starts=%d converged=%d' % (m, solv, neg, N, len(good)))
    for o in sorted(good, key=lambda t: t[1]):
        print('  a = %+.6f   residual %.1e   |ad_theta + ad_theta^T| = %.2e' % (o[1], o[0], o[2]))
    print('  min a over converged:', min([o[1] for o in good]) if good else None)
