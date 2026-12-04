"""FLOAT: is R(h) a local minimiser of eps4 inside the chart {kappa* <= k}?  Powell from the family point plus
random probes at several radii."""
import json, sys, numpy as np, bridge as B
from scipy.optimize import minimize
from multiprocessing import Pool
def run(k):
    rec = [json.loads(l) for l in open("out/family_seeds.jsonl") if abs(json.loads(l)["kappa"] - k) < 1e-9][0]
    z0 = np.array(rec["z"]); f = lambda z: B.eps_lock(B.rays_from(z, 4, k)); f0 = f(z0)
    rng = np.random.default_rng(int(k * 100)); probes = {}
    for rad in (1e-3, 1e-2, 3e-2, 1e-1, 3e-1):
        probes[rad] = min(f(z0 + rad * rng.standard_normal(z0.size)) for _ in range(150)) - f0
    r = minimize(f, z0, method="Powell", options=dict(maxfev=3000, xtol=1e-6, ftol=1e-9))
    return dict(kappa=k, family=f0, powell=r.fun, powell_minus_family=r.fun - f0, probes=probes, nfev=r.nfev)
if __name__ == "__main__":
    with Pool(4) as p:
        for d in p.imap_unordered(run, [2.0, 2.3, 2.5, 2.5791]): print(json.dumps(d), flush=True)
