"""Gurvits-weighted triple average on Parseval frames (floating point).
Frame: sum_i c_i P_i = I_3 (rows of an isometry V, c_i = |row|^2, psi_i = row/|row|).  w(T) = c_i c_j c_k D_T,  D_T = |det[psi_i psi_j psi_k]|^2.
Cauchy-Binet:  sum_T w(T) = 1  and  sum_{T contains i} w(T) = c_i,  hence  sum_T w(T) mu_T = sum_i c_i mu_i.
For a bound UB(T, Y) >= min_U sum_a <u_a|Y_a|u_a> that is a minimum of functions concave in Y:
      r(frame, UB) = max over Y_i >= 0 on psi_i^perp with sum_i c_i tr Y_i = 1 of  sum_T w(T) UB(T, Y)        (exact SOCP)
The average inequality at visibility v holds iff r <= tau = (1 - v)/3.  So  v_crit = 1 - 3 r,  and at v = 3/4:  rho = 12 r - 1  (pass iff rho <= 0).
Bounds:  F1  polar basis only (linear in Y: closed form, largest eigenvalue)
         F4  min of four fixed bases: polar + three anchored (u = psi_i, Lowdin pair of the other two projected to psi_i^perp)
         G1  one exact Givens step from the polar basis, best of the three column planes
         G1+ one exact Givens step from each of the four fixed bases, best of 12
         EX  exact per-triple optimum (column generation with a Jacobi oracle)
Y_i = V_i [[a+d, b-ic],[b+ic, a-d]] V_i^*, V_i an orthonormal basis of psi_i^perp; variables y[i] = (a, b, c, d), SOC a >= |(b, c, d)|."""
from itertools import combinations
import numpy as np, clarabel
from scipy import sparse
SIG = np.array([np.eye(2), [[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]], complex)
def polar(X): u, _, w = np.linalg.svd(X); return u @ w
def lowdin(M): w, V = np.linalg.eigh(M.conj().T @ M); return M @ (V*w**-.5) @ V.conj().T
def perp_basis(psi): q, _ = np.linalg.qr(np.c_[psi, np.eye(3)]); return q[:, 1:]
def frame(G, cmin=1e-9):
    """G: (n,3) complex, full column rank -> Parseval frame (c, R); rays with c below cmin are dropped (they carry no weight)."""
    w, V = np.linalg.eigh(G.conj().T @ G); Y = G @ (V*w**-.5) @ V.conj().T; c = np.linalg.norm(Y, axis=1)**2; keep = c > cmin
    return c[keep], Y[keep]/np.sqrt(c[keep])[:, None]
def gurvits(c, R):
    Ts = list(combinations(range(len(c)), 3)); D = np.array([abs(np.linalg.det(R[list(T)].T))**2 for T in Ts]); return Ts, np.array([c[i]*c[j]*c[k] for i, j, k in Ts])*D, D
def starts(R, T, anchored=True):
    out = [polar(R[list(T)].T)]
    if anchored:
        for s in range(3):
            i, j, k = T[s], T[(s+1) % 3], T[(s+2) % 3]; V = perp_basis(R[i]); cc = V.conj().T @ np.c_[R[j], R[k]]
            if abs(np.linalg.det(cc)) < 1e-10: continue
            P = V @ lowdin(cc/np.linalg.norm(cc, axis=0)); U = np.zeros((3, 3), complex); U[:, s] = R[i]; U[:, (s+1) % 3] = P[:, 0]; U[:, (s+2) % 3] = P[:, 1]; out.append(U)
    return out
def hcoef(Vs, U):
    """h[s, m, p, q] = (V_s^* u_p)^* sigma_m (V_s^* u_q): <u_p|Y_s|u_q> = sum_m y[s][m] h[s, m, p, q]."""
    C = np.einsum("sji,jp->sip", np.conj(Vs), U); return np.einsum("sip,mij,sjq->smpq", C.conj(), SIG, C)
def rows_for(Vs, U, givens):
    """list of (lin, M): lin (3,4) and M (3, 3,4) with bound = sum_s lin[s].y[T_s] - | sum_s M[:, s].y[T_s] |.  givens=False: one row, M = None."""
    h = hcoef(Vs, U); base = np.stack([h[s, :, s, s].real for s in range(3)])
    if not givens: return [(base, None)]
    out = []
    for a, b in ((0, 1), (0, 2), (1, 2)):
        o = 3 - a - b; lin = np.zeros((3, 4)); lin[o] = base[o]; M = np.zeros((3, 3, 4))
        for s, sg in ((a, 1.), (b, -1.)):
            lin[s] = (h[s, :, a, a] + h[s, :, b, b]).real/2; M[0, s] = sg*h[s, :, a, b].real; M[1, s] = sg*h[s, :, a, b].imag; M[2, s] = sg*(h[s, :, a, a] - h[s, :, b, b]).real/2
        out.append((lin, M))
    return out
def bound_rows(R, T, kind, Vall):
    Vs = Vall[list(T)]; out = []
    for U in starts(R, T, anchored=kind in ("F4", "G1+")): out += rows_for(Vs, U, givens=kind in ("G1", "G1+"))
    return out
def solve(c, R, rows, wt, Ts, support=None, tol=None):
    """max sum_T wt[T] z_T,  z_T <= each row of rows[T],  Y in the cone,  sum_i c_i tr Y_i = 1.  support: indices of rays allowed to carry Y."""
    n = len(c); nT = len(Ts); N = 4*n + nT; act = [q for q in range(nT) if wt[q] > 1e-14]
    ri, ci, vi = [], [], []; b = []; cones = []; r0 = 0
    def add(r, cc, v): ri.append(r); ci.append(cc); vi.append(v)
    for i in range(n): add(0, 4*i, -2*c[i])                       # -sum 2 c_i a_i + s = -1, s = 0
    b.append(-1.); r0 = 1; neq = 1
    for q in range(nT):
        if q not in set(act): add(r0, 4*n + q, 1.); b.append(0.); r0 += 1; neq += 1
    if support is not None:
        for i in range(n):
            if i not in support:
                for m in range(4): add(r0, 4*i + m, 1.); b.append(0.); r0 += 1; neq += 1
    cones.append(clarabel.ZeroConeT(neq))
    lin_rows = []; soc_rows = []
    for q in act:
        for lin, M in rows[q]: (lin_rows if M is None else soc_rows).append((q, lin, M))
    for q, lin, M in lin_rows:                                    # s = lin.y - z >= 0
        for s in range(3):
            for m in range(4):
                if lin[s, m] != 0: add(r0, 4*Ts[q][s] + m, -lin[s, m])
        add(r0, 4*n + q, 1.); b.append(0.); r0 += 1
    if lin_rows: cones.append(clarabel.NonnegativeConeT(len(lin_rows)))
    for i in range(n):                                            # s = (a, b, c, d) in SOC
        for m in range(4): add(r0 + m, 4*i + m, -1.)
        b += [0.]*4; r0 += 4; cones.append(clarabel.SecondOrderConeT(4))
    for q, lin, M in soc_rows:                                    # s = (lin.y - z ; M y) in SOC
        for s in range(3):
            for m in range(4):
                if lin[s, m] != 0: add(r0, 4*Ts[q][s] + m, -lin[s, m])
                for k in range(3):
                    if M[k, s, m] != 0: add(r0 + 1 + k, 4*Ts[q][s] + m, -M[k, s, m])
        add(r0, 4*n + q, 1.); b += [0.]*4; r0 += 4; cones.append(clarabel.SecondOrderConeT(4))
    A = sparse.csc_matrix((vi, (ri, ci)), shape=(r0, N)); qv = np.zeros(N); qv[4*n:] = -np.asarray(wt)
    st = clarabel.DefaultSettings(); st.verbose = False
    if tol: st.tol_gap_abs = st.tol_gap_rel = st.tol_feas = tol
    sol = clarabel.DefaultSolver(sparse.csc_matrix((N, N)), qv, A, np.array(b), cones, st).solve()
    if str(sol.status) not in ("Solved", "AlmostSolved"): return np.nan, None
    x = np.array(sol.x); return float(wt @ x[4*n:]), x[:4*n].reshape(n, 4)
def r_value(c, R, kind, support=None, tol=None):
    """r = max_Y sum_T w(T) UB(T, Y) / sum_i c_i mu_i  (kind in F1, F4, G1, G1+).  Returns (r, y)."""
    Ts, wt, D = gurvits(c, R); Vall = np.array([perp_basis(r) for r in R])
    rows = {q: bound_rows(R, Ts[q], kind, Vall) for q in range(len(Ts)) if wt[q] > 1e-14}
    return solve(c, R, rows, wt, Ts, support, tol)
def lift(R, y): return np.array([V @ (np.einsum("m,mij->ij", ym, SIG)) @ V.conj().T for V, ym in zip((perp_basis(r) for r in R), y)])
def loss(U, Ys): return sum((U[:, a].conj() @ Ys[a] @ U[:, a]).real for a in range(3))
def jacobi(U, Ys, sweeps=300):
    U = U.copy(); last = loss(U, Ys)
    for _ in range(sweeps):
        for p, q in ((0, 1), (0, 2), (1, 2)):
            W = U[:, [p, q]]; w, E = np.linalg.eigh(W.conj().T @ (Ys[p] - Ys[q]) @ W); U[:, p] = W @ E[:, 0]; U[:, q] = W @ E[:, 1]
        cur = loss(U, Ys)
        if last - cur < 1e-15: break
        last = cur
    return U
def haar(rng): q, r = np.linalg.qr(rng.normal(size=(3, 3)) + 1j*rng.normal(size=(3, 3))); return q*(np.diag(r)/abs(np.diag(r)))
def r_exact(c, R, rng, iters=80, tol=1e-9, support=None, nrand=3):
    """EX: column generation. Returns (r reached by explicit bases at the final Y [an upper estimate of the true r only up to the oracle], master value, y)."""
    Ts, wt, D = gurvits(c, R); Vall = np.array([perp_basis(r) for r in R]); act = [q for q in range(len(Ts)) if wt[q] > 1e-14]
    lib = {q: starts(R, Ts[q]) for q in act}; rows = {q: sum((rows_for(Vall[list(Ts[q])], U, False) for U in lib[q]), []) for q in act}
    for it in range(iters):
        val, y = solve(c, R, rows, wt, Ts, support)
        if y is None: return np.nan, np.nan, None
        Yh = lift(R, y); true = 0.
        for q in act:
            T = Ts[q]; Ys = Yh[list(T)]; U = min((jacobi(U0, Ys) for U0 in lib[q][:4] + lib[q][-1:] + [haar(rng) for _ in range(nrand)]), key=lambda U: loss(U, Ys)); l = loss(U, Ys); true += wt[q]*l
            cur = min(float(np.sum(lin*y[list(T)])) for lin, _ in rows[q])
            if l < cur - tol: lib[q].append(U); rows[q] += rows_for(Vall[list(T)], U, False)
        if val - true < tol: break
    return float(true), float(val), y
def ub_direct(R, y, T, kind):
    """the bound rebuilt from explicit orthonormal bases (numpy), for cross-checks."""
    Ys = lift(R, y)[list(T)]; best = 9.
    for U in starts(R, T, anchored=kind in ("F4", "G1+")):
        best = min(best, loss(U, Ys))
        if kind in ("G1", "G1+"):
            for a, b in ((0, 1), (0, 2), (1, 2)):
                W = U[:, [a, b]]; ev, E = np.linalg.eigh(W.conj().T @ (Ys[a] - Ys[b]) @ W); U2 = U.copy(); U2[:, a] = W @ E[:, 0]; U2[:, b] = W @ E[:, 1]; best = min(best, loss(U2, Ys))
    return best
# ---------------- named frames ----------------
W3 = np.exp(2j*np.pi/3)
def hesse():
    f = np.array([0, 1, -1])/np.sqrt(2); Xs = np.roll(np.eye(3), 1, axis=0); Z = np.diag([1, W3, W3*W3])
    R = np.array([np.linalg.matrix_power(Xs, a) @ np.linalg.matrix_power(Z, b) @ f for a in range(3) for b in range(3)]); return np.full(9, 1/3), R
def flagged_tetrahedron():
    R = np.array([[1, 0, 0], [1/np.sqrt(3), np.sqrt(2/3), 0], [1/np.sqrt(3), np.sqrt(2/3)*W3, 0], [1/np.sqrt(3), np.sqrt(2/3)*W3*W3, 0], [0, 0, 1]]); return np.array([.5, .5, .5, .5, 1.]), R
def trine_flag():
    R = np.array([[1, 0, 0], [-.5, np.sqrt(3)/2, 0], [-.5, -np.sqrt(3)/2, 0], [0, 0, 1]], complex); return np.array([2/3, 2/3, 2/3, 1.]), R
def named():
    return [("Hesse SIC (n = 9)", *hesse()), ("flagged tetrahedron (n = 5)", *flagged_tetrahedron()), ("flagged trine (n = 4)", *trine_flag())]
def check_parseval(c, R): return np.linalg.norm(sum(ci*np.outer(r, r.conj()) for ci, r in zip(c, R)) - np.eye(3))
