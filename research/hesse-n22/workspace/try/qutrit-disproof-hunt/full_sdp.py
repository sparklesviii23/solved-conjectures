"""Exact unrestricted projective-simulability threshold of an n-outcome qutrit POVM (floating-point SDP).
A qutrit POVM is projective-simulable iff it is a mixture of: unit-trace three-outcome blocks on label
triples, (trace 1, trace 2) two-outcome blocks on ordered label pairs, and trivial one-label blocks
(Oszmaniec, Guerini, Wittek, Acin 2017). Direct Clarabel model, real 6x6 embedding of Hermitian 3x3."""
from itertools import combinations, permutations
import numpy as np, clarabel
from scipy import sparse
B = np.zeros((9, 3, 3), complex)                     # orthonormal Hermitian basis, B[0] = I/sqrt3
B[0] = np.eye(3)/np.sqrt(3); B[1] = np.diag([1, -1, 0])/np.sqrt(2); B[2] = np.diag([1, 1, -2])/np.sqrt(6)
for k, (i, j) in enumerate(combinations(range(3), 2)):
    B[3+2*k, i, j] = B[3+2*k, j, i] = 1/np.sqrt(2); B[4+2*k, i, j] = 1j/np.sqrt(2); B[4+2*k, j, i] = -1j/np.sqrt(2)
R_, C_ = np.tril_indices(6); SC = np.where(R_ == C_, 1, np.sqrt(2))
def pack(h):
    r = np.block([[h.real, -h.imag], [h.imag, h.real]]); return r[R_, C_]*SC
PB = np.array([pack(b) for b in B])                  # (9, 21): svec of each basis element
coords = lambda M: np.einsum("...ij,kji->...k", M, B).real
class FullSDP:
    def __init__(self, n):
        self.n = n; self.tr = list(combinations(range(n), 3)); self.pr = list(permutations(range(n), 2))
        nT, nP = len(self.tr), len(self.pr)
        # variables: per triple: mass m, traceless coords of X1, X2 (8 each) -> 17; per pair: mass p, traceless coords of G (8) -> 9; singles q_i; v
        self.oT = 0; self.oP = 17*nT; self.oS = self.oP + 9*nP; self.iv = self.oS + n; N = self.iv + 1
        rows, cols, vals = [], [], []; self.neq = 9*(n-1) + 1; LAST = 9*(n-1)
        def raw(r, c, v): rows.append(r); cols.append(c); vals.append(v)
        def add(r, c, v):                                           # label equations; those of the last label are implied
            if r == NORM_SENTINEL: raw(LAST, c, v)
            elif r < LAST: raw(r, c, v)
        NORM_SENTINEL = -1
        s3 = np.sqrt(3)
        # label equations in coordinates k=0..8 for label i: sum contributions - v*E_i - (1-v) tr(E_i) I/3 = 0  (filled per POVM for the v column)
        for t, T in enumerate(self.tr):
            b = self.oT + 17*t
            for slot, i in enumerate(T):
                add(9*i, b, 1/s3)                                   # trace-one part: m * I/3 has coord m/sqrt3
                for k in range(8):
                    if slot < 2: add(9*i+1+k, b+1+8*slot+k, 1.)
                    else:
                        add(9*i+1+k, b+1+k, -1.); add(9*i+1+k, b+9+k, -1.)
        for q, (a, c) in enumerate(self.pr):
            b = self.oP + 9*q
            add(9*a, b, 1/s3); add(9*c, b, 2/s3)                    # G has trace p; pI - G has trace 2p
            for k in range(8): add(9*a+1+k, b+1+k, 1.); add(9*c+1+k, b+1+k, -1.)
        for i in range(n): add(9*i, self.oS+i, s3)                   # q_i * I
        self.vrows = np.arange(9*(n-1))
        for r in self.vrows: add(r, self.iv, 0.)                    # placeholder, filled per POVM
        for t in range(nT): add(NORM_SENTINEL, self.oT+17*t, 1.)
        for q in range(nP): add(NORM_SENTINEL, self.oP+9*q, 1.)
        for i in range(n): add(NORM_SENTINEL, self.oS+i, 1.)
        r0 = self.neq; cones = [clarabel.ZeroConeT(self.neq)]
        # PSD blocks: -A x + s = 0, s in PSD  => rows hold -svec
        def psd(entries):                                            # entries: list of (col, coeffvec over 9 coords)
            nonlocal r0
            for col, cv in entries:
                sv = cv @ PB
                for k in np.flatnonzero(sv): raw(r0+k, col, -sv[k])
            r0 += 21; cones.append(clarabel.PSDTriangleConeT(6))
        e = np.eye(9)
        for t in range(nT):
            b = self.oT + 17*t
            for slot in range(2): psd([(b, e[0]/s3)] + [(b+1+8*slot+k, e[1+k]) for k in range(8)])
            psd([(b, e[0]/s3)] + [(b+1+k, -e[1+k]) for k in range(8)] + [(b+9+k, -e[1+k]) for k in range(8)])
        for q in range(nP):
            b = self.oP + 9*q
            psd([(b, e[0]/s3)] + [(b+1+k, e[1+k]) for k in range(8)])
            psd([(b, 2*e[0]/s3)] + [(b+1+k, -e[1+k]) for k in range(8)])
        nn = N
        for i in range(n): raw(r0+i, self.oS+i, -1.)
        cones.append(clarabel.NonnegativeConeT(n)); r0 += n
        self.A = sparse.coo_matrix((vals, (rows, cols)), shape=(r0, N)).tocsc(); self.A.sort_indices()
        self.cones = cones; self.N = N; self.M = r0
        self.q = np.zeros(N); self.q[self.iv] = -1
        col = self.A.indptr[self.iv]; self.vslice = slice(col, col + 9*(n-1))
        assert np.array_equal(self.A.indices[self.vslice], self.vrows)
        self.settings = clarabel.DefaultSettings(); self.settings.verbose = False
        self.settings.tol_gap_abs = self.settings.tol_gap_rel = self.settings.tol_feas = 1e-9
    def solve(self, E, details=False):
        """E: (n,3,3) POVM effects. Returns max v with v E_i + (1-v) tr(E_i) I/3 projective-simulable."""
        c = coords(E)                                                # (n,9)
        noise = np.zeros_like(c); noise[:, 0] = c[:, 0]              # tr(E) I/3 has coord tr(E)/sqrt3 = c0
        # equation: contributions - v*(E - noise) = noise
        self.A.data[self.vslice] = -(c - noise)[:-1].ravel()
        b = np.zeros(self.M); b[:9*(self.n-1)] = noise[:-1].ravel(); b[9*(self.n-1)] = 1
        P0 = sparse.csc_matrix((self.N, self.N))
        for tol in (1e-9, 1e-7):
            st = clarabel.DefaultSettings(); st.verbose = False; st.tol_gap_abs = st.tol_gap_rel = st.tol_feas = tol
            sol = clarabel.DefaultSolver(P0, self.q, self.A, b, self.cones, st).solve()
            ok = str(sol.status) in ("Solved", "AlmostSolved") or (str(sol.status) == "InsufficientProgress" and sol.r_prim < 1e-6 and sol.r_dual < 1e-6 and abs(sol.obj_val - sol.obj_val_dual) < 1e-5)
            if ok: break
        self.last_status = (str(sol.status), sol.r_prim, sol.r_dual, -sol.obj_val, -sol.obj_val_dual)
        v = sol.x[self.iv] if ok else np.nan
        return (v, sol) if details else v
