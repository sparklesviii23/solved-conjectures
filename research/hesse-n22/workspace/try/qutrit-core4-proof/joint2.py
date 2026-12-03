"""Joint Parseval-frame adversary for the stripped cores (floating point). Same search as ../qutrit-parseval-gurvits/joint.py:
CMA-ES on an (n,3) complex matrix mapped to a Parseval frame by Lowdin; the inner maximum over Y is the exact SOCP (core.solve2).
Seeds per n: Hesse, flagged tetrahedron, flagged trine (padded / truncated), perturbed tetrahedron, the G1+ and G1 maximisers of the
previous folder for this n, and random.   argv: kind, evals, procs, [n list].
Mode 'screen' (argv[1] == screen, then kinds...): evaluate kinds on a fixed pool (named frames + all 192 maximisers saved in
../qutrit-parseval-gurvits/joint_*.json) and print the largest r per kind."""
import sys, json
import numpy as np
from multiprocessing import Pool
from core import *
PREV = "../qutrit-parseval-gurvits/joint_%s.json"
def tofr(x, n): return frame((x[:3*n] + 1j*x[3*n:]).reshape(n, 3))
def val(x, n, kind):
    G = (x[:3*n] + 1j*x[3*n:]).reshape(n, 3)
    try:
        if np.linalg.svd(G, compute_uv=False)[-1] < 1e-6: return 9.
        c, R = frame(G)
        if len(c) < 3: return 9.
        r = rv(c, R, kind); return 9. if r != r else -r
    except Exception: return 9.
def seed(n, j, rng):
    g = lambda *s: rng.normal(size=s) + 1j*rng.normal(size=s); nm = named()
    if j < 3:
        name, c, R = nm[j]; G = np.sqrt(c)[:, None]*R
        if len(G) >= n: G = G[:n] + 0.02*g(n, 3) if len(G) > n else G + 0.0*G
        else: G = np.vstack([G, 0.05*g(n - len(G), 3)])
        return name.split(" (")[0], G
    if j == 3: name, c, R = nm[1]; G = np.sqrt(c)[:, None]*R; G = (np.vstack([G, 0.3*g(n - 5, 3)]) if n >= 5 else G[:n]) + 0.05*g(n, 3); return "flagged tetrahedron, perturbed", G
    if j in (4, 5):
        k = ("G1p", "G1")[j - 4]; m = min(n, 9); r = max((r for r in json.load(open(PREV % k)) if r["n"] == m), key=lambda r: r["r"]); x = np.array(r["x"]); G = (x[:3*m] + 1j*x[3*m:]).reshape(m, 3)
        return "previous %s maximiser%s" % (k, "" if m == n else " (n = 9, padded)"), (G if m == n else np.vstack([G, 0.05*g(n - m, 3)]))
    return "random", g(n, 3)
def run(a):
    import cma
    n, j, kind, EV = a; rng = np.random.default_rng(1000*n + j); name, G0 = seed(n, j, rng); x0 = np.r_[G0.real.ravel(), G0.imag.ravel()]; f0 = val(x0, n, kind); best = (f0, x0)
    for sig in (0.08, 0.015):
        es = cma.CMAEvolutionStrategy(best[1], sig, {'seed': 1 + 100*n + j, 'verbose': -9, 'maxfevals': EV//2, 'popsize': 16}); es.optimize(lambda x: val(x, n, kind))
        if es.result.fbest < best[0]: best = (es.result.fbest, es.result.xbest)
    x = np.array(best[1]); c, R = tofr(x, n)
    return dict(n=n, seed=name, r0=float(-f0), r=float(-best[0]), c=np.sort(c)[::-1].tolist(), x=x.tolist())
def pool_frames():
    out = [(nm, c, R) for nm, c, R in named()]
    for k in ("F1", "F4", "G1", "G1p"):
        for r in json.load(open(PREV % k)): out.append(("%s n=%d %s" % (k, r["n"], r["seed"]), *tofr(np.array(r["x"]), r["n"])))
    return out
def scr(a):
    kind, (nm, c, R) = a
    try: return kind, nm, len(c), rv(c, R, kind)
    except Exception: return kind, nm, len(c), float("nan")
if __name__ == "__main__":
    if sys.argv[1] == "screen":
        P = pool_frames(); kinds = sys.argv[2:]
        with Pool(12) as p: res = p.map(scr, [(k, f) for k in kinds for f in P])
        for k in kinds:
            rs = [(r, nm, n) for kk, nm, n, r in res if kk == k and r == r]; r, nm, n = max(rs); nb = sum(x[0] > 1/12 + 1e-9 for x in rs)
            print("%-12s pool of %d | fails 3/4 on %d | largest r %.6f  v_crit %.5f  (%s)" % (k, len(rs), nb, r, 1 - 3*r, nm), flush=True)
        sys.exit()
    kind = sys.argv[1]; EV = int(sys.argv[2]); ns = [int(k) for k in sys.argv[4].split(",")] if len(sys.argv) > 4 else [4, 5, 6, 7, 8, 9]; res = []; tagk = kind.replace("+", "p").replace(":", "_")
    with Pool(int(sys.argv[3])) as p:
        for r in p.imap_unordered(run, [(n, j, kind, EV) for n in ns for j in range(8)]):
            print("%-8s n = %d | seed %-30s | at seed r %.6f | max found r = %.6f  rho(3/4) = %+.4f  v_crit = %.5f %s | c = %s" % (kind, r["n"], r["seed"], r["r0"], r["r"], 12*r["r"] - 1, 1 - 3*r["r"], "BROKEN" if r["r"] > 1/12 + 1e-9 else "", np.round(r["c"], 3).tolist()), flush=True)
            res.append(r); json.dump(res, open("joint_%s.json" % tagk, "w"))
