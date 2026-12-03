"""Track 1.2 (floating point): the largest Gram determinant of a triple that fails the three-label lock at 3/4.
(a) polar basis only: fails iff min_i d_i^2 < 11/12 (proved sharp threshold D* = 7889/11264 in ../qutrit-ramsey-harmonic).
(b) unrestricted three-label lock.  argv: evals."""
import sys, json
import numpy as np
from lock import Lock
def conf(x):
    X = (x[:9] + 1j*x[9:]).reshape(3, 3); n = np.linalg.norm(X, axis=1)
    return None if n.min() < 1e-6 else X/n[:, None]
def det3(R): return abs(np.linalg.det(R))**2
def polar_value(R):
    u, _, w = np.linalg.svd(R.T); P = u @ w; return 3*min(abs(np.vdot(R[i], P[:, i]))**2 for i in range(3)) - 2
def run(seed):
    import cma
    L = Lock(3); rng = np.random.default_rng(seed)
    def f_unres(x):
        R = conf(x)
        if R is None: return 9.
        v = L.best(R, lo=0.5, hi=1.0, steps=13)[0]
        return 1. + (v - 0.75) if v >= 0.75 else -det3(R)
    def f_polar(x):
        R = conf(x)
        if R is None: return 9.
        v = polar_value(R)
        return 1. + (v - 0.75) if v >= 0.75 else -det3(R)
    out = {}
    for name, f in (("polar", f_polar), ("unrestricted", f_unres)):
        best = (0., None)
        for rep in range(3):
            for _ in range(2000):
                x0 = rng.normal(size=18)
                if f(x0) < 0: break
            es = cma.CMAEvolutionStrategy(x0, 0.2, {'seed': 10*seed + rep + 1, 'verbose': -9, 'maxfevals': int(sys.argv[1]), 'popsize': 14}); es.optimize(f)
            if -es.result.fbest > best[0]: best = (-es.result.fbest, es.result.xbest.tolist())
        R = conf(np.array(best[1])); G = abs(R.conj() @ R.T); tp = (R[0].conj() @ R[1])*(R[1].conj() @ R[2])*(R[2].conj() @ R[0])
        out[name] = dict(det=best[0], amps=[float(G[0, 1]), float(G[0, 2]), float(G[1, 2])], phase=float(np.angle(tp)), polar=float(polar_value(R)), unres=float(L.best(R, lo=0.3, hi=1, steps=20)[0]), x=best[1])
    return out
if __name__ == "__main__":
    from multiprocessing import Pool
    with Pool(6) as p: res = p.map(run, range(6))
    for name in ("polar", "unrestricted"):
        rows = sorted((r[name] for r in res), key=lambda r: -r["det"])
        print("largest determinant of a triple failing 3/4 with %-12s: %s" % (name, [round(r["det"], 5) for r in rows]))
        b = rows[0]; print("   extremal triple: amplitudes %s, Bargmann phase %.4f rad, polar value %.5f, unrestricted value %.5f" % (np.round(sorted(b["amps"]), 4).tolist(), b["phase"], b["polar"], b["unres"]))
    print("proved polar threshold 7889/11264 = %.5f" % (7889/11264))
    json.dump(res, open("triple_threshold.json", "w"))
