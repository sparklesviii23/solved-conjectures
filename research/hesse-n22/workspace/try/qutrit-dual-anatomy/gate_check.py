"""Re-evaluates the joint-adversary breakers with the exact per-triple optimum C (floating point): is the weight broken for every UB?
Also reports the unrestricted lock value of the breaking set (it must stay >= 3/4 for Statement 2 to be untouched)."""
import sys, json, glob
import numpy as np, cvxpy as cp
from avg import *
from gate import weight, conf, A_live
from lock import Lock
def A_C_live(R, wt, live, rng, iters=80, tol=1e-9):
    n = len(R); Ts = triples(n); act = [q for q in range(len(Ts)) if wt[q] > 1e-15 and all(live[i] for i in Ts[q])]; lib = {q: [polar(R[list(Ts[q])].T)] for q in act}
    for it in range(iters):
        y = cp.Variable((n, 4)); z = cp.Variable(len(Ts)); cons = [cp.SOC(y[:, 0], y[:, 1:], axis=1), 2*cp.sum(y[:, 0]) == 1] + [y[i] == 0 for i in range(n) if not live[i]]
        for q in act:
            T = Ts[q]; F = feats(R, lib[q]); mu = 2*TAU*sum(y[i, 0] for i in T)
            for b in range(len(F)): cons.append(z[q] <= sum(F[b, a, T[a]] @ y[T[a]] for a in range(3)) - mu)
        pr = cp.Problem(cp.Maximize(sum(wt[q]*z[q] for q in act)), cons); pr.solve(solver=cp.CLARABEL); yv = np.array(y.value); Yh = lift(R, yv); true = 0.
        for q in act:
            T = Ts[q]; Ys = Yh[list(T)]; U = min([jacobi(U0, Ys) for U0 in [lib[q][0], lib[q][-1]] + [haar(rng) for _ in range(3)]], key=lambda U: loss(U, Ys))
            l = loss(U, Ys) - 2*TAU*sum(yv[i, 0] for i in T); true += wt[q]*l
            if l < z.value[q] - tol: lib[q].append(U)
        if pr.value - true < tol: break
    return float(true), yv
if __name__ == "__main__":
    rng = np.random.default_rng(2); L = Lock(7)
    for f in sorted(glob.glob("gate_joint_*.json")):
        for r in sorted(json.load(open(f)), key=lambda r: -r["A"])[:4]:
            if r["A"] <= 1e-6: continue
            R = conf(np.array(r["x"])); ks, wt, live = weight(R, r["key"]); ag = A_live(R, wt, live)[0]; ac, yv = A_C_live(R, wt, live, rng); v = L.best(R, lo=0.5, hi=1.0, steps=14)[0]
            print("w = %-8s | %-46s | kappa* %.4f | live rays %d | A(G1) %+.5f | A(C) %+.5f %s | unrestricted lock %.5f | mu of the breaking Y %s" % (r["key"], r["name"][:46], ks, live.sum(), ag, ac, "BROKEN FOR EVERY UB" if ac > 1e-6 else "survives with C", v, np.round(2*yv[:, 0], 3).tolist()), flush=True)
