"""Leakage ansatz with relabelling (floating point). Library: polar bases of the 84 ray triples and, optionally,
the 36 pair bases eig(P_i - P_j); every column may report any of the nine labels (so repeated-label patterns
are included). Feasibility at v: weights x[b,c,i] >= 0, sum_i x[b,c,i] = p_b, sum_b p_b = 1, and for each label
K_i N_i K_i <= ((1-v)/3) tr(N_i) K_i with N_i = sum_{b,c} x[b,c,i] Q_bc. Each 2x2 condition is a second-order cone."""
from itertools import combinations
import numpy as np, cvxpy as cp
TR = list(combinations(range(9), 3)); PR = list(combinations(range(9), 2))
def library(R, pairs=True, triples=True):
    out = []
    if triples:
        X = R[np.array(TR)]; D = abs(np.linalg.det(X))**2
        u, _, w = np.linalg.svd(X.transpose(0, 2, 1)); Z = u @ w                  # columns: polar basis
        out += [Z[t] for t in range(84) if D[t] > 1e-10]
    if pairs:
        for i, j in PR:
            H = np.outer(R[i], R[i].conj()) - np.outer(R[j], R[j].conj()); ev, V = np.linalg.eigh(H)
            if ev[2] > 1e-6: out.append(V)
    return np.array(out)
class Model:
    def __init__(self, nb):
        self.nb = nb; self.x = cp.Variable((nb*3, 9), nonneg=True); self.p = cp.Variable(nb, nonneg=True)
        self.tau = cp.Parameter(nonneg=True)
        self.a11 = cp.Parameter((9, nb*3)); self.a22 = cp.Parameter((9, nb*3)); self.re = cp.Parameter((9, nb*3)); self.im = cp.Parameter((9, nb*3))
        cons = [cp.sum(self.p) == 1, cp.sum(self.x, axis=1) == np.kron(np.eye(nb), np.ones((3, 1))) @ self.p]
        for i in range(9):
            xi = self.x[:, i]; t = cp.sum(xi)
            d1 = self.tau*t - self.a11[i] @ xi; d2 = self.tau*t - self.a22[i] @ xi
            cons.append(cp.SOC(d1 + d2, cp.hstack([2*(self.re[i] @ xi), 2*(self.im[i] @ xi), d1 - d2])))
        self.prob = cp.Problem(cp.Minimize(0), cons)
    def value(self, R, B, lo=0.5, hi=1.0, steps=16):
        Q = B.transpose(0, 2, 1).reshape(-1, 3)                                   # rows: column vectors q_{b,c}
        a11 = np.zeros((9, len(Q))); a22 = a11.copy(); re = a11.copy(); im = a11.copy()
        for i in range(9):
            q, _ = np.linalg.qr(np.c_[R[i], np.eye(3)]); basis = q[:, 1:]
            c = Q @ basis.conj()                                                  # components of q in psi_i^perp
            a11[i] = abs(c[:, 0])**2; a22[i] = abs(c[:, 1])**2; z = c[:, 0]*c[:, 1].conj(); re[i] = z.real; im[i] = z.imag
        self.a11.value, self.a22.value, self.re.value, self.im.value = a11, a22, re, im
        for _ in range(steps):
            v = (lo + hi)/2; self.tau.value = (1 - v)/3
            try: self.prob.solve(solver=cp.CLARABEL)
            except Exception: pass
            if self.prob.status in ("optimal", "optimal_inaccurate"): lo = v
            else: hi = v
        return lo
_models = {}
def value(R, pairs=True, triples=True):
    B = library(R, pairs, triples)
    if len(B) not in _models: _models[len(B)] = Model(len(B))
    return _models[len(B)].value(R, B)
if __name__ == "__main__":
    import json, time
    from pathlib import Path
    root = Path(__file__).resolve().parents[1]
    W = np.exp(2j*np.pi/3); f = np.array([0, 1, -1])/np.sqrt(2); Xs = np.roll(np.eye(3), 1, axis=0); Zm = np.diag([1, W, W*W])
    hesse = np.array([np.linalg.matrix_power(Xs, a) @ np.linalg.matrix_power(Zm, b) @ f for a in range(3) for b in range(3)])
    Y = np.load("leakage_low_frame.npy"); low = Y/np.linalg.norm(Y, axis=1)[:, None]
    rec = np.load(root/"qutrit-clock-84-test"/"reducible-limit"/"record_frame.npy")
    for name, R in (("Hesse", hesse), ("ansatz-failing frame", low), ("two-pair record", rec)):
        t = time.time()
        print("%-22s polar triples, relabelled: %.5f | + pair bases: %.5f | pair bases only: %.5f   (%.1fs)" % (name, value(R, False, True), value(R, True, True), value(R, True, False), time.time()-t), flush=True)
