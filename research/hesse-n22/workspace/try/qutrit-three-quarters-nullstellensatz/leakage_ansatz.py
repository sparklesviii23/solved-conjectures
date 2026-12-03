"""Sparse-certificate probe (floating point). Witness-independent multipliers on labelled bases amount to a
mixture N of labelled bases with kernel leakage  K_i N_i K_i <= ((1-v)/3) tr(N_i) K_i  for every label
(K_i = projector on ker E_i). Ansatz tested here: only the 84 polar bases of ray triples, intended labels,
free nonnegative weights. Reports the largest v the ansatz certifies on given rank-one equal-weight frames."""
import json, sys
from itertools import combinations
from pathlib import Path
import numpy as np, cvxpy as cp
TR = list(combinations(range(9), 3))
def ansatz_value(R):
    X = R[np.array(TR)]; u, _, w = np.linalg.svd(X.transpose(0, 2, 1)); Z = (u @ w).transpose(0, 2, 1)   # polar rows
    D = abs(np.linalg.det(X))**2
    blocks = [[] for _ in range(9)]
    for t, T in enumerate(TR):
        if D[t] < 1e-10: continue
        for k, i in enumerate(T):
            psi = R[i]; z = Z[t, k]; perp = z - psi*np.vdot(psi, z)             # component in ker E_i
            q, _ = np.linalg.qr(np.c_[psi, np.eye(3)]); basis = q[:, 1:]          # orthonormal basis of psi^perp
            c = basis.conj().T @ perp
            blocks[i].append((t, np.outer(c, c.conj())))
    p = cp.Variable(84, nonneg=True); tau = cp.Parameter(nonneg=True)
    cons = [cp.sum(p) == 1]
    for i in range(9):
        idx = [t for t, _ in blocks[i]]
        leak = sum(p[t]*M for t, M in blocks[i])
        cons.append(tau*cp.sum(p[idx])*np.eye(2) - leak >> 0)
    cons += [p[t] == 0 for t in range(84) if D[t] < 1e-10]
    prob = cp.Problem(cp.Minimize(0), cons)
    lo, hi = 0.0, 1.0
    for _ in range(22):
        v = (lo + hi)/2; tau.value = (1 - v)/3
        try: prob.solve(solver=cp.CLARABEL)
        except Exception: pass
        if prob.status in ("optimal", "optimal_inaccurate"): lo = v
        else: hi = v
    return lo
if __name__ == "__main__":
    W = np.exp(2j*np.pi/3); f = np.array([0, 1, -1])/np.sqrt(2); Xs = np.roll(np.eye(3), 1, axis=0); Zm = np.diag([1, W, W*W])
    hesse = np.array([np.linalg.matrix_power(Xs, a) @ np.linalg.matrix_power(Zm, b) @ f for a in range(3) for b in range(3)])
    root = Path(__file__).resolve().parents[1]
    def js(p): r = np.array(json.load(open(p))["rays"]); return (r[..., 0] + 1j*r[..., 1]).reshape(9, 3)
    frames = {"Hesse": hesse, "two-pair record": np.load(root/"qutrit-clock-84-test"/"reducible-limit"/"record_frame.npy"),
              "near-reducible leader": js(root/"qutrit-clock-84-test"/"search"/"reducible-best.json"),
              "squared-law counterexample frame": np.load(root/"qutrit-d2-global"/"candidate_three_pair.npy")}
    rng = np.random.default_rng(2); G = rng.normal(size=(9, 3)) + 1j*rng.normal(size=(9, 3))
    w, V = np.linalg.eigh(G.conj().T @ G); frames["random (weights not equal)"] = None
    for name, R in frames.items():
        if R is None: continue
        R = R/np.linalg.norm(R, axis=1, keepdims=True)
        print("%-34s polar-triple leakage ansatz certifies v up to %.5f" % (name, ansatz_value(R)), flush=True)
