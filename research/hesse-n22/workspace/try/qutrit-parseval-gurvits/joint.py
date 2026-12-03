"""Joint adversary over Parseval frames (floating point): maximise r(frame, UB) over n-ray Parseval frames, CMA-ES on an
unconstrained (n,3) complex matrix G mapped to the frame by Lowdin (G (G^*G)^{-1/2}); the inner maximum over Y is the exact SOCP.
Seeds: Hesse, flagged tetrahedron, flagged trine (padded with small extra rows or truncated), and random.
argv: kind (F1|F4|G1|G1+), evals, procs, [n list]."""
import sys, json
import numpy as np
from multiprocessing import Pool
from pg import *
KIND = sys.argv[1]; EV = int(sys.argv[2])
def val(x, n):
    G = (x[:3*n] + 1j*x[3*n:]).reshape(n, 3)
    try:
        if np.linalg.svd(G, compute_uv=False)[-1] < 1e-6: return 9.
        c, R = frame(G)
        if len(c) < 3: return 9.
        r = r_value(c, R, KIND)[0]; return 9. if r != r else -r
    except Exception: return 9.
def seed(n, j, rng):
    g = lambda *s: rng.normal(size=s) + 1j*rng.normal(size=s); nm = named()
    if j < 3:
        name, c, R = nm[j]; G = np.sqrt(c)[:, None]*R
        if len(G) >= n: G = G[:n] + 0.02*g(n, 3) if len(G) > n else G + 0.0*G
        else: G = np.vstack([G, 0.05*g(n - len(G), 3)])
        return name.split(" (")[0], G
    if j == 3: name, c, R = nm[1]; G = np.sqrt(c)[:, None]*R; G = (np.vstack([G, 0.3*g(n - 5, 3)]) if n >= 5 else G[:n]) + 0.05*g(n, 3); return "flagged tetrahedron, perturbed", G
    return "random", g(n, 3)
def run(a):
    import cma
    n, j = a; rng = np.random.default_rng(1000*n + j); name, G0 = seed(n, j, rng); x0 = np.r_[G0.real.ravel(), G0.imag.ravel()]; f0 = val(x0, n); best = (f0, x0)
    for sig in (0.08, 0.015):
        es = cma.CMAEvolutionStrategy(best[1], sig, {'seed': 1 + 100*n + j, 'verbose': -9, 'maxfevals': EV//2, 'popsize': 16}); es.optimize(lambda x: val(x, n))
        if es.result.fbest < best[0]: best = (es.result.fbest, es.result.xbest)
    x = np.array(best[1]); c, R = frame((x[:3*n] + 1j*x[3*n:]).reshape(n, 3))
    return dict(n=n, seed=name, r0=float(-f0), r=float(-best[0]), c=np.sort(c)[::-1].tolist(), x=x.tolist())
if __name__ == "__main__":
    ns = [int(k) for k in sys.argv[4].split(",")] if len(sys.argv) > 4 else [4, 5, 6, 7, 8, 9]; res = []
    with Pool(int(sys.argv[3])) as p:
        for r in p.imap_unordered(run, [(n, j) for n in ns for j in range(8)]):
            print("%-3s n = %d | seed %-30s | at seed rho %+.4f | max found r = %.6f  rho(3/4) = %+.4f  v_crit = %.5f %s | c = %s" % (KIND, r["n"], r["seed"], 12*r["r0"] - 1 if r["r0"] > -8 else float("nan"), r["r"], 12*r["r"] - 1, 1 - 3*r["r"], "BROKEN" if r["r"] > 1/12 + 1e-9 else "", np.round(r["c"], 3).tolist()), flush=True)
            res.append(r); json.dump(res, open("joint_%s.json" % KIND.replace("+", "p"), "w"))
