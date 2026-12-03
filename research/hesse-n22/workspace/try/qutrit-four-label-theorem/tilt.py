"""Stage 2 (floating point): structure of the optimal four-label mixture on a line-free Hesse four-subset."""
from itertools import combinations
import numpy as np
from scipy.optimize import minimize_scalar, minimize
from lock import Lock, hesse, B
H = hesse(); pts = [(a, b) for a in range(3) for b in range(3)]
line = lambda T: all(sum(pts[i][k] for i in T) % 3 == 0 for k in range(2))
S = next(S for S in combinations(range(9), 4) if not any(line(T) for T in combinations(S, 3)))
R = H[list(S)]; L = Lock(4); v, x = L.best(R, lo=0.7, hi=0.8, steps=34)
tr = list(combinations(range(4), 3)); print("subset", S, "value %.8f" % v)
def polar(X): u, _, w = np.linalg.svd(X); return u @ w
bases = {}
for t, T in enumerate(tr):
    b = 17*t; m = x[b]
    X1 = m*np.eye(3)/3 + np.einsum("k,kab->ab", x[b+1:b+9], B[1:]); X2 = m*np.eye(3)/3 + np.einsum("k,kab->ab", x[b+9:b+17], B[1:]); X3 = m*np.eye(3) - X1 - X2
    ev = [np.linalg.eigvalsh(Xk/m) for Xk in (X1, X2, X3)]
    cols = [np.linalg.eigh(Xk)[1][:, -1] for Xk in (X1, X2, X3)]; U = np.array(cols).T
    bases[T] = U
    Xr = R[list(T)].T; Pol = polar(Xr); d = [k for k in range(4) if k not in T][0]
    fid_ray = [abs(np.vdot(R[T[k]], U[:, k]))**2 for k in range(3)]; fid_pol = [abs(np.vdot(Pol[:, k], U[:, k]))**2 for k in range(3)]
    od = [abs(np.vdot(R[d], U[:, k]))**2 for k in range(3)]; od_pol = [abs(np.vdot(R[d], Pol[:, k]))**2 for k in range(3)]
    print("triple", T, "mass %.4f" % m, "top eigenvalues", np.round([e[-1] for e in ev], 5), "orthonormality error %.1e" % abs(U.conj().T @ U - np.eye(3)).max())
    print("    |<psi_i,u_i>|^2", np.round(fid_ray, 5), " |<polar_i,u_i>|^2", np.round(fid_pol, 5), " |<psi_d,u_i>|^2", np.round(od, 5), " polar: |<psi_d,p_i>|^2", np.round(od_pol, 5), " polar fidelity", np.round([abs(np.vdot(R[T[k]], Pol[:, k]))**2 for k in range(3)], 5))
# one-parameter families: polar factor of (I + kappa P_d) X, and of X with the fourth ray appended (weight mu) then restricted
T = tr[0]; d = [k for k in range(4) if k not in T][0]; U = bases[T]; Xr = R[list(T)].T; Pd = np.outer(R[d], R[d].conj())
def match(V): return min(abs(np.vdot(V[:, k], U[:, k]))**2 for k in range(3))
r1 = minimize_scalar(lambda k: -match(polar((np.eye(3) + k*Pd) @ Xr)), bounds=(-0.99, 5), method="bounded")
print("family polar((I + kappa P_d) X): best kappa %.6f, worst column match %.8f" % (r1.x, -r1.fun))
r2 = minimize_scalar(lambda k: -match(polar(np.linalg.matrix_power(np.eye(3), 1) @ (Xr - k*np.outer(R[d], R[d].conj() @ Xr)))), bounds=(-5, 5), method="bounded")
def fam3(p):
    a, bcoef = p; S_ = Xr @ Xr.conj().T + a*Pd; w, V = np.linalg.eigh(S_); Sm = (V*w**bcoef) @ V.conj().T
    return polar(Sm @ Xr)
r3 = minimize(lambda p: -match(fam3(p)), [0.5, -0.5], method="Nelder-Mead", options=dict(xatol=1e-9, fatol=1e-12))
print("family polar((S_T + a P_d)^b X): a=%.6f b=%.6f, worst column match %.8f" % (r3.x[0], r3.x[1], -r3.fun))
np.save("hesse_tilted_bases.npy", np.array([bases[T] for T in tr]))
