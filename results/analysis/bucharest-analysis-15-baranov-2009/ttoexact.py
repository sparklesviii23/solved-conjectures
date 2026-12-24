"""Exact (closed-form) TTO matrices for Blaschke products with distinct zeros.
Basis of K_Theta: kernels k_j = 1/(1-conj(a_j) z).  TTO space spanned by A_{k_j}, A_{conj k_j}.
<A_{k_j} k_m, k_n> = k_j(a_n) k_m(a_n);  A_{conj k_j} = (A_{k_j})^*.
Orthonormalise with R (R^H K R = I)."""
import numpy as np
from ttolib import Solver, rho_of

def setup(a):
    a = np.asarray(a, complex); n = len(a)
    K = 1.0 / (1 - np.conj(a)[None, :] * a[:, None])       # K[n,m]=<k_m,k_n>=k_m(a_n)
    Lc = np.linalg.cholesky(K)                              # K = L L^H
    R = np.linalg.inv(Lc).conj().T                          # R^H K R = I
    T = np.empty((n, n, n), complex)
    for j in range(n):
        N = K[:, j][:, None] * K                            # N[n,m]=k_j(a_n)k_m(a_n)
        T[j] = R.conj().T @ N @ R
    return T, R, K

def kcoef(a, R, lam):
    """coefficients of normalised K_Theta kernel at lam in ON basis E=F R.
    <h, E_i> = sum_j conj(R_ji) <h,k_j>,  <k^Theta_lam, k_j> = conj(k^Theta_lam(a_j)) = 1/(1-lam conj(a_j))."""
    a = np.asarray(a, complex); lam = np.asarray(lam, complex)
    V = 1.0 / (1 - np.conj(lam)[None, :] * a[:, None])      # j x G : <k^Theta_lam, k_j>
    C = R.conj().T @ V
    C /= np.linalg.norm(C, axis=0, keepdims=True)
    return C

def hp_grid(smin, smax, ds=0.25, U=(8, 33), extra=(16, 32, 64), bnd=True):
    pts = []
    us = list(np.linspace(-U[0], U[0], U[1])) + [s * e for e in extra for s in (-1, 1)]
    for s in np.arange(smin, smax + 1e-9, ds):
        y = 2.0**s
        pts += [y * u + 1j * y for u in us]
    w = np.array(pts)
    z = (w - 1j) / (w + 1j)
    if bnd:
        xs = [0.0] + [sg * 2.0**s for s in np.arange(smin - 6, smax + 6, ds) for sg in (-1, 1)]
        xs = np.array(xs)
        zb = (xs - 1j) / (xs + 1j)
        z = np.concatenate([z, zb, [1.0 + 0j]])
    return z

def search(a, grid, fine, iters=8, seed=0, p=24, restarts=1, verbose=False):
    T, R, K = setup(a); n = len(a)
    Cg = kcoef(a, R, grid); Cf = kcoef(a, R, fine)
    bestall = (0, None)
    for rs in range(restarts):
        rng = np.random.default_rng(seed + rs)
        S = Solver(T, Cg)
        th = rng.normal(size=2 * n) + 1j * rng.normal(size=2 * n)
        best = (0, None)
        for it in range(iters):
            A = np.tensordot(th[:n], T, 1) + np.tensordot(th[n:], np.conj(np.transpose(T, (0, 2, 1))), 1)
            U_, s, Vh = np.linalg.svd(A)
            v = np.conj(Vh[0]); w = U_[:, 0]
            th = S.solve(v, w, p=p, th0=th / s[0])
            A = np.tensordot(th[:n], T, 1) + np.tensordot(th[n:], np.conj(np.transpose(T, (0, 2, 1))), 1)
            rf, rr, rd = rho_of(A, Cf); nrm = np.linalg.norm(A, 2)
            vals = np.maximum(np.linalg.norm(A @ Cf, axis=0), np.linalg.norm(A.conj().T @ Cf, axis=0))
            S.set_points(np.concatenate([S.C, Cf[:, np.argsort(vals)[-40:]]], axis=1))
            if verbose: print(rs, it, round(nrm / rf, 4), flush=True)
            if nrm / rf > best[0]: best = (nrm / rf, th.copy())
        if best[0] > bestall[0]: bestall = best
    return bestall, T, R
