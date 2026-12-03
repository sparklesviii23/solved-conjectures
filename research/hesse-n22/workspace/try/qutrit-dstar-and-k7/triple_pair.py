"""Track 1.2 (floating point): largest Gram determinant of a triple failing 3/4 with the explicit library
{polar basis + 3 pair bases}, weights and labels optimised.  argv: evals."""
import sys, json
import numpy as np
from lib56 import bases56
from pullback import library_value
from triple_threshold import conf, det3, polar_value
from lock import Lock
def val(R): return library_value(R, bases56(R))
def run(seed):
    import cma
    rng = np.random.default_rng(50 + seed)
    def f(x):
        R = conf(x)
        if R is None or det3(R) < 1e-6: return 9.
        v = val(R); return 1. + (v - 0.75) if v >= 0.75 else -det3(R)
    best = (0., None)
    for rep in range(2):
        if seed % 2 == 0:
            t = rng.uniform(0.62, 0.75); x0 = np.r_[np.array([[1, 0, 0], [t, np.sqrt(1 - t*t), 0], [0, 0, 1]]).ravel(), np.zeros(9)] + 0.02*rng.normal(size=18)
        else:
            for _ in range(500):
                x0 = rng.normal(size=18)
                if f(x0) < 0: break
        es = cma.CMAEvolutionStrategy(x0, 0.1, {'seed': 10*seed + rep + 1, 'verbose': -9, 'maxfevals': int(sys.argv[1]), 'popsize': 12}); es.optimize(f)
        if -es.result.fbest > best[0]: best = (-es.result.fbest, es.result.xbest.tolist())
    R = conf(np.array(best[1])); G = abs(R.conj() @ R.T)
    return dict(det=best[0], amps=sorted([float(G[0, 1]), float(G[0, 2]), float(G[1, 2])]), lib=float(val(R)), polar=float(polar_value(R)), unres=float(Lock(3).best(R, lo=0.3, hi=1, steps=20)[0]), x=best[1])
if __name__ == "__main__":
    from multiprocessing import Pool
    L = Lock(3)
    for t in (0.5, 0.6, 0.6063, 0.65, 0.7):
        R = np.array([[1, 0, 0], [t, np.sqrt(1 - t*t), 0], [0, 0, 1]], complex)
        print("pair overlap %.4f + orthogonal ray: det %.4f | polar %.5f | polar + 3 pair bases %.5f | unrestricted %.5f" % (t, 1 - t*t, polar_value(R), val(R), L.best(R, lo=0.3, hi=1, steps=20)[0]), flush=True)
    with Pool(4) as p: res = p.map(run, range(4))
    res.sort(key=lambda r: -r["det"])
    print("largest determinant failing 3/4 with polar + 3 pair bases:", [round(r["det"], 5) for r in res])
    b = res[0]; print("   extremal: amplitudes %s, library %.5f, polar %.5f, unrestricted %.5f" % (np.round(b["amps"], 4).tolist(), b["lib"], b["polar"], b["unres"]))
    json.dump(res, open("triple_pair.json", "w"))
