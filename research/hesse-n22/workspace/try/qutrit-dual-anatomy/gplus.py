"""G1+ (floating point): closed-form bound = best single exact Givens step from any of four Y-independent start bases of the triple:
the polar basis and the three anchored bases (u = psi_i exactly, Lowdin pair of the other two rays projected to the complement).
Still a minimum of functions concave in Y, so averages with geometry-only weights are maximised exactly (SOCP).
  gplus.py check               values at the saved G1 breakers and at the 13 hard sets, weights www D, www D^2
  gplus.py joint <weight> <evals> <procs> [rel]   joint adversary (rel: scale-free margin rho) over (Q7, Y), kappa* <= 2"""
import sys, json, glob
import numpy as np, cvxpy as cp
from multiprocessing import Pool
from avg import *
from gate import weight, conf, pk, CAP
from kappa import kappa_star
def lowdin(M): w, V = np.linalg.eigh(M.conj().T @ M); return M @ (V*w**-.5) @ V.conj().T
def starts(R, T):
    out = [polar(R[list(T)].T)]
    for s in range(3):
        i, j, k = T[s], T[(s+1) % 3], T[(s+2) % 3]; V = perp_basis(R[i]); c = V.conj().T @ np.c_[R[j], R[k]]
        if abs(np.linalg.det(c)) < 1e-9: continue
        P = V @ lowdin(c/np.linalg.norm(c, axis=0)); U = np.zeros((3, 3), complex); U[:, s] = R[i]; U[:, (s+1) % 3] = P[:, 0]; U[:, (s+2) % 3] = P[:, 1]; out.append(U)
    return out
PAULIS = [np.eye(2), np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.array([[1, 0], [0, -1]])]
def exprs_from(R, y, T, U, V):
    F = feats(R, [U])[0]; lin = [F[a, T[a]] @ y[T[a]] for a in range(3)]; ex = []
    def comp(W, k):
        c = V[k].conj().T @ W; Hs = [c.conj().T @ m @ c for m in PAULIS]
        return (np.array([(h[0, 0] + h[1, 1]).real/2 for h in Hs]), np.array([h[0, 1].real for h in Hs]), np.array([h[0, 1].imag for h in Hs]), np.array([(h[0, 0] - h[1, 1]).real/2 for h in Hs]))
    for a, b in ((0, 1), (0, 2), (1, 2)):
        W = U[:, [a, b]]; ca = comp(W, a); cb = comp(W, b); o = 3 - a - b
        ex.append(lin[o] + (ca[0] @ y[T[a]] + cb[0] @ y[T[b]]) - cp.norm(cp.hstack([ca[k] @ y[T[a]] - cb[k] @ y[T[b]] for k in (1, 2, 3)]), 2))
    return ex
def A_plus(R, wt, live, rel=False):
    """rel=False: max of sum_T w (UB - tau mu_T) with sum tr Y = 1.  rel=True: scale-free margin rho = max of sum_T w UB / sum_T w tau mu_T - 1
    (normalisation sum_T w tau mu_T = 1); the weight passes iff rho <= 0, and rho has no trivial plateau at 0."""
    n = len(R); Ts = triples(n); y = cp.Variable((n, 4)); z = cp.Variable(len(Ts)); cons = [cp.SOC(y[:, 0], y[:, 1:], axis=1)] + [y[i] == 0 for i in range(n) if not live[i]]
    cons.append(sum(wt[q]*2*TAU*sum(y[i, 0] for i in T) for q, T in enumerate(Ts) if wt[q] > 1e-15 and all(live[i] for i in T)) == 1 if rel else 2*cp.sum(y[:, 0]) == 1)
    for q, T in enumerate(Ts):
        if wt[q] <= 1e-15 or not all(live[i] for i in T): cons.append(z[q] == 0); continue
        mu = 2*TAU*sum(y[i, 0] for i in T); V = [perp_basis(R[i]) for i in T]
        for U in starts(R, T):
            for e in exprs_from(R, y, T, U, V): cons.append(z[q] <= e - mu)
    pr = cp.Problem(cp.Maximize(wt @ z), cons); pr.solve(solver=cp.CLARABEL); return float(pr.value), np.array(y.value)
REL = len(sys.argv) > 5 and sys.argv[5] == "rel"
def joint(a):
    import cma
    j, key, EV = a; S = sets(); rng = np.random.default_rng(900 + j); extra = []
    for f in sorted(glob.glob("gate_joint_www_D*.json")): extra += [("G1 breaker " + r["name"][:30], conf(np.array(r["x"]))) for r in json.load(open(f)) if r["A"] > 1e-6]
    S = S + extra
    if j < len(S): name, R0 = S[j]
    else:
        name = "random %d" % j
        while True:
            G = rng.normal(size=(7, 3)) + 1j*rng.normal(size=(7, 3)); R0 = G/np.linalg.norm(G, axis=1)[:, None]
            if kappa_star(R0)[0] <= CAP: break
    def f(x):
        R = conf(x)
        if R is None: return 9.
        try:
            ks, wt, live = weight(R, key)
            if not np.isfinite(ks): return 9.
            if ks > CAP + 1e-6: return 2. + min(ks - CAP, 5.)
            return -A_plus(R, wt, live, rel=REL)[0]
        except Exception: return 9.
    x0 = pk(R0); f0 = f(x0); best = (f0, x0)
    es = cma.CMAEvolutionStrategy(x0, 0.03, {'seed': 5 + j, 'verbose': -9, 'maxfevals': EV, 'popsize': 12}); es.optimize(f)
    if es.result.fbest < best[0]: best = (es.result.fbest, es.result.xbest)
    R = conf(np.array(best[1])); return dict(name=name, key=key, start=float(-f0), A=float(-best[0]), kstar=float(kappa_star(R)[0]), x=np.array(best[1]).tolist())
if __name__ == "__main__":
    if sys.argv[1] == "check":
        import time
        for key in ("www D", "www D^2"):
            for name, R in sets():
                t = time.time(); ks, wt, live = weight(R, key); print("w = %-8s | %-48s | A(G1+) %+.5f  (%.1fs)" % (key, name[:48], A_plus(R, wt, live)[0], time.time() - t), flush=True)
        for r in json.load(open("gate_joint_www_D.json")):
            if r["A"] > 1e-6: R = conf(np.array(r["x"])); ks, wt, live = weight(R, "www D"); print("G1 breaker (A(G1) %+.5f) %-40s | A(G1+) %+.5f" % (r["A"], r["name"][:40], A_plus(R, wt, live)[0]), flush=True)
    else:
        key = sys.argv[2]; EV = int(sys.argv[3]); tag = key.replace(" ", "_").replace("^", ""); res = []
        with Pool(int(sys.argv[4]) if len(sys.argv) > 4 else 6) as p:
            for r in p.imap_unordered(joint, [(j, key, EV) for j in range(20)]):
                print("w = %-8s G1+ | seed %-48s | at seed %+.5f | max found %+.5f (kappa* %.4f) %s" % (key, r["name"], r["start"], r["A"], r["kstar"], "BROKEN" if r["A"] > 1e-6 else ""), flush=True); res.append(r); json.dump(res, open("gplus_joint_%s%s.json" % (tag, "_rel" if REL else ""), "w"))
