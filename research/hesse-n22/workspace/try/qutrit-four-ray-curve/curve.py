"""FLOAT: map the failure staircase K(delta) of the four-ray lock in the (min D_T, kappa*) plane.

K(delta) := inf{ kappa*(F) : F four rays, min_T D_T(F) >= delta, four-label lock fails at v=3/4 }.
For each delta we minimise  kappa*(F) + 200 max(0, eps4(F)+1e-5) + 200 max(0, delta - minD(F))
with a (1+1)-ES over free rays (24 reals), seeded from the failing endpoints already stored in
../qutrit-four-ray-bridge/out, and we record EVERY evaluated failing set (eps4 < -1e-5).  The empirical
staircase  K^(delta) = min{kappa*(F): F failing found, minD(F) >= delta}  is an upper estimate of K(delta).
Usage: python curve.py STARTS_PER_DELTA BUDGET OUT.jsonl
"""
import json, os, sys, time
from itertools import combinations
from multiprocessing import Pool
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BR = os.path.join(HERE, "..", "qutrit-four-ray-bridge")
sys.path.insert(0, BR)
import bridge as B  # noqa: E402

DELTAS = [0.00, 0.05, 0.10, 0.15, 0.20, 0.25, 0.30, 0.35, 0.375]


def mind(R):
    R = B.normalize(R)
    return min(abs(np.linalg.det(R[list(T)].T)) ** 2 for T in combinations(range(4), 3))


def to_z(R):
    R = B.normalize(R); return np.r_[R.real.ravel(), R.imag.ravel()]


def from_z(z):
    return B.normalize((z[:12] + 1j * z[12:]).reshape(4, 3))


def failing_seeds():
    out = []
    def rays(r):
        return np.array(r["rays"][0]) + 1j * np.array(r["rays"][1])
    for fn, key in [("q2.jsonl", "value"), ("q2_polish.jsonl", "value"), ("q2c.jsonl", "eps")]:
        p = os.path.join(BR, "out", fn)
        if os.path.exists(p):
            for l in open(p):
                r = json.loads(l)
                if r.get("sub", 4) == 4 and r[key] < -1e-5:
                    R = rays(r); out.append((mind(R), R))
    return out


def job(args):
    delta, idx, z0, budget, seedname = args
    rng = np.random.default_rng(10_000 + idx)
    found = []
    def f(z):
        R = from_z(z); d = mind(R); e = B.eps_lock(R)
        if not np.isfinite(e):
            return 1e9
        pen = 200 * max(0.0, e + 1e-5) + 200 * max(0.0, delta - d)
        k = B.kappa_star(R)
        if not np.isfinite(k):
            return 1e9
        if e < -1e-5:
            found.append((d, k, e, R))
        return k + pen
    z = np.array(z0, float); g = f(z); sigma = 0.03 if seedname != "random" else 0.2; nev = 1
    while nev < budget and sigma > 1e-6:
        zc = z + sigma * rng.standard_normal(z.size); gc = f(zc); nev += 1
        if gc < g:
            z, g = zc, gc; sigma *= 1.22
        else:
            sigma *= 0.95
    # keep the per-run Pareto front (max minD, min kappa) of failing sets
    found.sort(key=lambda t: (-t[0], t[1]))
    front, best = [], np.inf
    for d, k, e, R in found:
        if k < best - 1e-9:
            best = k; front.append(dict(minD=d, kappa=k, eps=e, rays=[R.real.tolist(), R.imag.tolist()]))
    return dict(delta=delta, idx=idx, seed=seedname, final=g, nev=nev, front=front)


if __name__ == "__main__":
    starts, budget, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    seeds = failing_seeds()
    print("failing seeds from bridge:", len(seeds), flush=True)
    tasks = []; i = 0
    for d in DELTAS:
        ok = sorted([s for s in seeds if s[0] >= d - 0.02], key=lambda s: B.kappa_star(s[1]))
        for j in range(starts):
            if j < min(len(ok), starts // 2):
                tasks.append((d, i, to_z(ok[j][1]).tolist(), budget, "seed")); i += 1
            else:
                tasks.append((d, i, np.random.default_rng(i).standard_normal(24).tolist(), budget, "random")); i += 1
    with Pool(int(os.environ.get("WORKERS", os.cpu_count()))) as p, open(out, "a") as fh:
        for r in p.imap_unordered(job, tasks):
            fh.write(json.dumps(r) + "\n"); fh.flush()
            fr = r["front"]
            print(f"[{time.strftime('%H:%M:%S')}] delta={r['delta']:.3f} #{r['idx']} {r['seed']} final={r['final']:.5f} "
                  f"front={len(fr)} best=" + (f"(D={fr[-1]['minD']:.4f},k={fr[-1]['kappa']:.4f})" if fr else "-"), flush=True)