def povm_from_rows(X):
    """X: (m,3) complex. Returns rank-one POVM effects |v_i><v_i| with sum = I."""
    w, V = np.linalg.eigh(X.conj().T @ X); Y = X @ (V*w**-.5) @ V.conj().T
    return Y[:, :, None]*Y[:, None, :].conj()
W = np.exp(2j*np.pi/3)
def hesse_rows():
    f = np.array([0, 1, -1])/np.sqrt(2); Xs = np.roll(np.eye(3), 1, axis=0); Z = np.diag([1, W, W*W])
    return np.array([np.linalg.matrix_power(Xs, a) @ np.linalg.matrix_power(Z, b) @ f for a in range(3) for b in range(3)])
if __name__ == "__main__":
    import time
    S = FullSDP(9); t = time.time(); E = povm_from_rows(hesse_rows()); v = S.solve(E)
    print("Hesse SIC  v* =", v, " t3 =", (1+4*np.cos(np.pi/9))/6, " solve %.2fs" % (time.time()-t), "vars", S.N, "rows", S.M)
    S4 = FullSDP(4); tet = np.array([[1, 0, 0], [1/np.sqrt(3), np.sqrt(2/3), 0], [1/np.sqrt(3), np.sqrt(2/3)*W, 0], [1/np.sqrt(3), np.sqrt(2/3)*W*W, 0]])
    Et = np.array([np.outer(x, x.conj())/2 for x in tet]); Et[0] = Et[0] + np.diag([0, 0, 1.]); Et = Et - 0  # tetra/2 in the plane + flag on effect 0
    Et = np.array([np.outer(x, x.conj())/2 for x in tet] + [np.diag([0, 0, 1.+0j])])
    print("flagged qubit tetrahedron (5 outcomes) v* =", FullSDP(5).solve(Et), " archive landmark 0.79845220447136")
    rng = np.random.default_rng(0); print("random rank-one n=9:", S.solve(povm_from_rows(rng.normal(size=(9, 3))+1j*rng.normal(size=(9, 3)))))
