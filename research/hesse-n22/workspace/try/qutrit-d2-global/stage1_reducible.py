"""Stage 1 (floating point): minimise v under prod D_T^alpha on exactly reducible 1+2 frames.
argv: evals, alpha."""
import sys, json
import numpy as np
from common import *
ALPHA = float(sys.argv[2]) if len(sys.argv) > 2 else 2.0
def sph(a, b): return np.array([np.sin(a)*np.cos(b), np.sin(a)*np.sin(b), np.cos(a)])
def ray(v):
    th = np.arccos(np.clip(v[2], -1, 1)); ph = np.arctan2(v[1], v[0])
    return np.array([np.cos(th/2), np.sin(th/2)*np.exp(1j*ph), 0])
def points(x, mult):
    k = len(mult)-2
    n = [sph(x[2*i], x[2*i+1]) for i in range(k)]
    S = sum(m*v for m, v in zip(mult, n)); L = np.linalg.norm(S)
    if L > 2-1e-9: return None
    e = S/L if L > 1e-12 else np.array([0, 0, 1.])
    a = np.cross(e, [1, 0, 0])
    if np.linalg.norm(a) < 1e-6: a = np.cross(e, [0, 1, 0])
    a /= np.linalg.norm(a); b = np.cross(e, a)
    u = np.cos(x[2*k])*a + np.sin(x[2*k])*b; h = np.sqrt(max(0, 1-L*L/4))
    return n + [-S/2+h*u, -S/2-h*u]
def frame(x, mult):
    pts = points(x, mult)
    if pts is None: return None, None
    rays = [np.array([0, 0, 1.+0j])]*3
    for m, p in zip(mult, pts): rays += [ray(p)]*m
    return np.array(rays), pts
def run(job):
    import cma
    mult, seed = job; n = 2*(len(mult)-2)+1; rng = np.random.default_rng(seed)
    def f(x):
        R, _ = frame(x, mult)
        if R is None: return 2.
        v = value(R, ALPHA); return v if np.isfinite(v) else 2.
    while True:
        x0 = rng.uniform(0, 2*np.pi, n)
        if frame(x0, mult)[0] is not None and f(x0) < 2: break
    es = cma.CMAEvolutionStrategy(x0, 0.6, {'seed': seed+1, 'verbose': -9, 'maxfevals': int(sys.argv[1]), 'popsize': 14}); es.optimize(f)
    R, pts = frame(es.result.xbest, mult)
    return "".join(map(str, mult)), float(es.result.fbest), [float(value(R, a)) for a in (1, 2, 3, 4, np.inf)], np.round(pts, 4).tolist()
if __name__ == "__main__":
    from multiprocessing import Pool
    jobs = [(m, s) for m in ((2, 2, 1, 1), (2, 1, 1, 1, 1), (1, 1, 1, 1, 1, 1)) for s in range(3)]
    with Pool(9) as p: out = p.map(run, jobs)
    out.sort(key=lambda o: o[1])
    for o in out: print("mult", o[0], "min v(alpha=%g)" % ALPHA, round(o[1], 6), "| alpha 1,2,3,4,inf at that frame:", np.round(o[2], 6).tolist(), flush=True)
    print("best points", out[0][3]); json.dump(out, open("stage1_reducible_alpha%g.json" % ALPHA, "w"))
