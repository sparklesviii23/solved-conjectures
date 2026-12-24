# Replay: python3 -I analyse6.py starts seed
# Re-solves the free-exponent system of search_free.py (m = 6, solvable) and, for each solution,
# checks the identities used in part3_higher.md section 4:
#   (I1) Hhat := (1/2) sum_i [e_i, J e_i] = (n-1) J U,  U = theta^sharp
#   (I2) s_C := 2 tr_omega rho = s_Riem + ((n-1)/2) |theta|^2     (unimodular, delta theta = 0)
#   (I3) tr_omega rho = -(1/2) psi(Hhat),  psi(Z) = tr(J ad_Z)    (rho = -(1/2) psi o [.,.])
#   (I4) s_Riem <= 0 (Milnor, solvable)
#   (I5) a = psi(J U) / (2 |theta|^2)
#   (I6) rho(Y, J Y) = -tr(Q_Y^2), Q_Y = (ad_Y + J ad_Y J)/2 the J-antilinear part, random Y
#   (I7) rho(Y, J Y) = -4 Re mu_q(pr_q [y, ybar]), y = Y^{1,0}, mu_q(z) = tr(pr_q ad_z |_q)
# and prints a, dim [g,g], dim of the nilradical guess (ker of the Killing form restricted), Vaisman defect.
import sys, numpy as np
from scipy.optimize import least_squares
sys.path.insert(0, __file__.rsplit('/', 1)[0])
import liealg as L
sys.argv = [sys.argv[0], '6', sys.argv[1] if len(sys.argv) > 1 else '15', '1',
            sys.argv[2] if len(sys.argv) > 2 else '7']
import search_free as S

m = 6; n = 3; J = L.Jmat(m); E = np.eye(m)

def levi_civita_scalar(C):
    # Koszul for left-invariant orthonormal frame: <nabla_X Y, Z> = 1/2(<[X,Y],Z> - <[Y,Z],X> + <[Z,X],Y>)
    G = np.zeros((m, m, m))   # G[i,j,k] = <nabla_{e_i} e_j, e_k>
    for i in range(m):
        for j in range(m):
            for k in range(m):
                G[i, j, k] = 0.5*(C[i, j, k] - C[j, k, i] + C[k, i, j])
    nab = lambda i, v: np.einsum('j,jk->k', v, G[i])     # nabla_{e_i} v for v constant coeffs
    def R(i, j, v):   # R(e_i,e_j)v = nabla_i nabla_j v - nabla_j nabla_i v - nabla_[e_i,e_j] v
        br = C[i, j]
        return nab(i, nab(j, v)) - nab(j, nab(i, v)) - sum(br[l]*nab(l, v) for l in range(m))
    s = 0.0
    for i in range(m):
        for j in range(m):
            s += R(i, j, E[j]) @ E[i]       # sum_{ij} <R(e_i,e_j)e_j, e_i>
    return s

rng = np.random.default_rng(int(sys.argv[4]))
rows = []
for k in range(int(sys.argv[2])):
    x0 = rng.normal(size=S.nC + m + 1)
    sol = least_squares(S.resid, x0, xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=3000)
    if np.linalg.norm(S.resid(sol.x)) > 1e-8: continue
    C, th, a = S.unpack(sol.x)
    U = th.copy()
    Hh = 0.5*sum(L.br(C, E[i], J @ E[i]) for i in range(m))
    I1 = np.linalg.norm(Hh - (n-1)*(J @ U))
    r = L.rho(C); trr = sum(r[2*q, 2*q+1] for q in range(n))
    sR = levi_civita_scalar(C); sC = 2*trr
    I2 = abs(sC - (sR + (n-1)/2*np.dot(th, th)))
    psi = np.array([np.trace(J @ L.ad(C, E[i])) for i in range(m)])
    I3 = abs(trr + 0.5*psi @ Hh)
    dgg = np.linalg.matrix_rank(C.reshape(-1, m), tol=1e-7)
    A = L.ad(C, U)
    I5 = abs(a - (psi @ (J @ U))/(2*np.dot(th, th)))
    I6 = 0.0; I7 = 0.0
    for _ in range(5):
        Y = rng.normal(size=m); adY = L.ad(C, Y); Q = 0.5*(adY + J @ adY @ J)
        I6 = max(I6, abs(Y @ r @ (J @ Y) + np.trace(Q @ Q)))
        Zq = [0.5*(E[2*k] - 1j*E[2*k+1]) for k in range(n)]; zeta = [E[2*k] + 1j*E[2*k+1] for k in range(n)]
        Cc = C.astype(complex); brc = lambda u, v: np.einsum('i,j,ijk->k', u, v, Cc)
        y = 0.5*(Y - 1j*(J @ Y)); c = brc(y, np.conj(y)); cq = sum((zeta[k] @ c)*Zq[k] for k in range(n))
        mu = sum(zeta[k] @ brc(cq, Zq[k]) for k in range(n))
        I7 = max(I7, abs(Y @ r @ (J @ Y) + 4*np.real(mu)))
    rows.append((a, dgg, sR, sC, np.dot(th, th), I1, I2, I3, np.linalg.norm(A + A.T), psi @ (J @ U), I5, I6, I7))
print('a        dim[g,g]  s_Riem     s_C     |theta|^2   I1      I2      I3    Vaisman-defect  tr(J ad_JU)  I5  I6  I7')
for t in sorted(rows):
    print('%+.4f   %d   %+9.4f %+9.4f  %8.4f  %.0e %.0e %.0e   %.2e   %+.4f  %.0e %.0e %.0e' % t)
okI = all(t[5] < 1e-6 and t[6] < 1e-6 and t[7] < 1e-6 and t[2] < 1e-9 and t[10] < 1e-6 and t[11] < 1e-6 and t[12] < 1e-6 for t in rows)
print('identities I1-I7 on all %d solutions:' % len(rows), 'PASS' if okI else 'FAIL')
