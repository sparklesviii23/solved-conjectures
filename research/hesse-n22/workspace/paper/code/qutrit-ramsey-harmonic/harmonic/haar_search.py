"""Float numerics. Haar hard-max threshold v_Haar(tuple) = sup{v : int phi_v >= 0}: values on fixtures and a crude
adversarial search over small tight frames with arbitrary complementary PSD costs. Usage: haar_search.py"""
import numpy as np
from scipy.optimize import minimize, brentq
from common import *

rng = np.random.default_rng(7)
X = haar_vectors(400000, rng)

def haar_threshold(A, X=X):
    s = np.trace(A, axis1=1, axis2=2).real
    q = np.einsum('ni,aij,nj->na', X.conj(), A, X).real
    f = lambda v: ((1-v)/3*s-q).max(-1).mean()
    if f(1.0) >= 0: return 1.0
    if f(0.0) <= 0: return 0.0
    return brentq(f, 0, 1, xtol=1e-7)

def build(p, n):
    Z = (p[:3*n]+1j*p[3*n:6*n]).reshape(n, 3)
    V, _ = np.linalg.qr(Z)                      # rows: sqrt(c_a) psi_a
    c = (abs(V)**2).sum(1); rays = V.conj()/np.sqrt(c)[:, None]   # sum c P = I
    B = (p[6*n:10*n]+1j*p[10*n:14*n]).reshape(n, 2, 2)
    A = []
    for r, b in zip(rays, B):
        Qc = np.linalg.qr(np.column_stack([r, np.eye(3)]))[0][:, 1:3]
        A.append(Qc@(b@b.conj().T)@Qc.conj().T)
    return rays, c, np.array(A)

if __name__ == '__main__':
    big = haar_vectors(4000000, np.random.default_rng(99))
    for name, tup in (('Hesse isotropic', hesse_tuple()), ('m=63/100 tuple', m63_tuple())):
        rays, c, A = tup
        print(name, 'Haar hard-max threshold', haar_threshold(A, big))
    r, c, A = hesse_tuple(); mx = (abs(big@r.conj().T)**2).max(-1)
    print('Hesse E max_a x_a =', mx.mean(), '+-', mx.std()/2000, ' (proved bound 7/9)')
    E = np.eye(3)
    A = np.array([np.outer(E[(a+1) % 3], E[(a+1) % 3]) for a in range(3)])
    print('basis frame, cyclic rank-one costs: threshold', haar_threshold(A, big), '(exact 2/3)')
    Xs = X[:20000]
    for n in (3, 4, 6):
        best = (2, None)
        for trial in range(4):
            p0 = rng.normal(size=14*n)
            r = minimize(lambda p: haar_threshold(build(p, n)[2], Xs), p0, method='Powell', options={'maxfev': 2000, 'xtol': 1e-4, 'ftol': 1e-6})
            if r.fun < best[0]: best = (r.fun, r.x)
        rays, c, A = build(best[1], n); check_tuple(rays, c, A)
        s = np.trace(A, axis1=1, axis2=2).real
        print(f'n={n}: lowest Haar hard-max threshold found {haar_threshold(A, big):.4f}; c={np.round(c,3)}, s/max={np.round(s/s.max(),3)}, cost eigen-ratio={np.round([np.linalg.eigvalsh(a)[1]/np.linalg.eigvalsh(a)[2] for a in A],3)}', flush=True)
