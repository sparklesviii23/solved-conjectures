# Replay: python3 -I d11_search.py m starts seed [solv]
# Random unimodular (solvable if solv=1) Hermitian Lie algebras in real dimension m with an
# invariant LCK structure (standard J, metric, omega; Lee form theta free, |theta| = 1).
# NO condition on rho. For each solution report
#   D11 = g([e0, e1], e1),  e0 = theta^#/|theta|, e1 = J e0   (part3_round2.md, Lemma R2),
#   psi(e1)/2 = tr(J ad_e1)/2     (equals a*lambda when (H_a) holds, lambda = |theta| = 1),
#   hres = residual of the best fit rho = -a d^c theta (zero iff (H_a) holds),
#   nilpotency of ad_e1 (spectral radius) and the quantisation test D11 = j/(n-j).
import sys, numpy as np
from scipy.optimize import least_squares
sys.path.insert(0, __file__.rsplit('/', 1)[0])
import liealg as L

m = int(sys.argv[1]) if len(sys.argv) > 1 else 6
N = int(sys.argv[2]) if len(sys.argv) > 2 else 20
seed = int(sys.argv[3]) if len(sys.argv) > 3 else 0
solv = int(sys.argv[4]) if len(sys.argv) > 4 else 1
n = m // 2
J = L.Jmat(m); W = L.omega(m)
pairs = [(i, j) for i in range(m) for j in range(i+1, m)]
nC = len(pairs)*m

def unpack(x):
    C = np.zeros((m, m, m))
    for p, (i, j) in enumerate(pairs):
        C[i, j] = x[p*m:(p+1)*m]; C[j, i] = -x[p*m:(p+1)*m]
    return C, x[nC:nC+m]

def resid(x):
    C, th = unpack(x)
    r = [L.jacobi(C), L.nijenhuis(C, J), np.einsum('ijj->i', C),
         np.einsum('ijk,k->ij', C, th).ravel(), (L.d2(C, W) - L.wedge12(th, W)).ravel(),
         [th @ th - 1.0]]
    if solv: r.append(L.killing_solv(C))
    return np.concatenate([np.ravel(t) for t in r])

def analyse(C, th):
    e0 = th / np.linalg.norm(th); e1 = J @ e0
    D11 = L.br(C, e0, e1) @ e1
    A1 = L.ad(C, e1)
    psi1 = np.trace(J @ A1)
    rho = L.rho(C); dct = L.dc_theta(C, th, J)
    a_fit = -np.sum(rho*dct)/np.sum(dct*dct)
    hres = np.linalg.norm(rho + a_fit*dct)
    spec = np.max(np.abs(np.linalg.eigvals(A1)))
    js = [j/(n-j) for j in range(n)]
    q = min(abs(D11 - t) for t in js)
    return D11, psi1/2, a_fit, hres, spec, q

if __name__ == '__main__':
    rng = np.random.default_rng(seed); rows = []
    for s in range(N):
        x0 = rng.normal(size=nC + m)
        sol = least_squares(resid, x0, xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=4000)
        res = np.linalg.norm(resid(sol.x))
        if res > 1e-9: continue
        C, th = unpack(sol.x)
        rows.append((s, res) + analyse(C, th))
    print('m=%d solv=%d starts=%d converged=%d' % (m, solv, N, len(rows)))
    for r in rows:
        print('  start %2d res %.1e  D11 %+.6f  psi(e1)/2 %+.6f  a_fit %+.5f  Ha-res %.1e  spec(ad_e1) %.1e  dist(D11, j/(n-j)) %.1e' % r)
    if rows:
        print('  min D11:', min(r[2] for r in rows))
        print('  min psi(e1)/2:', min(r[3] for r in rows))
