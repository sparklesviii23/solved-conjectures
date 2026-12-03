"""Stage 2 (floating point): minimise the four-label lock value over four-ray configurations inside a candidate
region {max overlap amplitude <= t, min triple Gram determinant >= D}. argv: evals."""
import sys, json
import numpy as np
from lock import Lock, hesse
from sample4 import invariants
REG = [(0.50, 0.20), (0.55, 0.20), (0.55, 0.30), (0.50, 0.30), (0.50, 0.10), (0.60, 0.30)]
def run(j):
    import cma
    t, D = REG[j % len(REG)]; L4 = Lock(4); rng = np.random.default_rng(50+j)
    def conf(x):
        X = (x[:12] + 1j*x[12:]).reshape(4, 3); n = np.linalg.norm(X, axis=1)
        return None if n.min() < 1e-6 else X/n[:, None]
    def f(x):
        R = conf(x)
        if R is None: return 5.
        inv = invariants(R); pen = max(0, inv["tmax"] - t) + max(0, D - inv["dmin"])
        if pen > 0: return 2. + pen
        return L4.best(R, lo=0.4, hi=1.0, steps=13)[0]
    best = (9, None)
    for rep in range(3):
        while True:
            X = rng.normal(size=(4, 3)) + 1j*rng.normal(size=(4, 3)) if rep else hesse()[[0, 1, 3, 4]] + 0.05*(rng.normal(size=(4, 3)) + 1j*rng.normal(size=(4, 3)))
            x0 = np.r_[X.real.ravel(), X.imag.ravel()]
            if f(x0) < 2: break
        es = cma.CMAEvolutionStrategy(x0, 0.1, {'seed': 10*j+rep+1, 'verbose': -9, 'maxfevals': int(sys.argv[1]), 'popsize': 12}); es.optimize(f)
        if es.result.fbest < best[0]: best = (float(es.result.fbest), es.result.xbest.tolist())
    R = conf(np.array(best[1])); return dict(t=t, D=D, v=best[0], inv=invariants(R), x=best[1])
if __name__ == "__main__":
    from multiprocessing import Pool
    with Pool(4) as p: out = p.map(run, range(len(REG)))
    for r in out: print("region tmax <= %.2f, dmin >= %.2f: minimum four-label value %.5f  (at tmax %.4f, tmin %.4f, dmin %.4f, dmax %.4f)" % (r["t"], r["D"], r["v"], r["inv"]["tmax"], r["inv"]["tmin"], r["inv"]["dmin"], r["inv"]["dmax"]), flush=True)
    json.dump(out, open("region4.json", "w"))
