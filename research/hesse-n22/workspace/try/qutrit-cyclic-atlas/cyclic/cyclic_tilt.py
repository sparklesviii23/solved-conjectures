"""Cyclic-sacrifice tilt family for four rays in C^3 (floating point).

For each triple T_d = Q \\ {d} take its polar basis (p_i)_{i in T_d} and a designated sacrificed label s(d) in T_d.
Tilt: U_d = Pol_d exp(K_d),  K_d = |v><p_s| - |p_s><v|,  v in span of the other two polar columns (v in C^2).
This rotates the sacrificed column by angle |v| toward v-hat and rotates v-hat back; the third direction is fixed.
Mixture: the four tilted bases with weights 1/4, intended labels. Then t_i = 3/4 and the lock value is
    v = 1 - (3/2) max_i (s_i + |b_i|),   K_i N_i K_i = (t_i/2)(s_i I + b_i.sigma).
Parameters: 4 complex 2-vectors (16 real numbers) and a derangement s of {0,1,2,3}."""
from itertools import combinations, permutations
import numpy as np
from scipy.optimize import minimize
TRI = [tuple(k for k in range(4) if k != d) for d in range(4)]
DERANGEMENTS = [p for p in permutations(range(4)) if all(p[d] != d for d in range(4))]
def polar_cols(X):
    u, _, w = np.linalg.svd(X); P = u @ w
    return P
def bases(R, s, params):
    out = []
    for d in range(4):
        T = TRI[d]; Pol = polar_cols(R[list(T)].T); loc = T.index(s[d]); oth = [k for k in range(3) if k != loc]
        v = params[4*d:4*d+2] + 1j*params[4*d+2:4*d+4]; th = np.linalg.norm(v)
        U = Pol.copy()
        if th > 1e-14:
            m = (Pol[:, oth[0]]*v[0] + Pol[:, oth[1]]*v[1])/th; ps = Pol[:, loc]
            U[:, loc] = np.cos(th)*ps + np.sin(th)*m
            mt = -np.sin(th)*ps + np.cos(th)*m
            # rotate the pair (oth0, oth1) so that m -> mt, keeping the orthogonal complement of m in their span
            a = np.array([v[0], v[1]])/th; perp = np.array([-a[1].conj(), a[0].conj()])
            mp = Pol[:, oth[0]]*perp[0] + Pol[:, oth[1]]*perp[1]
            W = np.c_[mt, mp] @ np.c_[a, perp].conj().T                              # new columns for oth0, oth1
            U[:, oth[0]] = W[:, 0]; U[:, oth[1]] = W[:, 1]
        out.append((T, U))
    return out
PAULI = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.array([[1, 0], [0, -1]], complex)]
def perp_basis(psi):
    q, _ = np.linalg.qr(np.c_[psi, np.eye(3)]); return q[:, 1:]
def stats(R, s, params):
    B = bases(R, s, params); out = []
    for i in range(4):
        N = sum(np.outer(U[:, T.index(i)], U[:, T.index(i)].conj()) for T, U in B if i in T)/4
        V = perp_basis(R[i]); M = V.conj().T @ N @ V; t = 0.75
        sb = np.trace(M).real/t; b = np.linalg.norm([np.trace(p @ M).real for p in PAULI])/t
        out.append((sb, b))
    return out
def value(R, s, params):
    return 1 - 1.5*max(sb + b for sb, b in stats(R, s, params))
def optimise(R, s, restarts=3, seed=0):
    rng = np.random.default_rng(seed); best = (-9, None)
    for r in range(restarts):
        x0 = np.zeros(16) if r == 0 else 0.15*rng.normal(size=16)
        f = lambda p: sum((sb + b)**12 for sb, b in stats(R, s, p))**(1/12)             # smooth surrogate of the max
        res = minimize(f, x0, method="BFGS", options=dict(gtol=1e-12, maxiter=600))
        res = minimize(lambda p: -value(R, s, p), res.x, method="Nelder-Mead", options=dict(xatol=1e-12, fatol=1e-14, maxiter=12000, maxfev=12000))
        if -res.fun > best[0]: best = (-res.fun, res.x)
    return best
def best_over_derangements(R, restarts=2):
    rows = [(optimise(R, s, restarts), s) for s in DERANGEMENTS]
    (v, x), s = max(rows, key=lambda r: r[0][0]); return v, x, s, sorted(((r[0][0], r[1]) for r in rows), reverse=True)
