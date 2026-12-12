"""FLOAT independent test of the generalised planted-ray surplus (written from the formula, not from verify4)."""
import numpy as np
rng = np.random.default_rng(5); I4 = np.eye(4)
V4, W3 = 121/200, 763/1000; AL = (1-V4)/4; b = (1-W3)/3; K = (1+2*W3)/3
proj = lambda v: np.outer(v, v.conj())/np.vdot(v, v).real; cv = lambda *s: rng.normal(size=s)+1j*rng.normal(size=s)
err = 0
for trial in range(200):
    n = int(rng.integers(4, 13)); A = cv(4, n); e, U = np.linalg.eigh(A @ A.conj().T); W = (U/np.sqrt(e)) @ U.conj().T @ A
    p = np.linalg.norm(W, axis=0)**2/4; P = np.array([proj(W[:, i]) for i in range(n)]); C = []
    for q in P: B = (I4-q) @ cv(4, 3); C.append(B @ B.conj().T)
    C = np.array(C); C /= (p*np.trace(C, axis1=1, axis2=2).real).sum()
    s = np.trace(C, axis1=1, axis2=2).real; X = np.einsum('iab,jba->ij', P, P).real; a = np.einsum('iab,jba->ij', C, P).real
    sur = lambda M: sum(AL*s[j]*np.trace(M[j]).real-np.einsum('ab,ba->', C[j], M[j]).real for j in range(n))
    G = np.zeros(n)
    for i in range(n):
        Q = I4-P[i]; M = np.array([4*p[j]*(W3*Q @ P[j] @ Q+b*np.trace(Q @ P[j]).real*Q) for j in range(n)]); M[i] += P[i]
        G[i] = AL*s[i]+4*sum(p[j]*((AL-b)*(1-X[i, j])*s[j]+(b-K*X[i, j])*a[j, i]) for j in range(n) if j != i)
        err = max(err, abs(sur(M)-G[i]), abs(M.sum(0)-I4).max())
    Th = 4*sum(p[i]*p[j]*X[i, j]*a[j, i] for i in range(n) for j in range(n) if i != j)
    err = max(err, abs((p*G).sum()-K*(1-V4/K-Th)))
print('max error %.2e' % err, 'PASS' if err < 1e-10 else 'FAIL')
