"""Part 2.1 (floating point): does a closed-form UB(T, Y) keep a positive margin against the adversary on Y, when the player
takes the best triple?   V(UB) = min over Y of max_T [ (1/12) mu_T - UB(T, Y) ]  at v = 3/4.
G1 (one exact Givens step in the best plane): the adversary's problem is convex, solved exactly as an SOCP.
DESC, CAY: nonconvex, CMA-ES from the G1 saddle Y, the uniform isotropic Y and a random Y.  argv: evals."""
import sys, json
import numpy as np, cvxpy as cp
from multiprocessing import Pool
from avg import *
EV = int(sys.argv[1]) if len(sys.argv) > 1 else 2000
def adv_G1(R):
    n = len(R); y = cp.Variable((n, 4)); s = cp.Variable(); cons = [cp.SOC(y[:, 0], y[:, 1:], axis=1), 2*cp.sum(y[:, 0]) == 1]
    for T in triples(n):
        mu = 2*TAU*sum(y[i, 0] for i in T)
        for e in g1_exprs(R, y, T): cons.append(s >= mu - e)
    pr = cp.Problem(cp.Minimize(s), cons); pr.solve(solver=cp.CLARABEL); return float(pr.value), np.array(y.value)
def to_y(z, n):
    z = z.reshape(n, 4); r = np.linalg.norm(z[:, 1:], axis=1); a = r + z[:, 0]**2; y = np.c_[a, z[:, 1:]]; return y/(2*a.sum())
def from_y(y): return np.c_[np.sqrt(np.maximum(y[:, 0] - np.linalg.norm(y[:, 1:], axis=1), 0)), y[:, 1:]].ravel()
def payoff(R, y, kind):
    Yh = lift(R, y); g = 2*TAU*y[:, 0]; return max(g[list(T)].sum() - ub_all(R, Yh, T)[kind] for T in triples(len(R)))
def work(a):
    import cma
    si, (name, R) = a; n = len(R); vg, yg = adv_G1(R); out = dict(name=name, G1=vg, polar=float(payoff(R, yg, "polar"))); rng = np.random.default_rng(si)
    for kind in ("DESC", "CAY"):
        best = 9.
        for st, (y0, sig) in enumerate(((yg, 0.03), (np.tile([1/(2*n), 0, 0, 0], (n, 1)), 0.05), (to_y(rng.normal(size=4*n), n), 0.1))):
            z0 = from_y(y0); z0 = z0/np.linalg.norm(z0); es = cma.CMAEvolutionStrategy(z0, sig, {'seed': 1 + 7*si + st, 'verbose': -9, 'maxfevals': EV, 'popsize': 16}); es.optimize(lambda z: payoff(R, to_y(z, n), kind)); best = min(best, es.result.fbest)
        out[kind] = float(best)
    return out
if __name__ == "__main__":
    res = []
    with Pool(4) as p:
        for r in p.imap(work, list(enumerate(sets()))):
            print("%-48s | V(G1) exact %+.5f | CMA lowest: DESC %+.5f  CAY %+.5f" % (r["name"], r["G1"], r["DESC"], r["CAY"]), flush=True); res.append(r); json.dump(res, open("ub_adv.json", "w"))
