"""Part 2.2, Y-dependent weights (floating point, local search: a positive value found is a counterexample, a non-positive
maximum is only evidence).   B(Y) = sum_T w(T, Y) (UB(T, Y) - (1/12) mu_T) / sum_T w(T, Y),  maximised over Y by CMA-ES.
argv: evals."""
import sys, json
import numpy as np
from multiprocessing import Pool
from avg import *
from ub_adv import to_y, from_y
EV = int(sys.argv[1]) if len(sys.argv) > 1 else 1500
YW = {"mu mu mu": lambda m, w, D: m[0]*m[1]*m[2], "mu mu mu D": lambda m, w, D: m[0]*m[1]*m[2]*D, "mu mu mu D^2": lambda m, w, D: m[0]*m[1]*m[2]*D*D,
      "(mu+mu+mu) www D": lambda m, w, D: (m[0] + m[1] + m[2])*w[0]*w[1]*w[2]*D, "(mu+mu+mu) www D^2": lambda m, w, D: (m[0] + m[1] + m[2])*w[0]*w[1]*w[2]*D*D}
def ubC(R, Yh, T):
    Ys = Yh[list(T)]; return loss(jacobi(polar(R[list(T)].T), Ys), Ys)
def B(R, y, wk, kind, w, D, Ts):
    Yh = lift(R, y); mu = 2*y[:, 0]; num = den = 0.
    for q, T in enumerate(Ts):
        wt = YW[wk]([mu[i] for i in T], [w[i] for i in T], D[q])
        if wt <= 0: continue
        ub = ubC(R, Yh, T) if kind == "C" else ub_all(R, Yh, T)[kind]; num += wt*(ub - TAU*sum(mu[i] for i in T)); den += wt
    return num/den if den > 0 else 0.
def work(a):
    import cma
    si, (name, R) = a; n = len(R); W, w, D = geo_weights(R); Ts = triples(n); rng = np.random.default_rng(100 + si); out = dict(name=name)
    try: ysad = np.array([r for r in json.load(open("anatomy.json")) if r["name"] == name][0]["y"])
    except Exception: ysad = None
    for wk in YW:
        for kind in ("G1", "C"):
            best = -9.; starts = [(np.tile([1/(2*n), 0, 0, 0], (n, 1)), 0.05), (to_y(rng.normal(size=4*n), n), 0.15)] + ([(ysad, 0.03)] if ysad is not None else [])
            for st, (y0, sig) in enumerate(starts):
                z0 = from_y(y0); z0 = z0/np.linalg.norm(z0); es = cma.CMAEvolutionStrategy(z0, sig, {'seed': 3 + 11*si + st, 'verbose': -9, 'maxfevals': EV, 'popsize': 16}); es.optimize(lambda z: -B(R, to_y(z, n), wk, kind, w, D, Ts)); best = max(best, -es.result.fbest)
            out[wk + " | " + kind] = float(best)
    return out
if __name__ == "__main__":
    res = []
    with Pool(4) as p:
        for r in p.imap(work, list(enumerate(sets()))):
            print("=== " + r["name"]); res.append(r); json.dump(res, open("yw.json", "w"))
            for wk in YW: print("    w = %-20s  max found: B(G1) %+.5f | B(C) %+.5f  -> %s" % (wk, r[wk + " | G1"], r[wk + " | C"], "not broken (G1)" if r[wk + " | G1"] <= 1e-7 else ("not broken with C only" if r[wk + " | C"] <= 1e-7 else "BROKEN even with C")), flush=True)
