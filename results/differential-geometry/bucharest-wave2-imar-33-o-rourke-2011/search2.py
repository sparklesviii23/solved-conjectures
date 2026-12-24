"""Face-side search: minimise the visibility margin of the non-Q side of a convex polyhedron
R = conv(Q x {0} u U), Q convex polygon in z=0, U points with z>0.  (Equivalent to all sides of
all slice curves.)  Variables: Q points (m x 2), U points (k x 2 + log z)."""
import sys, json, time
import numpy as np
from multiprocessing import Pool
from scipy.optimize import minimize
from faceside import margin_face


def unpack(x, m, k):
    Q = x[:2 * m].reshape(m, 2)
    U = x[2 * m:].reshape(k, 3).copy()
    U[:, 2] = np.exp(np.clip(U[:, 2], -12, 6))
    return Q, U


import os
COND = float(os.environ.get('COND', '0'))  # conditioning floor (relative); 0 = off
EXACT_BELOW = float(os.environ.get('EXACT_BELOW', '-1e9'))  # re-evaluate exactly below this


def obj(x, m, k):
    Q, U = unpack(x, m, k)
    if COND > 0:
        diam = np.ptp(np.vstack([Q, U[:, :2]]), axis=0).max()
        if U[:, 2].min() < COND * diam:
            return 1.0
    try:
        r = margin_face(Q, U)
    except Exception:
        return 1.0
    if r is None:
        return 1.0
    if COND > 0:
        L = r[1]; tau = r[0]['tau']
        if L.min() < COND * diam or (1e-12 < abs(tau) < COND) or abs(tau) > 2 * np.pi - COND:
            return 1.0
    v = r[0]["margin2"]
    if v < EXACT_BELOW:
        # near or past the boundary: float Qhull/apex numerics are unreliable, use exact arithmetic
        try:
            from exactcheck import exact_face
            e = exact_face(Q, U)
            v = float(e['margin2']) if e['winding_ok'] else -1.0 - float(abs(e['dphi'] - e['tau']))
        except Exception:
            return 1.0
    return v


def start(args):
    seed, m, k, mode = args
    rng = np.random.default_rng(seed)
    if mode == 'round':
        t = np.sort(rng.uniform(0, 2 * np.pi, m))
        Q = np.c_[np.cos(t), np.sin(t)]
    elif mode == 'long':
        t = np.sort(rng.uniform(0, 2 * np.pi, m))
        Q = np.c_[4 * np.cos(t), 0.5 * np.sin(t)]
    else:
        Q = rng.normal(size=(m, 2))
    U = np.c_[rng.normal(size=(k, 2)) * rng.uniform(0.3, 3), np.log(rng.uniform(0.02, 3, k))]
    if mode == 'off':
        U[:, 0] += rng.uniform(1, 4)  # upper vertices far off to one side (overhang)
    x0 = np.concatenate([Q.ravel(), U.ravel()])
    best = (obj(x0, m, k), x0)
    x = x0
    for rnd in range(int(os.environ.get('ROUNDS', '3'))):
        res = minimize(obj, x, args=(m, k), method='Nelder-Mead',
                       options=dict(maxiter=1500 * (m + k), xatol=1e-11, fatol=1e-13, adaptive=True))
        if res.fun < best[0]:
            best = (res.fun, res.x)
        x = best[1] + rng.normal(size=x.size) * 0.03 * (rnd + 1)
    return dict(seed=seed, m=m, k=k, mode=mode, f0=obj(x0, m, k), f=float(best[0]), x=best[1].tolist())


if __name__ == '__main__':
    reps = int(sys.argv[1]) if len(sys.argv) > 1 else 2
    tag = sys.argv[2] if len(sys.argv) > 2 else 'run'
    jobs = []
    s = 0
    for m in (3, 4, 5, 6, 8):
        for k in (1, 2, 3, 4, 6):
            for mode in ('round', 'long', 'gauss', 'off'):
                for r in range(reps):
                    jobs.append((77 * s + 13, m, k, mode)); s += 1
    t = time.time()
    jobs = jobs[::int(os.environ.get('STRIDE', '1'))]
    with Pool(int(os.environ.get('NPROC', '11'))) as pool:
        out = []
        for res in pool.imap_unordered(start, jobs, chunksize=1):
            out.append(res); print('done', len(out), '/', len(jobs), res['m'], res['k'], res['mode'], '%.4g' % res['f'], flush=True)
        _ = None
    out.sort(key=lambda r: r['f'])
    json.dump(out, open('search2_%s.json' % tag, 'w'))
    for r in out[:20]:
        print('m=%d k=%d %-6s seed=%6d  %.4g -> %.6g' % (r['m'], r['k'], r['mode'], r['seed'], r['f0'], r['f']), flush=True)
    print('jobs', len(jobs), 'time %.1fs' % (time.time() - t))
