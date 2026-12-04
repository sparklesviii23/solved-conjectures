"""FLOAT: refined condition test.  Minimise eps4(F) over 4-ray sets with kappa*(F) <= K AND min_T D_T(F) >= delta,
D_T = |det[q_i,q_j,q_k]|^2 (unit rays).  Penalty 10*max(0, delta - min D_T).  Usage: q2c.py K DELTA STARTS BUDGET OUT"""
import sys, json, os, numpy as np, bridge as B
from itertools import combinations
from multiprocessing import Pool
K, DEL, ST, BU, OUT = float(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
def mind(R): return min(abs(np.linalg.det(R[list(T)].T)) ** 2 for T in combinations(range(4), 3))
def fn(z, F):
    R = B.rays_from(z, 4, K); return B.eps_lock(R) + 10 * max(0.0, DEL - mind(R))
def job(i):
    rng = np.random.default_rng(7000 + i); H = B.hesse()
    if i == 0: z0, s0, nm = B.z_from_rays(H[[0, 1, 3, 4]], K), 0.02, "seed:hesse-2+2"
    else: z0, s0, nm = rng.standard_normal(B.dim_of(4, K)), 0.2, "random"
    r = B.es_minmax(fn, [(0, 1, 2, 3)], z0, 1, BU, sigma0=s0, seed=i)
    R = B.rays_from(np.array(r["z"]), 4, K)
    r.update(K=K, delta=DEL, idx=i, seed=nm, eps=B.eps_lock(R), minD=mind(R), kappa=B.kappa_star(R), rays=[R.real.tolist(), R.imag.tolist()])
    return r
if __name__ == "__main__":
    H = B.hesse(); print("hesse 2+2 minD", mind(H[[0, 1, 3, 4]]), "all hesse quartets minD range", min(mind(H[list(F)]) for F in combinations(range(9), 4)), flush=True)
    with Pool(int(os.environ.get("WORKERS", "4"))) as p, open(OUT, "a") as f:
        for r in p.imap_unordered(job, range(ST)):
            f.write(json.dumps(r) + "\n"); f.flush()
            print("K=%.4f delta=%.3f #%d %s obj=%+.6f eps=%+.6f minD=%.4f kappa=%.4f" % (K, DEL, r["idx"], r["seed"], r["g"], r["eps"], r["minD"], r["kappa"]), flush=True)
