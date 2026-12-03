"""Atlas expansion on Modal CPU workers: evaluate new qutrit cones. Floating-point exploration only.

Local smoke test (no Modal needed; compares five frames with the lock-atlas CSV):
    python expand_atlas_cpu.py --smoke
Modal run:
    modal run expand_atlas_cpu.py
    modal run expand_atlas_cpu.py --frames 10000 --batch 20

This file is self-contained: the two SDP models (exact unrestricted threshold, and the unrestricted lock) are embedded
below, copied from ../../qutrit-disproof-hunt/full_sdp.py and ../../qutrit-tangent-key/lock.py.
Columns written: frame_id, zone, n, v_true, v_leakage_unrestricted, v_best_3subset, v_best_4subset, v_120_zero_bias,
active_support_k_opt, s_bar_max, bias_norm_max, triple_det_max, triple_det_min, kappa_K, bargmann_phase_coherence,
x_std, x_max, min_triple_max_amp, gurvits_Z1, gurvits_Z2, cone_weight_min, cone_weight_max, frame_potential_E.
Names match ../../qutrit-lock-atlas/data/atlas_50.csv so ../mining/mine_atlas.py can read the output directly.
"""
import json, math, sys, time
from pathlib import Path

# ======================================================================= embedded: exact unrestricted threshold SDP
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

