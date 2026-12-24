"""Search for a slice curve that fails visibility (or fails to live on a cone) on some side.
Plane fixed as z = 0 (n = e_z, d = 0); variables are polyhedron vertex coordinates.
Objective = min over both sides of the visibility margin (sin of the worst angle between a
developed edge and the direction to the apex; negative = generator meets C twice, < -1 = winding
failure, i.e. C does not enclose the apex on the candidate cone)."""
import sys, json, time
import numpy as np
from multiprocessing import Pool
from scipy.optimize import minimize
from slicecone import Poly, analyse_slice, classify

N = np.array([0, 0, 1.0])
import os
COND = float(os.environ.get('COND', '0'))  # conditioning floor (relative); 0 = off
EXACT_BELOW = float(os.environ.get('EXACT_BELOW', '-1e9'))  # re-evaluate exactly below this


def objective(x, k, which='both', retinfo=False):
    X = x.reshape(k, 3)
    if X[:, 2].max() <= 1e-6 or X[:, 2].min() >= -1e-6:
        return 1.0
    if COND > 0:
        diam = np.ptp(X, axis=0).max()
        if np.abs(X[:, 2]).min() < COND * diam:
            return 1.0
    try:
        P = Poly(X)
        a = analyse_slice(P, N, 0.0, eps=0.0)
    except Exception:
        return 1.0
    if a is None:
        return 1.0
    if COND > 0:
        diam = np.ptp(X, axis=0).max()
        if a['lengths'].min() < COND * diam:
            return 1.0
        for sd in (+1, -1):
            t = abs(a[sd]['tau'])
            if (1e-12 < t < COND) or t > 2 * np.pi - COND:
                return 1.0
    sides = (+1, -1) if which == 'both' else (which,)
    best = min(a[s]['margin2'] for s in sides)
    if best < EXACT_BELOW:
        try:
            from exactcheck import exact_side
            vals = []
            for sd in sides:
                e = exact_side(X, sd)
                vals.append(float(e['margin2']) if e['winding_ok'] else -1.0 - float(abs(e['dphi'] - e['tau'])))
            best = min(vals)
        except Exception:
            return 1.0
    if retinfo:
        return best, a
    return best


def run_start(args):
    seed, k, mode = args
    rng = np.random.default_rng(seed)
    if mode == 'gauss':
        X = rng.normal(size=(k, 3))
    elif mode == 'flat':
        X = rng.normal(size=(k, 3)) * np.array([1, 1, 0.05])
        X[:, 2] += rng.normal() * 0.02
        # tilt so z=0 cuts transversally
        X[:, 2] += 0.3 * X[:, 0] * rng.uniform(-1, 1)
    elif mode == 'long':
        X = rng.normal(size=(k, 3)) * np.array([0.2, 0.2, 3.0])
        R = np.linalg.qr(rng.normal(size=(3, 3)))[0]
        X = X @ R
    elif mode == 'needle':
        X = rng.normal(size=(k, 3)) * np.array([4.0, 0.3, 0.3])
        X[:, 2] += 0.4 * X[:, 0] * rng.uniform(-1, 1)
    elif mode == 'fewabove':
        X = rng.normal(size=(k, 3))
        X[:, 2] = -np.abs(X[:, 2])
        idx = rng.choice(k, 2 + rng.integers(0, 2), replace=False)
        X[idx, 2] = np.abs(rng.normal(size=len(idx))) * rng.uniform(0.1, 3)
    x0 = X.ravel()
    f0 = objective(x0, k)
    best = (f0, x0)
    x = x0
    for rnd in range(int(os.environ.get('ROUNDS', '4'))):
        res = minimize(objective, x, args=(k,), method='Nelder-Mead',
                       options=dict(maxiter=3000 * k, xatol=1e-10, fatol=1e-12, adaptive=True))
        if res.fun < best[0]:
            best = (res.fun, res.x)
        x = best[1] + rng.normal(size=x.size) * 0.05
    return dict(seed=seed, k=k, mode=mode, f0=f0, f=best[0], x=best[1].tolist())


if __name__ == '__main__':
    nstarts = int(sys.argv[1]) if len(sys.argv) > 1 else 48
    tag = sys.argv[2] if len(sys.argv) > 2 else 'run'
    jobs = []
    modes = ['gauss', 'flat', 'long', 'needle', 'fewabove']
    s = 0
    for k in (4, 5, 6, 7, 8, 10, 12):
        for mode in modes:
            for r in range(max(1, nstarts // 35)):
                jobs.append((1000 * k + s, k, mode)); s += 1
    t = time.time()
    jobs = jobs[::int(os.environ.get('STRIDE', '1'))]
    with Pool(int(os.environ.get('NPROC', '11'))) as pool:
        out = []
        for res in pool.imap_unordered(run_start, jobs, chunksize=1):
            out.append(res); print('done', len(out), '/', len(jobs), res['k'], res['mode'], '%.4g' % res['f'], flush=True)
        _ = None
    out.sort(key=lambda r: r['f'])
    json.dump(out, open('search_%s.json' % tag, 'w'))
    for r in out[:15]:
        print('k=%2d mode=%-9s seed=%6d  start %.4g -> min margin %.6g' % (r['k'], r['mode'], r['seed'], r['f0'], r['f']))
    print('jobs', len(jobs), 'time %.1fs' % (time.time() - t))
