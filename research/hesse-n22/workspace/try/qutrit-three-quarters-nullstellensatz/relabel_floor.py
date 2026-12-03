"""Global floor (floating point) of the relabelled leakage ansatz over nine-ray contact frames, arbitrary weights.
argv: evals."""
import sys, json
import numpy as np
from leakage_relabel import value
from leakage_floor import rows, start
T3 = (1 + 4*np.cos(np.pi/9))/6
prev = sorted((r for r in json.load(open("leakage_floor.json")) if "v" in r), key=lambda r: r["v"])
pol = json.load(open("leakage_polish.json"))
JOBS = [("triples", "failing frame"), ("triples", "prev0"), ("triples", "hesse"), ("triples", "random"),
        ("triples+pairs", "failing frame"), ("triples+pairs", "prev1"), ("triples+pairs", "hesse"), ("triples+pairs", "random")]
def make_f(lib):
    def f(x):
        Y = rows(x)
        if Y is None: return 2.
        n = np.linalg.norm(Y, axis=1)
        if n.min() < 1e-3: return 2.
        try: return value(Y/n[:, None], pairs=(lib == "triples+pairs"), triples=True)
        except Exception: return 2.
    return f
def run(j):
    import cma
    lib, kind = JOBS[j]
    try:
        rng = np.random.default_rng(70+j)
        if kind == "failing frame": x0 = np.array(pol[0][1]) + 0.01*rng.normal(size=54); sig = 0.05
        elif kind.startswith("prev"): x0 = np.array(prev[int(kind[4:])+1]["x"]) + 0.01*rng.normal(size=54); sig = 0.05
        else:
            X = start(kind, rng); x0 = np.r_[X.real.ravel(), X.imag.ravel()]; sig = 0.12
        f = make_f(lib)
        es = cma.CMAEvolutionStrategy(x0, sig, {'seed': j+1, 'verbose': -9, 'maxfevals': int(sys.argv[1]), 'popsize': 16}); es.optimize(f)
        Y = rows(es.result.xbest); n = np.linalg.norm(Y, axis=1); G = abs((Y/n[:, None]).conj() @ (Y/n[:, None]).T); np.fill_diagonal(G, 0)
        return dict(lib=lib, kind=kind, start=float(f(x0)), v=float(es.result.fbest), weights=np.round(n**2, 3).tolist(), maxpair=float(G.max()), x=es.result.xbest.tolist())
    except Exception as e:
        return dict(lib=lib, kind=kind, error=repr(e))
if __name__ == "__main__":
    from multiprocessing import Pool
    out = []
    with Pool(8) as p:
        for r in p.imap_unordered(run, range(len(JOBS))):
            out.append(r)
            print("%-14s %-14s" % (r["lib"], r["kind"]), "FAILED "+r["error"] if "error" in r else "start %.5f -> min %.5f (minus t3 %+.1e)  weights %s  max pair %.4f" % (r["start"], r["v"], r["v"]-T3, r["weights"], r["maxpair"]), flush=True)
            json.dump(out, open("relabel_floor.json", "w"))
