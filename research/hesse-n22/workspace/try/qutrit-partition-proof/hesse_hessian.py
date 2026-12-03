"""Second-order form of the fixed-law visibility at Hesse on the 20 physical tangent directions. Floating point.
argv: alpha, eps."""
import sys, warnings
import numpy as np
warnings.filterwarnings("ignore")
import os
if "HH_ALPHA" not in os.environ:
    os.environ["HH_ALPHA"], os.environ["HH_EPS"] = sys.argv[1], sys.argv[2]
ALPHA = float(os.environ["HH_ALPHA"]); EPS = float(os.environ["HH_EPS"])
sys.argv = [sys.argv[0], "0", str(ALPHA)]
from d2_floor import retract, value
from hesse_local import sic
H = sic(0.0)
def real(G): return np.r_[G.real.ravel(), G.imag.ravel()]
def cplx(x): return (x[:27] + 1j*x[27:]).reshape(9, 3)
def tangent_basis():
    rows = []
    for k in range(9):                              # unit norm of ray k: Re <psi_k, g_k> = 0
        G = np.zeros((9, 3), complex); G[k] = H[k]; rows.append(real(G))
    herm = []
    for a in range(3):
        for b in range(a, 3):
            E = np.zeros((3, 3), complex); E[a, b] = E[b, a] = 1; herm.append(E)
            if a != b:
                E = np.zeros((3, 3), complex); E[a, b] = 1j; E[b, a] = -1j; herm.append(E)
    for E in herm:                                  # d/dG tr(E sum |psi><psi|) : gradient is 2 E psi (rows as vectors)
        rows.append(real(2*(H @ E.T)))
    gauge = []
    for k in range(9):
        G = np.zeros((9, 3), complex); G[k] = 1j*H[k]; gauge.append(real(G))
    for E in herm: gauge.append(real(1j*(H @ E.T)))
    A = np.array(rows + gauge)
    u, s, vt = np.linalg.svd(A)
    rk = int((s > 1e-9).sum())
    return vt[rk:], rk
B, RK = tangent_basis()
V0 = None
def q(c):
    G = cplx(B.T @ c)
    vals = []
    for sgn in (1, -1):
        R = retract(H + sgn*EPS*G)
        vals.append(value(R, ALPHA))
    return (0.5*(vals[0]+vals[1]) - V0)/EPS**2
def init(v0):
    global V0; V0 = v0
if __name__ == "__main__":
    from multiprocessing import Pool
    n = B.shape[0]; v0 = value(H, ALPHA)
    print("constraint+gauge rank", RK, "physical dimension", n, "v(Hesse)", v0)
    E = np.eye(n); jobs = [E[i] for i in range(n)] + [(E[i]+E[j])/np.sqrt(2) for i in range(n) for j in range(i+1, n)]
    with Pool(8, initializer=init, initargs=(v0,)) as p: vals = p.map(q, jobs)
    Hs = np.zeros((n, n)); k = n
    for i in range(n): Hs[i, i] = vals[i]
    for i in range(n):
        for j in range(i+1, n):
            Hs[i, j] = Hs[j, i] = vals[k] - 0.5*(vals[i]+vals[j]); k += 1
    w, U = np.linalg.eigh(Hs)
    print("alpha", ALPHA, "eps", EPS, "eigenvalues of the second-order form:"); print(np.round(w, 4))
    init(v0)
    for idx in (0, 1, n-1):
        c = U[:, idx]; G = cplx(B.T @ c)
        print(" eigvec", idx, "form value", round(w[idx], 4), "direct dv/eps^2 at eps:", [(e, round((0.5*(value(retract(H+e*G), ALPHA)+value(retract(H-e*G), ALPHA))-v0)/e**2, 4)) for e in (0.01, 0.02, 0.05, 0.1)])
    np.save("hesse_hessian_alpha%s.npy" % os.environ["HH_ALPHA"], Hs)
