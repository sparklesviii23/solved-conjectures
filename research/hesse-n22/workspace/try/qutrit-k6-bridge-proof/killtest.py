"""Track B kill-test (floating point): minimise the six-label lock value over six-ray sets with kappa*(Q) <= cap,
seeded from earlier minimisers, Hesse six-subsets, flagged tetrahedron + 2, and rank-2 + 1 structures.
argv: cap, evals."""
import sys, json, glob
import numpy as np
from lock import Lock, hesse
from kappa import kappa_star
CAP = float(sys.argv[1])
def conf(x):
    X = (x[:18] + 1j*x[18:]).reshape(6, 3); n = np.linalg.norm(X, axis=1)
    return None if n.min() < 1e-6 else X/n[:, None]
def seeds():
    out = []
    for f in sorted(glob.glob("../qutrit-kappa-bridge/k6/step1_k6_star*.json")):
        for r in json.load(open(f)):
            if r.get("v") is not None: out.append(("prev %.2f/%.4f" % (r["kappa"], r["v"]), np.array(r["x"])))
    out.sort(key=lambda t: float(t[0].split("/")[1])); out = out[:4]
    H = hesse(); pk = lambda R: np.r_[R.real.ravel(), R.imag.ravel()]
    out.append(("Hesse line complement", pk(H[[3, 4, 5, 6, 7, 8]])))
    W = np.exp(2j*np.pi/3); tet = np.array([[1, 0, 0], [1/np.sqrt(3), np.sqrt(2/3), 0], [1/np.sqrt(3), np.sqrt(2/3)*W, 0], [1/np.sqrt(3), np.sqrt(2/3)*W*W, 0]])
    out.append(("flagged tetrahedron + 2", pk(np.vstack([tet, [[0, 0, 1]], [[0.3, 0.2, 1]]]))))
    out.append(("rank 2 + 1", pk(np.array([[1, 0, 0], [1, 1, 0], [1, -1, 0], [1, 1j, 0], [0.1, 0, 1], [0, 0.1, 1]], complex))))
    out.append(("random", None))
    return out
def run(j):
    import cma
    name, x0 = seeds()[j]; L = Lock(6); rng = np.random.default_rng(4000 + j)
    def f(x):
        R = conf(x)
        if R is None: return 9.
        kv = kappa_star(R)[0]
        if not np.isfinite(kv): return 9.
        if kv > CAP: return 2. + min(kv - CAP, 5.)
        return L.best(R, lo=0.4, hi=1.0, steps=13)[0]
    best = (9., None)
    for rep in range(3):
        for _ in range(3000):
            if x0 is None:
                G = rng.normal(size=(6, 3)) + 1j*rng.normal(size=(6, 3)); w, V = np.linalg.eigh(G.conj().T @ G); X = G @ (V*w**-.5) @ V.conj().T
                s = np.r_[X.real.ravel(), X.imag.ravel()] + 0.1*rng.normal(size=36)
            else:
                R = conf(x0); s = np.r_[R.real.ravel(), R.imag.ravel()] + (0.0 if rep == 0 else 0.05)*rng.normal(size=36)
            if f(s) < 2: break
            # pull toward a tight six-frame until the cap is met
            x0 = None if x0 is None else x0 + 0.1*rng.normal(size=36)
        else: continue
        es = cma.CMAEvolutionStrategy(s, 0.06, {'seed': 100*j + rep + 1, 'verbose': -9, 'maxfevals': int(sys.argv[2]), 'popsize': 14}); es.optimize(f)
        if es.result.fbest < best[0]: best = (float(es.result.fbest), es.result.xbest.tolist())
    if best[1] is None: return dict(name=name, v=None)
    return dict(name=name, v=best[0], kstar=float(kappa_star(conf(np.array(best[1])))[0]), x=best[1])
if __name__ == "__main__":
    from multiprocessing import Pool
    n = len(seeds())
    with Pool(8) as p: out = p.map(run, range(n))
    for r in sorted(out, key=lambda r: r["v"] if r["v"] is not None else 9):
        print("cap %.3f  seed %-26s " % (CAP, r["name"]) + ("no feasible start" if r["v"] is None else "min six-label lock value %.5f  (kappa* %.4f)" % (r["v"], r["kstar"])), flush=True)
    json.dump(out, open("killtest_%s.json" % sys.argv[1], "w"))
