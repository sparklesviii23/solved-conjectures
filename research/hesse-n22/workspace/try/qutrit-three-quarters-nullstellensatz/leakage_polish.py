"""Polish the lowest leakage-ansatz frame (floating point). argv: evals."""
import sys, json
import numpy as np
from leakage_floor import f, rows
def run(seed):
    import cma
    best = min((r for r in json.load(open("leakage_floor.json")) if "v" in r), key=lambda r: r["v"])
    x0 = np.array(best["x"]) + 0.005*np.random.default_rng(seed).normal(size=54)
    es = cma.CMAEvolutionStrategy(x0, 0.03, {'seed': seed+11, 'verbose': -9, 'maxfevals': int(sys.argv[1]), 'popsize': 16}); es.optimize(f)
    return float(es.result.fbest), es.result.xbest.tolist()
if __name__ == "__main__":
    from multiprocessing import Pool
    with Pool(6) as p: out = p.map(run, range(6))
    out.sort(key=lambda o: o[0]); print("polished minima:", [round(o[0], 5) for o in out])
    Y = rows(np.array(out[0][1])); n = np.linalg.norm(Y, axis=1); R = Y/n[:, None]; G = abs(R.conj() @ R.T); np.fill_diagonal(G, 0)
    print("weights", np.round(n**2, 4).tolist()); print("max pair overlap", round(G.max(), 5)); np.save("leakage_low_frame.npy", Y)
    json.dump(out, open("leakage_polish.json", "w"))
