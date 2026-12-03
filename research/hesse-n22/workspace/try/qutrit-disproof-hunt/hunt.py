"""Adversarial search (floating point) for a qutrit POVM with unrestricted projective threshold below t_3.
argv: evals. Families: rank-one with n outcomes (arbitrary weights), and rank<=2 effects built by merging rows."""
import sys, json
import numpy as np
from full_sdp import *
T3 = (1+4*np.cos(np.pi/9))/6
JOBS = [("rank1", 9, "random"), ("rank1", 9, "hesse"), ("rank1", 9, "clustered"), ("rank1", 9, "real"),
        ("rank1", 7, "random"), ("rank1", 8, "random"), ("rank1", 10, "hesse+1"), ("rank1", 12, "random"),
        ("rank2", 9, "random"), ("rank2", 6, "random"), ("rank1", 6, "random"), ("rank1", 10, "random"),
        ("rank1", 9, "weights"), ("rank1", 5, "random"), ("rank2", 7, "random"), ("rank1", 11, "random")]
def effects(x, mode, n, m):
    X = (x[:3*m] + 1j*x[3*m:]).reshape(m, 3)
    try: E = povm_from_rows(X)
    except Exception: return None
    if mode == "rank2": E = E.reshape(n, 2, 3, 3).sum(axis=1)
    return E
def run(j):
    import cma
    mode, n, kind = JOBS[j]; m = 2*n if mode == "rank2" else n
    rng = np.random.default_rng(100+j); g = lambda *s: rng.normal(size=s) + 1j*rng.normal(size=s)
    if kind == "hesse": X = hesse_rows() + 0.1*g(9, 3)
    elif kind == "hesse+1": X = np.vstack([hesse_rows(), 0.3*g(1, 3)]) + 0.05*g(10, 3)
    elif kind == "clustered": c = g(5, 3); X = c[[0, 0, 1, 1, 2, 2, 3, 3, 4]] + 0.1*g(9, 3)
    elif kind == "real": X = rng.normal(size=(m, 3)) + 0.01*g(m, 3)
    elif kind == "weights": X = hesse_rows()*rng.uniform(0.5, 1.5, size=(9, 1)) + 0.05*g(9, 3)
    else: X = g(m, 3)
    S = FullSDP(n)
    def f(x):
        E = effects(x, mode, n, m)
        if E is None: return 2.
        try: v = S.solve(E)
        except Exception: return 2.
        return v if np.isfinite(v) else 2.
    x0 = np.r_[X.real.ravel(), X.imag.ravel()]
    es = cma.CMAEvolutionStrategy(x0, 0.15, {'seed': j+1, 'verbose': -9, 'maxfevals': int(sys.argv[1]), 'popsize': 20}); es.optimize(f)
    E = effects(es.result.xbest, mode, n, m)
    return dict(job=list(JOBS[j]), start=float(f(x0)), v=float(es.result.fbest), traces=np.round(np.trace(E, axis1=1, axis2=2).real, 4).tolist(), x=es.result.xbest.tolist())
def run_safe(j):
    try: return run(j)
    except Exception as e: return dict(job=list(JOBS[j]), error=repr(e))
if __name__ == "__main__":
    from multiprocessing import Pool
    with Pool(8) as p:
        out = []
        for r in p.imap_unordered(run_safe, range(len(JOBS))):
            out.append(r)
            if "error" in r: print(r["job"], "FAILED", r["error"], flush=True)
            else: print("%-28s start %.6f -> min v* %.7f  (minus t3 %+.2e)  traces %s" % (r["job"], r["start"], r["v"], r["v"]-T3, r["traces"]), flush=True)
            json.dump(out, open("hunt_results.json", "w"))
