"""Track 2 kill-test (floating point): minimise the seven-label lock value over seven-ray sets with kappa*(Q) <= cap.
argv: cap, evals."""
import sys, json, glob
import numpy as np
from lock import Lock, hesse
from kappa import kappa_star
CAP = float(sys.argv[1]) if len(sys.argv) > 1 else 2.0
def conf(x):
    X = (x[:21] + 1j*x[21:]).reshape(7, 3); n = np.linalg.norm(X, axis=1)
    return None if n.min() < 1e-6 else X/n[:, None]
def pk(R): return np.r_[R.real.ravel(), R.imag.ravel()]
def seeds(rng):
    g = lambda *s: rng.normal(size=s) + 1j*rng.normal(size=s); out = []
    six = []
    for f in sorted(glob.glob("../qutrit-k6-bridge-proof/killtest_*.json")):
        six += [r for r in json.load(open(f)) if r.get("v") is not None]
    six.sort(key=lambda r: r["v"])
    for r in six[:3]:
        x = np.array(r["x"]); R6 = (x[:18] + 1j*x[18:]).reshape(6, 3); out.append(("k6 minimiser %.4f + 1 ray" % r["v"], np.vstack([R6, g(1, 3)])))
    H = hesse(); out.append(("Hesse 7-subset", H[[0, 1, 2, 3, 4, 5, 6]])); out.append(("Hesse 7-subset (other)", H[[0, 1, 3, 4, 5, 7, 8]]))
    out.append(("rank 2 + 1", np.array([[1, 0, 0], [1, 1, 0], [1, -1, 0], [1, 1j, 0], [1, -1j, 0], [0.1, 0, 1], [0, 0.1, 1]], complex)))
    c = g(5, 3); out.append(("near-collision", c[[0, 0, 1, 1, 2, 3, 4]] + 0.03*g(7, 3)))
    out.append(("random", None))
    return out
def run(j):
    import cma
    rng = np.random.default_rng(7000 + j); name, R0 = seeds(np.random.default_rng(11))[j]; L = Lock(7)
    def f(x):
        R = conf(x)
        if R is None: return 9.
        kv = kappa_star(R)[0]
        if not np.isfinite(kv): return 9.
        if kv > CAP: return 2. + min(kv - CAP, 5.)
        return L.best(R, lo=0.5, hi=1.0, steps=12)[0]
    def feasible_start(rep):
        g = lambda *s: rng.normal(size=s) + 1j*rng.normal(size=s)
        for t in range(400):
            if R0 is None or t > 200:
                G = g(7, 3); w, V = np.linalg.eigh(G.conj().T @ G); X = G @ (V*w**-.5) @ V.conj().T + rng.uniform(0, 0.15)*g(7, 3)
            else:
                # blend the seed toward a tight seven-frame until the cap is met
                G = R0 + (0.02 if rep == 0 else 0.08)*g(7, 3); w, V = np.linalg.eigh(G.conj().T @ G); T = G @ (V*w**-.5) @ V.conj().T
                lam = min(1.0, t/60.0); X = (1 - lam)*G/np.linalg.norm(G, axis=1)[:, None] + lam*T/np.linalg.norm(T, axis=1)[:, None]
            s = pk(X)
            if f(s) < 2: return s
        return None
    best = (9., None)
    for rep in range(3):
        s = feasible_start(rep)
        if s is None: continue
        es = cma.CMAEvolutionStrategy(s, 0.06, {'seed': 100*j + rep + 1, 'verbose': -9, 'maxfevals': int(sys.argv[2]), 'popsize': 14}); es.optimize(f)
        if es.result.fbest < best[0]: best = (float(es.result.fbest), es.result.xbest.tolist())
    if best[1] is None: return dict(name=name, v=None)
    return dict(name=name, v=best[0], kstar=float(kappa_star(conf(np.array(best[1])))[0]), x=best[1])
if __name__ == "__main__":
    from multiprocessing import Pool
    n = len(seeds(np.random.default_rng(11)))
    with Pool(8) as p: out = p.map(run, range(n))
    for r in sorted(out, key=lambda r: r["v"] if r["v"] is not None else 9):
        print("cap %.2f  seed %-30s " % (CAP, r["name"]) + ("no feasible start" if r["v"] is None else "min seven-label lock value %.5f  (kappa* %.4f)" % (r["v"], r["kstar"])), flush=True)
    json.dump(out, open("k7_kill_%s.json" % sys.argv[1], "w"))
