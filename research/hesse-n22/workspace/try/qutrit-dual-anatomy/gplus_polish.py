"""Polish (floating point): restart the joint adversary on the scale-free margin rho from the worst points found so far
(gplus_joint_www_D_rel.json), small step, more evaluations. argv: evals, procs."""
import sys, json
import numpy as np
from multiprocessing import Pool
from gplus import A_plus
from gate import weight, conf, pk, CAP
from kappa import kappa_star
from lock import Lock
KEY = "www D"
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
    j, x0, sig, EV = a; x0 = np.array(x0); f0 = f(x0); best = (f0, x0)
    es = cma.CMAEvolutionStrategy(x0, sig, {'seed': 77 + j, 'verbose': -9, 'maxfevals': EV, 'popsize': 14}); es.optimize(f)
    if es.result.fbest < best[0]: best = (es.result.fbest, es.result.xbest)
    R = conf(np.array(best[1])); ks, w = kappa_star(R); w = np.maximum(w, 0)/w.sum(); v = Lock(7).best(R, lo=0.5, hi=1.0, steps=14)[0]
    D = sorted(abs(np.linalg.det(R[list(T)].T))**2 for T in __import__("itertools").combinations(range(7), 3))
    return dict(j=j, start=float(-f0), rho=float(-best[0]), kstar=float(ks), w=w.tolist(), lock=float(v), Dmin=D[0], Dmax=D[-1], x=np.array(best[1]).tolist())
if __name__ == "__main__":
    EV = int(sys.argv[1]); rows = sorted(json.load(open("gplus_joint_www_D_rel.json")), key=lambda r: -r["A"])[:6]
    jobs = [(2*k + s, r["x"], (0.006, 0.02)[s], EV) for k, r in enumerate(rows) for s in range(2)]; res = []
    with Pool(int(sys.argv[2])) as p:
        for r in p.imap_unordered(run, jobs):
            print("polish %2d | rho at start %+.5f | max found %+.5f %s | kappa* %.4f | kappa* weights %s | D_T %.3f..%.3f | unrestricted lock %.5f" % (r["j"], r["start"], r["rho"], "BROKEN" if r["rho"] > 1e-7 else "", r["kstar"], np.round(r["w"], 3).tolist(), r["Dmin"], r["Dmax"], r["lock"]), flush=True); res.append(r); json.dump(res, open("gplus_polish.json", "w"))
