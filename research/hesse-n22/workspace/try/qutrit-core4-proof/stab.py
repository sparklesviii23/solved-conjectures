"""Track 3 (floating point): ray splitting and local stability of the flagged tetrahedron under Core-4.
(1) splitting: replace c_0 P_0 by two identical rays with weights (s c_0, (1-s) c_0): r must not change (exact invariance, see Result.md).
(2) local search: G = G_0 + eps * Delta, |Delta|_F = 1, mapped to a Parseval frame; G_0 = flagged tetrahedron with (a) one tetrahedron ray
    split, (b) the flag split, (c) a sixth ray of weight 0.  Random directions and a CMA-ES maximisation over Delta at fixed eps."""
import sys
import numpy as np
from multiprocessing import Pool
from core import *
c0, R0 = flagged_tetrahedron(); r0 = (4 - 6**.5)/20
def val(G):
    c, R = frame(G); return rv(c, R, "Core-4")
def base(kind):
    G = np.sqrt(c0)[:, None]*R0
    if kind == "split tetrahedron ray": return np.vstack([G[:1]*np.sqrt(.5), G[:1]*np.sqrt(.5), G[1:]])
    if kind == "split flag": return np.vstack([G[:4], G[4:]*np.sqrt(.5), G[4:]*np.sqrt(.5)])
    return np.vstack([G, np.zeros((1, 3))])
def dirn(x): D = (x[:18] + 1j*x[18:]).reshape(6, 3); return D/np.linalg.norm(D)
def one(a):
    kind, eps, seed = a; rng = np.random.default_rng(seed); G0 = base(kind)
    rnd = [val(G0 + eps*dirn(rng.normal(size=36))) - r0 for _ in range(40)]
    import cma
    es = cma.CMAEvolutionStrategy(rng.normal(size=36), 0.5, {'seed': seed + 1, 'verbose': -9, 'maxfevals': 800, 'popsize': 12}); es.optimize(lambda x: -(val(G0 + eps*dirn(x))))
    return kind, eps, max(rnd), float(np.median(rnd)), -es.result.fbest - r0
if __name__ == "__main__":
    print("r0 = (4 - sqrt6)/20 = %.9f; Core-4 at the flagged tetrahedron: %.9f" % (r0, val(np.sqrt(c0)[:, None]*R0)))
    for s in (0.5, 0.3, 0.05):
        G = np.sqrt(c0)[:, None]*R0; print("   split ray 0 with shares (%.2f, %.2f): r = %.9f | split flag: r = %.9f" % (s, 1 - s, val(np.vstack([G[:1]*np.sqrt(s), G[:1]*np.sqrt(1 - s), G[1:]])), val(np.vstack([G[:4], G[4:]*np.sqrt(s), G[4:]*np.sqrt(1 - s)]))))
    c9, R9 = hesse(); G = np.sqrt(c9)[:, None]*R9; print("   Hesse: r = %.9f; ray 0 split (0.5, 0.5): r = %.9f" % (val(G), val(np.vstack([G[:1]*np.sqrt(.5), G[:1]*np.sqrt(.5), G[1:]]))), flush=True)
    jobs = [(k, e, 7) for k in ("split tetrahedron ray", "split flag", "sixth ray of weight 0") for e in (0.1, 0.03, 0.01)]
    with Pool(int(sys.argv[1])) as p:
        for kind, eps, mx, med, opt in p.imap(one, jobs):
            print("%-24s eps %.2f | 40 random directions: max (r - r0) %+.2e, median %+.2e | CMA-ES over directions: max (r - r0) = %+.3e  (/eps %+.4f, /eps^2 %+.3f)" % (kind, eps, mx, med, opt, opt/eps, opt/eps**2), flush=True)
