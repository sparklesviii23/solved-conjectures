"""Step 1 (floating point): minimise the k-label lock value over k-ray sets with kappa*(Q) <= kappa
(mode 'star') or kappa_1(Q) <= kappa (mode 'one'). argv: k, mode, evals."""
import sys, json
import numpy as np
from lock import Lock, hesse
from kappa import kappa_star, kappa_one
K = int(sys.argv[1]); MODE = sys.argv[2]
GRID = [float(z) for z in sys.argv[4].split(',')] if len(sys.argv) > 4 else ([1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 4.5, 5.0] if K == 4 else [1.5, 2.0, 2.25, 2.5, 2.67, 3.0, 3.5, 4.0])
def conf(x):
    X = (x[:3*K] + 1j*x[3*K:]).reshape(K, 3); n = np.linalg.norm(X, axis=1)
    return None if n.min() < 1e-6 else X/n[:, None]
def run(j):
    import cma
    kap = GRID[j]; L = Lock(K); rng = np.random.default_rng(700 + 10*K + j + (int(sys.argv[5]) if len(sys.argv) > 5 else 0))
    kfun = (lambda R: kappa_star(R)[0]) if MODE == "star" else kappa_one
    def f(x):
        R = conf(x)
        if R is None: return 9.
        kv = kfun(R)
        if not np.isfinite(kv) or kv > kap: return 2. + min(kv - kap, 5.) if np.isfinite(kv) else 9.
        return L.best(R, lo=0.4, hi=1.0, steps=13)[0]
    best = (9., None)
    for rep in range(4 if K == 4 else 3):
        for _ in range(4000):
            if rep == 0 and K == 4: X = hesse()[[0, 1, 3, 4]] + 0.05*(rng.normal(size=(K, 3)) + 1j*rng.normal(size=(K, 3)))
            else:
                # near a tight k-frame: rows of a random isometry, then noise
                G = rng.normal(size=(K, 3)) + 1j*rng.normal(size=(K, 3)); w, V = np.linalg.eigh(G.conj().T @ G); X = G @ (V*w**-.5) @ V.conj().T
                X = X + rng.uniform(0, 0.3)*(rng.normal(size=(K, 3)) + 1j*rng.normal(size=(K, 3)))
            x0 = np.r_[X.real.ravel(), X.imag.ravel()]
            if f(x0) < 2: break
        else: continue
        es = cma.CMAEvolutionStrategy(x0, 0.1, {'seed': 100*j + rep + 1, 'verbose': -9, 'maxfevals': int(sys.argv[3]), 'popsize': 12}); es.optimize(f)
        if es.result.fbest < best[0]: best = (float(es.result.fbest), es.result.xbest.tolist())
    if best[1] is None: return dict(kappa=kap, v=None)
    R = conf(np.array(best[1])); return dict(kappa=kap, v=best[0], kstar=float(kappa_star(R)[0]), kone=float(kappa_one(R)), x=best[1])
if __name__ == "__main__":
    from multiprocessing import Pool
    with Pool(8) as p: out = p.map(run, range(len(GRID)))
    out.sort(key=lambda r: (r['kappa'], r['v'] if r['v'] is not None else 9))
    for r in out:
        print("k=%d %s <= %.2f: " % (K, "kappa*" if MODE == "star" else "kappa_1", r["kappa"]) + ("no start found" if r["v"] is None else "minimum lock value %.5f   (kappa* %.4f, kappa_1 %.4f at the minimiser)" % (r["v"], r["kstar"], r["kone"])), flush=True)
    json.dump(out, open("step1_k%d_%s%s.json" % (K, MODE, "_long" if len(sys.argv) > 4 else ""), "w"))
