# Numeric exterior calculus on a Lie algebra g with structure constants C[i,j,k]: [e_i,e_j] = sum_k C[i,j,k] e_k.
# 1-forms: vectors (length n). 2-forms: antisymmetric n x n matrices A with A[i,j] = w(e_i,e_j).
# d of 1-form a: (da)(X,Y) = -a([X,Y]).  d of 2-form w: (dw)(X,Y,Z) = -w([X,Y],Z) + w([X,Z],Y) - w([Y,Z],X).
# J: matrix acting on vectors (columns). 1-form J-action: (Ja)(X) = -a(JX) (so Ja = -J^T a).
import numpy as np, itertools
from scipy.optimize import minimize

def bracket(C, x, y):
    return np.einsum('i,j,ijk->k', x, y, C)

def d1(C, a):
    return -np.einsum('ijk,k->ij', C, a)

def wedge11(a, b):
    return np.outer(a, b) - np.outer(b, a)

def d2(C, w):
    n = w.shape[0]
    # (dw)_{ijk} = -w([e_i,e_j],e_k) + w([e_i,e_k],e_j) - w([e_j,e_k],e_i)
    Wb = np.einsum('ijl,lk->ijk', C, w)  # w([e_i,e_j], e_k)
    return -Wb + Wb.transpose(0, 2, 1) - Wb.transpose(1, 2, 0)

def wedge12(a, w):
    # (a^w)(X,Y,Z) = a(X)w(Y,Z) - a(Y)w(X,Z) + a(Z)w(X,Y)
    return (np.einsum('i,jk->ijk', a, w) - np.einsum('j,ik->ijk', a, w) + np.einsum('k,ij->ijk', a, w))

def jacobi_ok(C):
    n = C.shape[0]
    E = np.eye(n)
    for i, j, k in itertools.combinations(range(n), 3):
        x, y, z = E[i], E[j], E[k]
        s = bracket(C, bracket(C, x, y), z) + bracket(C, bracket(C, y, z), x) + bracket(C, bracket(C, z, x), y)
        if np.abs(s).max() > 1e-9:
            return False
    return True

def nijenhuis_ok(C, J):
    n = C.shape[0]
    E = np.eye(n)
    for i, j in itertools.combinations(range(n), 2):
        X, Y = E[i], E[j]
        N = bracket(C, J @ X, J @ Y) - J @ bracket(C, J @ X, Y) - J @ bracket(C, X, J @ Y) - bracket(C, X, Y)
        if np.abs(N).max() > 1e-9:
            return False
    return True

def is11(w, J):
    return np.abs(J.T @ w @ J - w).max() < 1e-9

def metric(w, J):
    # g(X,Y) = w(X, JY)
    g = w @ J
    return 0.5 * (g + g.T), np.abs(g - g.T).max()

def closed_1forms(C):
    n = C.shape[0]
    M = np.stack([d1(C, np.eye(n)[i]).ravel() for i in range(n)], axis=1)
    u, s, vt = np.linalg.svd(M)
    r = (s > 1e-9).sum()
    return vt[r:].T  # columns span closed 1-forms

def Jform(J, a):
    return -J.T @ a

def dtheta1(C, th, a):
    return d1(C, a) - wedge11(th, a)

def Q(C, J, th):
    # d_theta d^c_theta 1 = d_theta(-I theta), I theta = Jform
    return dtheta1(C, th, -Jform(J, th))

def best_exact(C, J, th, restarts=20, seed=0):
    """max over eta (|eta|=1) of lambda_min of metric of d_theta eta, subject to (1,1)."""
    n = C.shape[0]
    E = np.eye(n)
    # linear map eta -> d_theta eta ; constraint: (2,0)+(0,2) part zero: w - J^T w J = 0
    cols = [dtheta1(C, th, E[i]) for i in range(n)]
    A = np.stack([(c - J.T @ c @ J).ravel() for c in cols], axis=1)
    u, s, vt = np.linalg.svd(A)
    r = (s > 1e-9).sum()
    K = vt[r:].T
    if K.shape[1] == 0:
        return -np.inf, None
    Ms = [metric(sum(K[i, k] * cols[i] for i in range(n)), J)[0] for k in range(K.shape[1])]
    def f(x):
        x = x / np.linalg.norm(x)
        return -np.linalg.eigvalsh(sum(x[k] * Ms[k] for k in range(len(Ms))))[0]
    rng = np.random.default_rng(seed)
    best = (np.inf, None)
    for _ in range(restarts):
        x0 = rng.normal(size=len(Ms))
        res = minimize(f, x0, method='Nelder-Mead', options={'maxiter': 4000, 'xatol': 1e-10, 'fatol': 1e-12})
        if res.fun < best[0]:
            best = (res.fun, res.x / np.linalg.norm(res.x))
    x = best[1]
    eta = K @ x
    return -best[0], eta
