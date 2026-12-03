"""Polish (floating point): restart CMA-ES from the best saved maximiser of a kind at a given n.  argv: kind, n, evals, procs."""
import sys, json
import numpy as np
from multiprocessing import Pool
from core import *
from joint2 import val, tofr
kind = sys.argv[1]; n = int(sys.argv[2]); EV = int(sys.argv[3]); tagk = kind.replace("+", "p").replace(":", "_")
def run(j):
    import cma
    b = max((r for r in json.load(open("joint_%s.json" % tagk)) if r["n"] == n), key=lambda r: r["r"]); x0 = np.array(b["x"])
    es = cma.CMAEvolutionStrategy(x0, (0.003, 0.01, 0.03)[j % 3], {'seed': 77 + j, 'verbose': -9, 'maxfevals': EV, 'popsize': 16}); es.optimize(lambda x: val(x, n, kind))
    x = es.result.xbest; return float(-es.result.fbest), np.sort(tofr(np.array(x), n)[0])[::-1].tolist(), list(map(float, x)), b["r"]
if __name__ == "__main__":
    with Pool(int(sys.argv[4])) as p: res = p.map(run, range(int(sys.argv[4])))
    for r, c, x, r0 in sorted(res, reverse=True, key=lambda t: t[0]): print("%s n = %d polish | start r %.6f | r = %.6f  v_crit = %.5f  rho(3/4) = %+.4f %s | c = %s" % (kind, n, r0, r, 1 - 3*r, 12*r - 1, "BROKEN" if r > 1/12 + 1e-9 else "", np.round(c, 3).tolist()))
    json.dump([dict(r=r, c=c, x=x) for r, c, x, _ in res], open("polish_%s_n%d.json" % (tagk, n), "w"))
