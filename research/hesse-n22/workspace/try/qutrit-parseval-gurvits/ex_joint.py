"""EX joint adversary (floating point, short): CMA-ES over Parseval frames maximising r with the exact per-triple optimum,
population evaluated in parallel. Seeds: the worst atlas frame of the EX scan, Hesse + one small ray, the flagged tetrahedron (n = 6 with one small ray).
argv: evals per seed, procs."""
import sys, json
import numpy as np
from multiprocessing import Pool
from pg import *
from atlas_frames import atlas
def val(a):
    x, n, s = a; G = (x[:3*n] + 1j*x[3*n:]).reshape(n, 3)
    try:
        if np.linalg.svd(G, compute_uv=False)[-1] < 1e-6: return 9.
        c, R = frame(G); r = r_exact(c, R, np.random.default_rng(s), iters=40, tol=1e-8, nrand=2)[1]; return 9. if r != r else -r      # master value: an upper bound on r up to the oracle
    except Exception: return 9.
if __name__ == "__main__":
    import cma
    EV = int(sys.argv[1]); rng = np.random.default_rng(3); g = lambda *s: rng.normal(size=s) + 1j*rng.normal(size=s); seeds = []
    worst = max(json.load(open("atlas_scan_EX.json")), key=lambda r: r["EX"])
    for fid, zone, Y, v, d in atlas():
        if fid == worst["fid"]: seeds.append(("atlas %s (%s)" % (fid, zone), Y)); break
    c, R = hesse(); seeds.append(("Hesse + one small ray", np.vstack([np.sqrt(c)[:, None]*R, 0.25*g(1, 3)])))
    c, R = flagged_tetrahedron(); seeds.append(("flagged tetrahedron + one small ray", np.vstack([np.sqrt(c)[:, None]*R, 0.15*g(1, 3)])))
    res = []
    with Pool(int(sys.argv[2])) as p:
        for name, G0 in seeds:
            n = len(G0); x0 = np.r_[G0.real.ravel(), G0.imag.ravel()]; f0 = val((x0, n, 0)); es = cma.CMAEvolutionStrategy(x0, 0.02, {'seed': 4, 'verbose': -9, 'maxfevals': EV, 'popsize': 12}); k = 0
            while not es.stop():
                X = es.ask(); F = p.map(val, [(x, n, 100 + k) for x in X]); es.tell(X, F); k += 1
            x = es.result.xbest; fb = es.result.fbest; cc, RR = frame((x[:3*n] + 1j*x[3*n:]).reshape(n, 3))
            print("EX | seed %-38s n = %d | r at seed %.6f (v_crit %.5f) | max found r = %.6f  v_crit = %.5f  rho(3/4) = %+.4f | c = %s" % (name, n, -f0, 1 + 3*f0, -fb, 1 + 3*fb, -12*fb - 1, np.sort(cc)[::-1].round(3).tolist()), flush=True)
            res.append(dict(seed=name, n=n, r0=-f0, r=-fb, x=np.array(x).tolist())); json.dump(res, open("ex_joint.json", "w"))