# ======================================================================= embedded: unrestricted lock SDP
"""[embedded] Unrestricted lock SDP (floating point). For rays psi_0..psi_{n-1}: find a mixture N of labelled orthonormal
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


# ======================================================================= atlas expansion
ZONES = ["near_hesse_D", "hostile_four", "near_collision", "skewed", "n8", "low_margin", "random"]
T0 = (math.sqrt(88) - 1)/24


def _iso_rows(X):
    w, V = np.linalg.eigh(X.conj().T @ X)
    return X @ (V*w**-.5) @ V.conj().T


def make_frame(zone, seed):
    """Returns isometry rows Y (n,3): effects |y_i><y_i| sum to I; rays are the normalised rows."""
    rng = np.random.default_rng(seed); g = lambda *s: rng.normal(size=s) + 1j*rng.normal(size=s)
    H = hesse_rows()
    for _ in range(200):
        if zone == "near_hesse_D": X = H + rng.uniform(0.02, 0.12)*g(9, 3)
        elif zone == "hostile_four":
            t = rng.uniform(0, 2*np.pi/9); f = np.array([0, 1, -np.exp(1j*t)])/np.sqrt(2); Xs = np.roll(np.eye(3), 1, axis=0); Z = np.diag([1, W, W*W])
            X = np.array([np.linalg.matrix_power(Xs, a) @ np.linalg.matrix_power(Z, b) @ f for a in range(3) for b in range(3)]) + rng.uniform(0.0, 0.15)*g(9, 3)
        elif zone == "near_collision":
            k = rng.integers(5, 8); c = g(k, 3); X = c[np.r_[np.arange(k), rng.integers(0, k, 9-k)]] + rng.uniform(0.005, 0.08)*g(9, 3)
        elif zone == "skewed": X = g(9, 3)*np.where(rng.random((9, 1)) < 0.4, rng.uniform(0.03, 0.2), 1.0)
        elif zone == "n8": X = g(8, 3)
        elif zone == "low_margin": X = H*rng.uniform(0.7, 1.3, size=(9, 1)) + rng.uniform(0.05, 0.25)*g(9, 3)
        else: X = g(9, 3)
        Y = _iso_rows(X)
        if np.linalg.norm(Y, axis=1).min() < 1e-4: continue
        if zone == "near_hesse_D":
            R = Y/np.linalg.norm(Y, axis=1)[:, None]; D = (abs(np.linalg.det(R[np.array(list(combinations(range(9), 3)))]))**2).max()
            if not 0.38 <= D <= 0.44: continue
        return Y
    return Y


def geometry(R, c):
    n = len(R); g = R.conj() @ R.T; G = abs(g)**2; iu = np.triu_indices(n, 1)
    tri = np.array(list(combinations(range(n), 3))); a, b, d = tri.T
    T = abs(np.linalg.det(R[tri]))**2
    barg = g[a, b]*g[b, d]*g[d, a]; nz = abs(barg) > 1e-12; phase = np.angle(barg[nz])
    amp = abs(g); maxamp = np.max(np.stack([amp[a, b], amp[b, d], amp[d, a]]), axis=0)
    P = R[:, :, None]*R[:, None, :].conj()
    Bt = np.zeros((8, 3, 3), complex); Bt[0] = np.diag([1, -1, 0])/np.sqrt(2); Bt[1] = np.diag([1, 1, -2])/np.sqrt(6)
    for k, (i, j) in enumerate(combinations(range(3), 2)):
        Bt[2+2*k, i, j] = Bt[2+2*k, j, i] = 1/np.sqrt(2); Bt[3+2*k, i, j] = 1j/np.sqrt(2); Bt[3+2*k, j, i] = -1j/np.sqrt(2)
    X = np.einsum("nij,kji->nk", P, Bt).real; sv = np.linalg.svd(X, compute_uv=False)
    out = dict(triple_det_max=float(T.max()), triple_det_min=float(T.min()), kappa_K=(float(sv[0]/sv[7]) if n >= 8 and sv[7] > 1e-10 else None),
               bargmann_phase_coherence=(float(np.cos(3*phase).mean()) if len(phase) else None), x_std=float(G[iu].std()), x_max=float(G[iu].max()),
               min_triple_max_amp=float(maxamp.min()), cone_weight_min=float(c.min()), cone_weight_max=float(c.max()), frame_potential_E=float(c @ (G**2) @ c - 1.5))
    if n == 9:
        idx = {tuple(t): k for k, t in enumerate(map(tuple, tri))}; w = []
        for t in tri:
            if t[0] != 0: continue
            rest = sorted(set(range(9)) - set(t))
            for pair in combinations(rest[1:], 2):
                u = (rest[0], *pair); v = tuple(sorted(set(rest) - set(u))); w.append(T[idx[tuple(t)]]*T[idx[u]]*T[idx[v]])
        w = np.array(w); out.update(gurvits_Z1=float(w.sum()), gurvits_Z2=float(w @ w))
    return out


_LOCKS = {}; _FULL = {}


def _lock(k):
    if k not in _LOCKS: _LOCKS[k] = Lock(k)
    return _LOCKS[k]


def best_subset(R, k, steps=13):
    """Largest v at which some k-subset passes the lock: bisection on v, each step scanning subsets until one is
    feasible. Subsets are scanned in order of their last margin, so successful steps are cheap."""
    L = _lock(k); subs = [tuple(S) for S in combinations(range(len(R)), k)]; score = {S: 0.0 for S in subs}
    def feasible(S, v):
        L.prepare(R[list(S)]); sol = L.solve((1 - v)/3)
        m = sol.x[L.ie] if str(sol.status) in ("Solved", "AlmostSolved") else -1.0
        score[S] = m; return m >= -1e-9
    lo, hi, best = 0.0, 1.0, None
    for _ in range(steps):
        v = (lo + hi)/2; hit = None
        for S in sorted(subs, key=lambda S: -score[S]):
            if feasible(S, v): hit = S; break
        if hit is None: hi = v
        else: lo = v; best = hit
    return lo, best


def zero_bias_120(R, steps=14):
    """Zero-bias leakage on the relabelled library of 84 polar-triple bases and 36 pair bases: a linear program."""
    from scipy.optimize import linprog
    n = len(R); cols = []
    for T in combinations(range(n), 3):
        Xm = R[list(T)].T
        if abs(np.linalg.det(Xm))**2 < 1e-10: continue
        u, _, w = np.linalg.svd(Xm); cols.append(u @ w)
    for i, j in combinations(range(n), 2):
        Hm = np.outer(R[i], R[i].conj()) - np.outer(R[j], R[j].conj()); ev, Vv = np.linalg.eigh(Hm)
        if ev[2] > 1e-6: cols.append(Vv)
    nb = len(cols); Q = np.array(cols).transpose(0, 2, 1).reshape(-1, 3); m = len(Q)
    a11 = np.zeros((n, m)); a22 = a11.copy(); re = a11.copy(); im = a11.copy()
    for i in range(n):
        q, _ = np.linalg.qr(np.c_[R[i], np.eye(3)]); cc = Q @ q[:, 1:].conj()
        a11[i] = abs(cc[:, 0])**2; a22[i] = abs(cc[:, 1])**2; z = cc[:, 0]*cc[:, 1].conj(); re[i] = z.real; im[i] = z.imag
    nv = m*n + nb; xi = lambda i: np.arange(m)*n + i
    def feasible(tau):
        rows, cs, vals, beq = [], [], [], []; r = 0
        for col in range(m):                                         # sum_i x[col,i] = p_b
            for i in range(n): rows.append(r); cs.append(col*n + i); vals.append(1.)
            rows.append(r); cs.append(m*n + col//3); vals.append(-1.); beq.append(0.); r += 1
        for b in range(nb): rows.append(r); cs.append(m*n + b); vals.append(1.)
        beq.append(1.); r += 1
        for i in range(n):
            for coef in (re[i], im[i], a11[i] - a22[i]):
                rows += [r]*m; cs += list(xi(i)); vals += list(coef); beq.append(0.); r += 1
        Aeq = sparse.coo_matrix((vals, (rows, cs)), shape=(r, nv)).tocsr()
        ur, uc, uv = [], [], []
        for i in range(n):
            ur += [i]*m; uc += list(xi(i)); uv += list(a11[i] + a22[i] - 2*tau)
        Aub = sparse.coo_matrix((uv, (ur, uc)), shape=(n, nv)).tocsr()
        res = linprog(np.zeros(nv), A_ub=Aub, b_ub=np.zeros(n), A_eq=Aeq, b_eq=beq, bounds=(0, None), method="highs")
        return res.status == 0
    lo, hi = 0.0, 1.0
    for _ in range(steps):
        v = (lo + hi)/2
        if feasible((1 - v)/3): lo = v
        else: hi = v
    return lo


def evaluate(frame_id, zone, Y, heavy=True):
    """Y: isometry rows. Returns one atlas row (dict)."""
    t0 = time.time(); n = len(Y); c = np.linalg.norm(Y, axis=1)**2; R = Y/np.sqrt(c)[:, None]
    row = dict(frame_id=frame_id, zone=zone, n=n); row.update(geometry(R, c))
    if n not in _FULL: _FULL[n] = FullSDP(n)
    row["v_true"] = float(_FULL[n].solve(Y[:, :, None]*Y[:, None, :].conj()))
    L = _lock(n); v, x = L.best(R, lo=0.0, hi=1.0, steps=18); row["v_leakage_unrestricted"] = float(v)
    if x is not None:
        st = L.stats(x); act = [s for s in st if s[0] > 1e-4]
        row.update(active_support_k_opt=len(act), s_bar_max=float(max(s[1] for s in act)), bias_norm_max=float(max(s[2] for s in act)))
    b3 = best_subset(R, 3); b4 = best_subset(R, 4)
    row.update(v_best_3subset=float(b3[0]), v_best_3subset_labels=str(b3[1]), v_best_4subset=float(b4[0]), v_best_4subset_labels=str(b4[1]))
    if heavy: row["v_120_zero_bias"] = float(zero_bias_120(R))
    row["seconds"] = time.time() - t0
    return row


def plan(frames, seed=20261201):
    share = {"near_hesse_D": 0.25, "hostile_four": 0.20, "near_collision": 0.15, "skewed": 0.12, "n8": 0.08, "low_margin": 0.15, "random": 0.05}
    jobs = []
    for zone, s in share.items():
        for k in range(int(round(frames*s))): jobs.append(("X%02d-%05d" % (ZONES.index(zone), k), zone, seed + 100000*ZONES.index(zone) + k))
    return jobs


def run_batch(batch):
    out = []
    for fid, zone, seed in batch:
        try: out.append(evaluate(fid, zone, make_frame(zone, seed)))
        except Exception as e: out.append(dict(frame_id=fid, zone=zone, error=repr(e)))
    return out


def write_rows(rows, outdir, stem):
    import csv
    outdir.mkdir(parents=True, exist_ok=True); keys = []
    for r in rows:
        for k in r:
            if k not in keys: keys.append(k)
    with open(outdir/(stem + ".csv"), "w", newline="") as f:
        wr = csv.DictWriter(f, fieldnames=keys); wr.writeheader(); wr.writerows(rows)
    try:
        import pandas as pd
        pd.DataFrame(rows).to_parquet(outdir/(stem + ".parquet"))
        return True
    except Exception as e:
        print("parquet not written (%s); the CSV is complete" % type(e).__name__)
        return False


def smoke():
    import csv
    atlas = Path(__file__).resolve().parents[2]/"qutrit-lock-atlas"/"data"
    z = np.load(atlas/"corpus.npz"); ids = list(z["frame_id"]); ref = {r["frame_id"]: r for r in csv.DictReader(open(atlas/"atlas_50.csv"))}
    pick = ["R01-000", "R01-005", "R02-004", "R03-021", "R05-020"]; worst = 0.0; rows = []
    for fid in pick:
        k = ids.index(fid); n = int(z["n"][k]); Rr = z["rays"][k][:n]; c = z["weights"][k][:n]
        Y = Rr*np.sqrt(c)[:, None]; assert abs((Y.conj().T @ Y) - np.eye(3)).max() < 1e-9
        row = evaluate(fid, "atlas", Y); rows.append(row); r = ref[fid]; line = []
        for key in ("v_true", "v_leakage_unrestricted", "v_best_4subset", "triple_det_max", "x_std"):
            if r.get(key) in (None, ""): continue
            d = abs(row[key] - float(r[key])); line.append("%s %.6f (atlas %.6f)" % (key, row[key], float(r[key])))
            tol = (3e-4 if key == "v_best_4subset" else 2e-4) if key.startswith("v_") else 1e-9
            assert d < tol, (fid, key, row[key], r[key]); worst = max(worst, d) if key.startswith("v_") else worst
        print(fid, "n=%d" % n, "; ".join(line), "| zero-bias-120 %.5f (atlas %s) | %.1fs" % (row["v_120_zero_bias"], r.get("v_120_zero_bias", "")[:8], row["seconds"]), flush=True)
    new = run_batch(plan(14)[:3]); assert all("error" not in r for r in new), new
    write_rows(rows + new, Path(__file__).resolve().parents[1]/"data"/"smoke", "atlas_smoke")
    print("SMOKE OK: five atlas frames reproduced (largest visibility difference %.1e); three new frames evaluated: %s"
          % (worst, [(r["zone"], round(r["v_true"], 5), round(r["v_best_4subset"], 5)) for r in new]))


if "--smoke" in sys.argv:
    if __name__ == "__main__":
        smoke()
else:
    import modal

    app = modal.App("qutrit-atlas-expand")
    image = modal.Image.debian_slim(python_version="3.12").pip_install("numpy==2.2.6", "scipy==1.15.3", "clarabel==0.11.1")

    vol = modal.Volume.from_name("qutrit-atlas-expand", create_if_missing=True)

    @app.function(image=image, cpu=1, memory=4096, timeout=3600, max_containers=500, volumes={"/out": vol}, retries=2)
    def worker(batch_id, batch):
        """Each batch is written to the volume as soon as it is done; a batch already there is returned as is."""
        path = Path("/out/rows/%s.json" % batch_id)
        if path.exists():
            print("batch cached", batch_id, flush=True)
            return json.loads(path.read_text())
        t0 = time.time(); print("batch start", batch_id, len(batch), flush=True)
        out = run_batch(batch)
        path.parent.mkdir(parents=True, exist_ok=True); path.write_text(json.dumps(out)); vol.commit()
        print("batch done", batch_id, "%.0fs" % (time.time() - t0), "errors", sum("error" in r for r in out), flush=True)
        return out

    @app.function(image=image, volumes={"/out": vol}, timeout=1800)
    def collect(tag):
        vol.reload(); rows = []
        for f in sorted(Path("/out/rows").glob(tag + "-*.json")): rows.extend(json.loads(f.read_text()))
        return rows

    @app.local_entrypoint()
    def main(frames: int = 10000, batch: int = 20, collect_only: bool = False):
        """Results are stored in the Modal volume 'qutrit-atlas-expand' batch by batch. If this local process dies,
        rerun the same command: finished batches are read back, not recomputed. --collect-only just downloads."""
        tag = "f%d-b%d" % (frames, batch)
        jobs = plan(frames); batches = [jobs[k:k + batch] for k in range(0, len(jobs), batch)]
        ids = ["%s-%05d" % (tag, k) for k in range(len(batches))]
        outdir = Path(__file__).resolve().parents[1]/"data"; outdir.mkdir(parents=True, exist_ok=True)
        if not collect_only:
            done = 0
            try:
                for out in worker.map(ids, batches, order_outputs=False, return_exceptions=True):
                    if isinstance(out, Exception): print("batch failed:", repr(out)); continue
                    done += len(out); print("rows", done, "of", len(jobs), flush=True)
            except Exception as e:
                print("local side interrupted (%r); finished batches are safe in the volume. Rerun the same command to resume." % e)
        rows = collect.remote(tag)
        stem = "atlas_10k" if frames >= 10000 else "atlas_%d" % frames
        write_rows(rows, outdir, stem)
        ok = [r for r in rows if "error" not in r]
        print(json.dumps(dict(rows=len(rows), ok=len(ok), expected=len(jobs), min_v_true=min(r["v_true"] for r in ok), min_v_best_4subset=min(r["v_best_4subset"] for r in ok)), indent=1))
