"""Unrestricted lock SDP (floating point). For rays psi_0..psi_{n-1}: find a mixture N of labelled orthonormal
bases (all bases, all labellings) with  K_i N_i K_i <= tau tr(N_i) K_i,  tau = (1-v)/3,  K_i = I - P_i.
Mixtures of labelled bases are exactly sums of unit-trace three-outcome blocks on label triples, (1,2)-trace
blocks on ordered pairs and one-label blocks. Largest v by bisection on tau; each step maximises a margin eps
in  tau t_i I - V_i^* N_i V_i >= eps I."""
from itertools import combinations, permutations
import numpy as np, clarabel
from scipy import sparse
B = np.zeros((9, 3, 3), complex)
B[0] = np.eye(3)/np.sqrt(3); B[1] = np.diag([1, -1, 0])/np.sqrt(2); B[2] = np.diag([1, 1, -2])/np.sqrt(6)
for k, (i, j) in enumerate(combinations(range(3), 2)):
    B[3+2*k, i, j] = B[3+2*k, j, i] = 1/np.sqrt(2); B[4+2*k, i, j] = 1j/np.sqrt(2); B[4+2*k, j, i] = -1j/np.sqrt(2)
def svec(h):
    n = h.shape[0]; r = np.block([[h.real, -h.imag], [h.imag, h.real]]); R_, C_ = np.tril_indices(2*n)
    return r[R_, C_]*np.where(R_ == C_, 1, np.sqrt(2))
PB = np.array([svec(b) for b in B])
PAULI = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.array([[1, 0], [0, -1]], complex)]
def perp_basis(psi):
    q, _ = np.linalg.qr(np.c_[psi, np.eye(3)]); return q[:, 1:]
