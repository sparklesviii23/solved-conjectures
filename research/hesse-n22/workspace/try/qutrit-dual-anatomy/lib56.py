"""Explicit 56-basis library on seven rays (floating point): polar bases of the 35 triples and the 21 pair bases
(Lowdin pair in the span of two rays + the normal). Weights and labels optimised by the leakage program (library_value).
argv: 'fixed' -> Hesse 7-subsets and kill-test minimisers;  'adv' cap evals -> adversarial minimisation under kappa* <= cap."""
import sys, json, time
from itertools import combinations
import numpy as np
from lock import Lock, hesse
from kappa import kappa_star
from pullback import library_value, polar
def unit(X): return X/np.linalg.norm(X, axis=1)[:, None]
def bases56(R, pairs=True):
    out = [polar(R[list(T)].T) for T in combinations(range(len(R)), 3)]
    if pairs:
        for i, j in combinations(range(len(R)), 2):
            n = np.cross(R[i], R[j]).conj(); nn = np.linalg.norm(n)
            if nn < 1e-9: continue
            n = n/nn; M = np.c_[R[i], R[j]]; w, V = np.linalg.eigh(M.conj().T @ M); out.append(np.c_[M @ (V*w**-.5) @ V.conj().T, n])
    return out
def conf(x):
    X = (x[:21] + 1j*x[21:]).reshape(7, 3); n = np.linalg.norm(X, axis=1)
    return None if n.min() < 1e-6 else X/n[:, None]
def report(name, R):
    L = Lock(7); ks = kappa_star(R)[0]; t = time.time()
    a = library_value(R, bases56(R)); dt = time.time() - t; b = library_value(R, bases56(R, pairs=False)); u = L.best(R, lo=0.5, hi=1.0, steps=16)[0]
    print("%-44s kappa* %.4f | unrestricted %.5f | 56 bases %.5f | 35 polar only %.5f  (%.1fs)" % (name, ks, u, a, b, dt), flush=True)
    return dict(name=name, kstar=float(ks), unrestricted=float(u), lib56=float(a), polar35=float(b))
CAP = 2.0   # (copy for qutrit-dual-anatomy: command-line parsing at import removed)
def adv(j):
    import cma
    rng = np.random.default_rng(900 + j); g = lambda *s: rng.normal(size=s) + 1j*rng.normal(size=s); H = hesse()
    def f(x):
        R = conf(x)
        if R is None: return 9.
        kv = kappa_star(R)[0]
        if not np.isfinite(kv): return 9.
        if kv > CAP: return 2. + min(kv - CAP, 5.)
        return library_value(R, bases56(R))
    for t in range(300):
        if j % 2 == 0: G = H[[0, 1, 2, 3, 4, 5, 6] if j % 4 == 0 else [0, 1, 3, 4, 5, 7, 8]] + 0.05*g(7, 3); X = unit(G)
        else: G = g(7, 3); w, V = np.linalg.eigh(G.conj().T @ G); X = unit(G @ (V*w**-.5) @ V.conj().T + rng.uniform(0, 0.1)*g(7, 3))
        s = np.r_[X.real.ravel(), X.imag.ravel()]
        if kappa_star(X)[0] <= CAP*0.999: break
    else: return dict(j=j, v=None)
    es = cma.CMAEvolutionStrategy(s, 0.05, {'seed': j + 1, 'verbose': -9, 'maxfevals': int(sys.argv[3]), 'popsize': 12}); es.optimize(f)
    R = conf(es.result.xbest); return dict(j=j, v=float(es.result.fbest), kstar=float(kappa_star(R)[0]), unrestricted=float(Lock(7).best(R, lo=0.5, hi=1.0, steps=16)[0]), x=es.result.xbest.tolist())
if __name__ == "__main__":
    if sys.argv[1] == "fixed":
        H = hesse(); out = [report("Hesse 7-subset {0..6}", H[:7]), report("Hesse 7-subset {0,1,3,4,5,7,8}", H[[0, 1, 3, 4, 5, 7, 8]])]
        for cap in ("2.0", "2.5"):
            try:
                for r in json.load(open("k7_kill_%s.json" % cap)):
                    if r.get("v") is not None: out.append(report("kill-test cap %s: %s" % (cap, r["name"]), conf(np.array(r["x"]))))
            except FileNotFoundError: print("no k7_kill_%s.json yet" % cap)
        json.dump(out, open("lib56_fixed.json", "w"))
    else:
        from multiprocessing import Pool
        with Pool(8) as p: out = p.map(adv, range(8))
        for r in sorted(out, key=lambda r: r["v"] if r["v"] is not None else 9):
            print("cap %.2f start %d: " % (CAP, r["j"]) + ("no feasible start" if r["v"] is None else "min 56-basis value %.5f (kappa* %.4f, unrestricted there %.5f)" % (r["v"], r["kstar"], r["unrestricted"])), flush=True)
        json.dump(out, open("lib56_adv_%s.json" % sys.argv[2], "w"))
