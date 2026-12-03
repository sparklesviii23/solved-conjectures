"""Polish the lowest relabelled polar-triple frame (floating point). argv: evals."""
import sys, json
import numpy as np
from relabel_floor import make_f
from leakage_floor import rows
def run(seed):
    import cma
    best = min((r for r in json.load(open("relabel_floor.json")) if "v" in r and r["lib"] == "triples"), key=lambda r: r["v"])
    try:
        f = make_f("triples"); x0 = np.array(best["x"]) + 0.004*np.random.default_rng(seed).normal(size=54)
        es = cma.CMAEvolutionStrategy(x0, 0.025, {'seed': seed+21, 'verbose': -9, 'maxfevals': int(sys.argv[1]), 'popsize': 16}); es.optimize(f)
        return float(es.result.fbest), es.result.xbest.tolist()
    except Exception as e:
        return 9.0, repr(e)
if __name__ == "__main__":
    from multiprocessing import Pool
    with Pool(6) as p: out = p.map(run, range(6))
    out.sort(key=lambda o: o[0]); print("polished minima (polar triples, relabelled):", [round(o[0], 5) for o in out])
    json.dump(out, open("relabel_polish.json", "w"))
    Y = rows(np.array(out[0][1])); n = np.linalg.norm(Y, axis=1); R = Y/n[:, None]; G = abs(R.conj() @ R.T); np.fill_diagonal(G, 0)
    print("weights", np.round(n**2, 4).tolist(), "max pair overlap", round(G.max(), 5)); np.save("relabel_low_frame.npy", Y)
    from leakage_relabel import value
    print("same frame with pair bases added:", round(value(R, True, True), 5))
