"""Falsification gate (floating point) for geometry-only averaging weights with the closed-form bound G1.
A_live(Q) = max over Y supported on rays with positive kappa* weight (sum tr Y = 1) of sum_T w(T) (G1(T, Y) - (1/12) mu_T), exact SOCP.
(Triples through a zero-weight ray carry no weight, so the unrestricted maximum is max(0, A_live): the weight passes iff A_live <= 0.)
  gate.py joint <weight> <evals>   CMA-ES over seven-ray sets with kappa* <= 2, maximising A_live
  gate.py atlas <weight> [stride]  every atlas frame, every seven-subset with inherited condition number <= 2: polar bound first, G1 where polar fails"""
import sys, json
from itertools import combinations
import numpy as np, cvxpy as cp
from multiprocessing import Pool
from avg import *
from kappa import kappa_star
CAP = 2.0
def weight(R, key):
    ks, w = kappa_star(R); w = np.maximum(w, 0); w = w/w.sum(); Ts = triples(len(R)); D = np.array([detT(R, T) for T in Ts]); www = np.array([w[i]*w[j]*w[k] for i, j, k in Ts])
    v = {"D^2": D**2, "D^3": D**3, "www D": www*D, "www D^2": www*D**2, "www D^3": www*D**3, "D": D}[key]
    live = (w > 1e-6) if "www" in key else np.ones(len(R), bool)
    return ks, v/v.sum(), live
def A_live(R, wt, live, kind="G1"):
    n = len(R); Ts = triples(n); y = cp.Variable((n, 4)); z = cp.Variable(len(Ts)); cons = [cp.SOC(y[:, 0], y[:, 1:], axis=1), 2*cp.sum(y[:, 0]) == 1]
    for i in range(n):
        if not live[i]: cons.append(y[i] == 0)
    for q, T in enumerate(Ts):
        if wt[q] <= 1e-15 or not all(live[i] for i in T): cons.append(z[q] == 0); continue
        mu = 2*TAU*sum(y[i, 0] for i in T)
        for e in g1_exprs(R, y, T): cons.append(z[q] <= e - mu)
    pr = cp.Problem(cp.Maximize(wt @ z), cons); pr.solve(solver=cp.CLARABEL)
    return float(pr.value), np.array(y.value)
def A_polar_live(R, wt, live):
    n = len(R); Ts = triples(n); best = -9
    for i in range(n):
        if not live[i]: continue
        V = perp_basis(R[i]); M = np.zeros((2, 2), complex)
        for q, T in enumerate(Ts):
            if i in T and wt[q] > 0: u = polar(R[list(T)].T)[:, T.index(i)]; c = V.conj().T @ u; M += wt[q]*(np.outer(c, c.conj()) - TAU*np.eye(2))
        best = max(best, np.linalg.eigvalsh(M)[-1])
    return best
def conf(x):
    X = (x[:21] + 1j*x[21:]).reshape(7, 3); n = np.linalg.norm(X, axis=1); return None if n.min() < 1e-6 else X/n[:, None]
def pk(R): return np.r_[R.real.ravel(), R.imag.ravel()]
def joint(a):
    import cma
    j, key, EV = a; S = sets(); rng = np.random.default_rng(900 + j)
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
            return -A_live(R, wt, live)[0]
        except Exception: return 9.
    x0 = pk(R0); f0 = f(x0); best = (f0, x0)
    es = cma.CMAEvolutionStrategy(x0, 0.03, {'seed': 5 + j, 'verbose': -9, 'maxfevals': EV, 'popsize': 12}); es.optimize(f)
    if es.result.fbest < best[0]: best = (es.result.fbest, es.result.xbest)
    R = conf(np.array(best[1])); return dict(name=name, key=key, start=float(-f0), A=float(-best[0]), kstar=float(kappa_star(R)[0]), x=np.array(best[1]).tolist())
def atlas_one(a):
    fid, zone, Y, key = a; R9 = Y/np.linalg.norm(Y, axis=1)[:, None]; out = []
    from atlas_frames import subsets7
    for kap, keep in subsets7(Y):
        R = R9[keep]
        try:
            ks, wt, live = weight(R, key); ap = A_polar_live(R, wt, live); ag = ap if ap <= 0 else A_live(R, wt, live)[0]
        except Exception as e: ap = ag = float("nan")
        out.append((fid, zone, keep, float(kap), float(ap), float(ag)))
    return out
if __name__ == "__main__":
    mode, key = sys.argv[1], sys.argv[2]; tag = key.replace(" ", "_").replace("^", "")
    if mode == "joint":
        EV = int(sys.argv[3]); jobs = [(j, key, EV) for j in range(16)]; res = []
        with Pool(int(sys.argv[4]) if len(sys.argv) > 4 else 6) as p:
            for r in p.imap_unordered(joint, jobs):
                print("w = %-8s | seed %-48s | A_live at seed %+.5f | max found %+.5f (kappa* %.4f) %s" % (key, r["name"], r["start"], r["A"], r["kstar"], "BROKEN" if r["A"] > 1e-6 else ""), flush=True); res.append(r); json.dump(res, open("gate_joint_%s.json" % tag, "w"))
    else:
        from atlas_frames import atlas
        stride = int(sys.argv[3]) if len(sys.argv) > 3 else 1; jobs = [(fid, zone, Y, key) for i, (fid, zone, Y, v, d) in enumerate(atlas()) if i % stride == 0]; rows = []
        with Pool(int(sys.argv[4]) if len(sys.argv) > 4 else 6) as p:
            for k, out in enumerate(p.imap_unordered(atlas_one, jobs, chunksize=8)):
                rows += out
                if k % 500 == 499: print("  %d frames, %d subsets, polar fails %d, G1 fails %d, worst G1 %+.5f" % (k + 1, len(rows), sum(r[4] > 1e-7 for r in rows), sum(r[5] > 1e-7 for r in rows), max(r[5] for r in rows if r[5] == r[5])), flush=True)
        ok = [r for r in rows if r[5] == r[5]]; bad = [r for r in ok if r[5] > 1e-7]; frames_all_pass = {}
        for r in ok: frames_all_pass[r[0]] = frames_all_pass.get(r[0], False) or r[5] <= 1e-7
        print("w = %s: %d frames, %d seven-subsets with inherited kappa <= 2 (%d solver errors) | polar bound passes %d | G1 fails on %d subsets | worst G1 value %+.5f | frames with no passing subset: %d" % (key, len(jobs), len(rows), len(rows) - len(ok), sum(r[4] <= 1e-7 for r in ok), len(bad), max(r[5] for r in ok), sum(not v for v in frames_all_pass.values())))
        zc = {}
        for r in bad: zc[r[1]] = zc.get(r[1], 0) + 1
        print("   failures by zone:", zc); json.dump(dict(key=key, bad=sorted(bad, key=lambda r: -r[5])[:200], n=len(rows)), open("gate_atlas_%s.json" % tag, "w"))
