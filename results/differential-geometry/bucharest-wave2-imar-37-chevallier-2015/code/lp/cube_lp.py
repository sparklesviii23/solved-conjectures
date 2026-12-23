# Perturbative containment-Busemann-Petty test for the unit cube Q=[-1/2,1/2]^d.
# Find B_d-invariant q>=0 on S^{d-1} with  R(q)(u) > A_Q(u) * int_S rho_Q q   for all u   (|Q|=1).
# tau>0  => L = K + eps*h (h = q rho^{2-d}) gives A_L/|L| > A_K/|K| for all u  => Conjecture 8.1 fails near alpha=1/2.
import numpy as np, sys
from scipy.optimize import linprog
from scipy import integrate, special
from scipy.spatial import cKDTree
rng = np.random.default_rng(1)
d = int(sys.argv[1]); NC = int(sys.argv[2]) if len(sys.argv) > 2 else 400; NU = int(sys.argv[3]) if len(sys.argv) > 3 else 600
MC = int(sys.argv[4]) if len(sys.argv) > 4 else 20000
fold = lambda X: -np.sort(-np.abs(X), axis=1)
def sph(n):
    X = rng.standard_normal((n, d)); return X/np.linalg.norm(X, axis=1, keepdims=True)
def A_cube(u, h=2e-4):
    # density at 0 of sum u_i U_i, U_i ~ U[-1/2,1/2]: repeated box convolution on a grid
    u = np.sort(np.abs(u))[::-1]; L = u.sum()/2 + 4*h
    x = np.arange(-L, L+h/2, h); f = np.zeros_like(x); f[np.argmin(np.abs(x))] = 1/h
    for a in u:
        if a < h: continue
        k = int(round(a/h)); a_eff = k*h
        c = np.concatenate([[0], np.cumsum(f)*h])
        n = len(f); i = np.arange(n)
        lo = np.clip(i - k//2, 0, n); hi = np.clip(i - k//2 + k, 0, n)
        f = (c[hi] - c[lo])/a_eff
    return f[np.argmin(np.abs(x))]
centers = fold(sph(NC))
# add special directions as centers
spec = []
for k in range(1, d+1):
    v = np.zeros(d); v[:k] = 1/np.sqrt(k); spec.append(v)
centers = np.vstack([centers, spec]); tree = cKDTree(centers); NCt = len(centers)
# weights w_c = |S^{d-1}| E[rho 1_c]
S1 = 2*np.pi**(d/2)/special.gamma(d/2); S2 = 2*np.pi**((d-1)/2)/special.gamma((d-1)/2)
Th = sph(400000); rho = 1/(2*np.abs(Th).max(1)); cell = tree.query(fold(Th))[1]
w = S1*np.bincount(cell, weights=rho, minlength=NCt)/len(Th)
U = np.vstack([fold(sph(NU)), spec])
P = np.zeros((len(U), NCt)); Avals = np.zeros(len(U))
for j, u in enumerate(U):
    X = rng.standard_normal((MC, d)); X -= np.outer(X@u, u); X /= np.linalg.norm(X, axis=1, keepdims=True)
    P[j] = np.bincount(tree.query(fold(X))[1], minlength=NCt)/MC
    Avals[j] = A_cube(u)
print('A range', Avals.min(), Avals.max())
# LP: max tau  s.t.  S2*(P q)_j - A_j >= tau,  w.q = 1, q>=0
n = NCt
c = np.r_[np.zeros(n), -1.0]
A_ub = np.c_[-S2*P, np.ones(len(U))]; b_ub = -Avals
r = linprog(c, A_ub=A_ub, b_ub=b_ub, A_eq=np.r_[w, 0][None], b_eq=[1], bounds=[(0, None)]*n+[(None, None)], method='highs')
q = r.x[:n]; tau = r.x[-1]
print(f'd={d} tau={tau:.4f}  (q==const gives {S2*(P@np.ones(n)).min()/w.sum() - Avals.max():.4f} approx)')
top = np.argsort(-q*w)[:8]
for i in top: print(np.round(centers[i], 3), round(q[i]*w[i], 4))
np.save(f'cube_q_d{d}.npy', np.c_[centers, q])