class Lock:
    def __init__(self, n, zero_bias=False):
        self.n = n; self.zb = zero_bias
        tr = list(combinations(range(n), 3)); pr = list(permutations(range(n), 2)); nT, nP = len(tr), len(pr)
        oP = 17*nT; oS = oP + 9*nP; self.ie = oS + n; N = self.ie + 1; self.N = N
        r, c, v = [], [], []
        def lab(i, k, col, val): r.append(9*i+k); c.append(col); v.append(val)
        s3 = np.sqrt(3)
        for t, T in enumerate(tr):
            b = 17*t
            for slot, i in enumerate(T):
                lab(i, 0, b, 1/s3)
                for k in range(8):
                    if slot < 2: lab(i, 1+k, b+1+8*slot+k, 1.)
                    else: lab(i, 1+k, b+1+k, -1.); lab(i, 1+k, b+9+k, -1.)
        for q, (a, d) in enumerate(pr):
            b = oP + 9*q; lab(a, 0, b, 1/s3); lab(d, 0, b, 2/s3)
            for k in range(8): lab(a, 1+k, b+1+k, 1.); lab(d, 1+k, b+1+k, -1.)
        for i in range(n): lab(i, 0, oS+i, s3)
        self.L = sparse.coo_matrix((v, (r, c)), shape=(9*n, N)).tocsr()          # coordinates of N_i
        # fixed part: normalisation, block PSD cones, single masses
        rows, cols, vals = [], [], []; r0 = 0
        mass_cols = [17*t for t in range(nT)] + [oP + 9*q for q in range(nP)] + [oS+i for i in range(n)]
        for mc in mass_cols: rows.append(0); cols.append(mc); vals.append(1.)
        r0 = 1; e = np.eye(9); blocks = []
        def psd(entries):
            nonlocal r0
            for col, cv in entries:
                sv = cv @ PB
                for k in np.flatnonzero(sv): rows.append(r0+k); cols.append(col); vals.append(-sv[k])
            r0 += 21
        for t in range(nT):
            b = 17*t
            for slot in range(2): psd([(b, e[0]/s3)] + [(b+1+8*slot+k, e[1+k]) for k in range(8)])
            psd([(b, e[0]/s3)] + [(b+1+k, -e[1+k]) for k in range(8)] + [(b+9+k, -e[1+k]) for k in range(8)])
        for q in range(nP):
            b = oP + 9*q
            psd([(b, e[0]/s3)] + [(b+1+k, e[1+k]) for k in range(8)]); psd([(b, 2*e[0]/s3)] + [(b+1+k, -e[1+k]) for k in range(8)])
        self.nblocks = (r0 - 1)//21
        for i in range(n): rows.append(r0+i); cols.append(oS+i); vals.append(-1.)
        r0 += n
        self.fixed_psd = sparse.coo_matrix((vals, (rows, cols)), shape=(r0, N)).tocsr()
        self.q = np.zeros(N); self.q[self.ie] = -1.
    def prepare(self, R):
        n = self.n; self.R = R; self.V = [perp_basis(R[i]) for i in range(n)]
        A1, A2, Z = [], [], []
        for i in range(n):
            Li = self.L[9*i:9*i+9]
            comp = [self.V[i].conj().T @ B[k] @ self.V[i] for k in range(9)]
            soc = lambda m: np.array([np.trace(m).real, 2*m[0, 1].real, 2*m[0, 1].imag, (m[0, 0] - m[1, 1]).real])
            S1 = np.zeros((4, 9)); S1[:, 0] = soc(np.eye(2, dtype=complex))*np.sqrt(3)         # t_i = sqrt3 * coord0
            S2 = np.array([soc(m) for m in comp]).T
            A1.append(sparse.csr_matrix(S1) @ Li); A2.append(sparse.csr_matrix(S2) @ Li)
            if self.zb:
                Zm = np.array([[np.trace(p @ m).real for m in comp] for p in PAULI]); Z.append(sparse.csr_matrix(Zm) @ Li)
        self.A1 = sparse.vstack(A1).tocsr(); self.A2 = sparse.vstack(A2).tocsr()
        self.Z = sparse.vstack(Z).tocsr() if self.zb else None
        ecol = np.zeros(4*n); ecol[0::4] = 2.0                                               # eps*I has trace 2
        self.ecol = sparse.csr_matrix((ecol, (np.arange(4*n), np.full(4*n, self.ie))), shape=(4*n, self.N))
    def solve(self, tau):
        n = self.n
        # s = b - A x in cone.  label cone: tau*A1 x - A2 x - eps*I >= 0  ->  A = -(tau A1 - A2) + ecol
        lab = -(tau*self.A1 - self.A2) + self.ecol
        eqs = [self.fixed_psd[:1]] + ([self.Z] if self.zb else [])
        A = sparse.vstack(eqs + [self.fixed_psd[1:], lab]).tocsc(); A.sum_duplicates(); A.eliminate_zeros(); A.sort_indices()
        neq = 1 + (3*n if self.zb else 0)
        b = np.zeros(A.shape[0]); b[0] = 1
        cones = [clarabel.ZeroConeT(neq)] + [clarabel.PSDTriangleConeT(6) for _ in range(self.nblocks)] + [clarabel.NonnegativeConeT(n)] + [clarabel.SecondOrderConeT(4) for _ in range(n)]
        st = clarabel.DefaultSettings(); st.verbose = False
        sol = clarabel.DefaultSolver(sparse.csc_matrix((self.N, self.N)), self.q, A, b, cones, st).solve()
        return sol
    def best(self, R, lo=0.3, hi=1.0, steps=18):
        self.prepare(R); keep = None
        for _ in range(steps):
            v = (lo + hi)/2; sol = self.solve((1 - v)/3)
            ok = str(sol.status) in ("Solved", "AlmostSolved") and sol.x[self.ie] >= -1e-9
            if ok: lo = v; keep = np.array(sol.x)
            else: hi = v
        return lo, keep
    def stats(self, x):
        """per label: t_i, mean sin^2, bias norm, and s + |b|."""
        out = []; c = (self.L @ x).reshape(self.n, 9)
        for i in range(self.n):
            Ni = np.einsum("k,kab->ab", c[i], B); t = np.trace(Ni).real; M = self.V[i].conj().T @ Ni @ self.V[i]
            if t < 1e-6: out.append((t, np.nan, np.nan, np.nan)); continue
            s = np.trace(M).real/t; bias = np.linalg.norm([np.trace(p @ M).real for p in PAULI])/t
            out.append((t, s, bias, s + bias))
        return out
W = np.exp(2j*np.pi/3)
def hesse():
    f = np.array([0, 1, -1])/np.sqrt(2); Xs = np.roll(np.eye(3), 1, axis=0); Z = np.diag([1, W, W*W])
    return np.array([np.linalg.matrix_power(Xs, a) @ np.linalg.matrix_power(Z, b) @ f for a in range(3) for b in range(3)])
if __name__ == "__main__":
    import time
    t = time.time(); Lk = Lock(9); v, x = Lk.best(hesse()); print("Hesse unrestricted lock value %.6f (t3 = %.6f)  %.1fs" % (v, (1+4*np.cos(np.pi/9))/6, time.time()-t))
    for row in Lk.stats(x): print("   t=%.4f  s=%.5f  |b|=%.5f  s+|b|=%.5f" % row)
    v0, x0 = Lock(9, zero_bias=True).best(hesse()); print("Hesse zero-bias lock value %.6f" % v0)
