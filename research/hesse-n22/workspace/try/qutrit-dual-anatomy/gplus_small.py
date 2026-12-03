"""Floating point: the joint adversary on rho for w = www D with G1+, restricted to k-ray sets (k = 4, 5, 6) with kappa* <= 2.
The k = 7 extremals have only five rays of positive kappa* weight, and rays of weight zero do not enter rho, so this is the sharper search.
Seeds: the live rays of the polished k = 7 extremals (padded/truncated) and random sets. argv: k, evals, procs."""
import sys, json
import numpy as np
from multiprocessing import Pool
from gplus import A_plus
from gate import weight, CAP
from kappa import kappa_star
K = int(sys.argv[1]); KEY = "www D"
def conf(x):
    X = (x[:3*K] + 1j*x[3*K:]).reshape(K, 3); n = np.linalg.norm(X, axis=1); return None if n.min() < 1e-6 else X/n[:, None]
def pk(R): return np.r_[R.real.ravel(), R.imag.ravel()]
def f(x):
    R = conf(x)
    if R is None: return 9.
    try:
        ks, wt, live = weight(R, KEY)
        if not np.isfinite(ks): return 9.
        if ks > CAP + 1e-6: return 2. + min(ks - CAP, 5.)
        return -A_plus(R, wt, live, rel=True)[0]
    except Exception: return 9.
def run(a):
    import cma
    j, EV = a; rng = np.random.default_rng(300 + j); g = lambda *s: rng.normal(size=s) + 1j*rng.normal(size=s); R0 = None
    pol = sorted(json.load(open("gplus_polish.json")), key=lambda r: -r["rho"])
    if j < 6:
        r = pol[j]; X = (np.array(r["x"])[:21] + 1j*np.array(r["x"])[21:]).reshape(7, 3); order = np.argsort(-np.array(r["w"])); R0 = X[order[:K]]
        if kappa_star(R0/np.linalg.norm(R0, axis=1)[:, None])[0] > CAP: R0 = None
    while R0 is None:
        G = g(K, 3); G = G/np.linalg.norm(G, axis=1)[:, None]
        if kappa_star(G)[0] <= CAP: R0 = G
    x0 = pk(R0/np.linalg.norm(R0, axis=1)[:, None]); f0 = f(x0); best = (f0, x0)
    for sig in (0.05, 0.01):
        es = cma.CMAEvolutionStrategy(best[1], sig, {'seed': 9 + j, 'verbose': -9, 'maxfevals': EV//2, 'popsize': 14}); es.optimize(f)
        if es.result.fbest < best[0]: best = (es.result.fbest, es.result.xbest)
    R = conf(np.array(best[1])); ks, w = kappa_star(R); w = np.maximum(w, 0)/w.sum()
    return dict(j=j, seed="k7 extremal" if j < 6 else "random", start=float(-f0), rho=float(-best[0]), kstar=float(ks), w=w.tolist(), x=np.array(best[1]).tolist())
if __name__ == "__main__":
    res = []
    with Pool(int(sys.argv[3])) as p:
        for r in p.imap_unordered(run, [(j, int(sys.argv[2])) for j in range(12)]):
            print("k = %d | seed %-11s | rho at seed %+.5f | max found %+.5f %s | kappa* %.4f | kappa* weights %s" % (K, r["seed"], r["start"], r["rho"], "BROKEN" if r["rho"] > 1e-7 else "", r["kstar"], np.round(r["w"], 3).tolist()), flush=True); res.append(r); json.dump(res, open("gplus_small_k%d.json" % K, "w"))
