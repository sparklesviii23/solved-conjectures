# Replay: python3 -I check_identity.py
# Numerical check of the trace identity (Lemma 3.3 of answer.md) on random unimodular Lie algebras
# with integrable J and invariant LCK structure (standard J, metric, theta = e^0, lambda = 1):
#   2|A^-|^2 = D11 (psi(e1) - D11) + psi(v) - 2|v|^2,   psi(X) = tr(J ad_X)
# and of the key identity 2|v|^2 + 2|S^+|^2 = D11 (n - D11) (n = complex dimension).
import numpy as np
from scipy.optimize import least_squares
def run(m, seed, starts=10):
    n = m//2
    J = np.zeros((m, m))
    for k in range(n): J[2*k+1, 2*k] = 1; J[2*k, 2*k+1] = -1   # J e_{2k} = e_{2k+1}
    W = np.zeros((m, m))
    for k in range(n): W[2*k, 2*k+1] = 1; W[2*k+1, 2*k] = -1    # omega(e_i,e_j)
    th = np.zeros(m); th[0] = 1.0
    pairs = [(i, j) for i in range(m) for j in range(i+1, m)]
    def unpack(x):
        C = np.zeros((m, m, m))
        for p, (i, j) in enumerate(pairs):
            C[i, j] = x[p*m:(p+1)*m]; C[j, i] = -x[p*m:(p+1)*m]
        return C
    E = np.eye(m)
    def resid(x):
        C = unpack(x)
        # Jacobi: [e_i,[e_j,e_k]] + cyclic, vectorised
        T1 = np.einsum('jkl,ilm->ijkm', C, C)
        jac = T1 + T1.transpose(1, 2, 0, 3) + T1.transpose(2, 0, 1, 3)
        # Nijenhuis N(e_i,e_j) = [Je_i,Je_j] - J[Je_i,e_j] - J[e_i,Je_j] - [e_i,e_j]
        CJJ = np.einsum('ai,bj,abk->ijk', J, J, C)
        CJ1 = np.einsum('ai,ajk->ijk', J, C); CJ2 = np.einsum('bj,ibk->ijk', J, C)
        nij = CJJ - np.einsum('lk,ijk->ijl', J, CJ1 + CJ2) - C
        T = -np.einsum('ijk,kl->ijl', C, W)
        dW = T - T.transpose(0, 2, 1) + T.transpose(2, 0, 1)
        tw = np.einsum('i,jk->ijk', th, W) - np.einsum('j,ik->ijk', th, W) + np.einsum('k,ij->ijk', th, W)
        return np.concatenate([jac.ravel(), nij.ravel(), np.einsum('ijj->i', C), C[:, :, 0].ravel(), (dW - tw).ravel()])
    rng = np.random.default_rng(seed); out = []
    for s in range(starts):
        sol = least_squares(resid, rng.normal(size=len(pairs)*m), xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=3000)
        if np.linalg.norm(resid(sol.x)) > 1e-9: continue
        C = unpack(sol.x)
        ad = lambda X: np.einsum('i,ijk->kj', X, C)
        psi = lambda X: np.trace(J@ad(X))
        D11 = C[0, 1, 1]; v = np.zeros(m); v[2:] = C[0, 1, 2:]
        A = ad(E[0])[2:, 2:]; J0 = J[2:, 2:]
        Am = 0.5*(A + J0@A@J0); Ap = 0.5*(A - J0@A@J0); Sp = 0.5*(Ap + Ap.T)
        lhs = 2*np.sum(Am**2); rhs = D11*(psi(E[1]) - D11) + psi(v) - 2*v@v
        key = 2*v@v + 2*np.sum(Sp**2) - D11*(n - D11)
        out.append((lhs - rhs, key, D11, v@v, np.sum(Am**2), np.max(np.abs([psi(E[i]) for i in range(m)]))))
    return out
for m in (4, 6):
    res = run(m, 1)
    print('m=%d converged=%d' % (m, len(res)))
    for r in res:
        print('  identity err %.1e  key err %.1e  D11 %+.3f |v|^2 %.3f |A-|^2 %.3f max|psi| %.3f' % r)
