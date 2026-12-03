"""EX (exact per-triple optimum, floating point): is Hesse or the flagged tetrahedron the worst Parseval frame for the Gurvits average?
(a) EX at the worst frames found by the closed-form sweeps; (b) random Parseval perturbations of Hesse and of the flagged tetrahedron
(also with extra small rays); (c) random Parseval frames n = 4..9.  argv: procs."""
import sys, json, glob
import numpy as np
from multiprocessing import Pool
from pg import *
def job(a):
    tag, G, seed = a; rng = np.random.default_rng(seed); c, R = frame(G); r = r_exact(c, R, rng)[0]; return tag, len(c), float(r), np.sort(c)[::-1].round(3).tolist()
if __name__ == "__main__":
    rng = np.random.default_rng(8); g = lambda *s: rng.normal(size=s) + 1j*rng.normal(size=s); jobs = []; nm = named()
    for name, c, R in nm: jobs.append((name, np.sqrt(c)[:, None]*R, 0))
    for f in sorted(glob.glob("joint_*.json")):
        rows = json.load(open(f))
        for n in sorted({r["n"] for r in rows}):
            r = max((r for r in rows if r["n"] == n), key=lambda r: r["r"]); x = np.array(r["x"]); jobs.append(("worst of %s n=%d" % (f[6:-5], n), (x[:3*n] + 1j*x[3*n:]).reshape(n, 3), 1))
    for name, c, R in nm[:2]:
        G = np.sqrt(c)[:, None]*R
        for eps in (0.01, 0.03, 0.08):
            for k in range(8): jobs.append(("%s + %.2f noise" % (name.split(" (")[0], eps), G + eps*g(*G.shape), 10 + k))
        for k in range(6): jobs.append(("%s + 1 small ray" % name.split(" (")[0], np.vstack([G, rng.uniform(0.05, 0.4)*g(1, 3)]), 30 + k))
    for n in (4, 5, 6, 7, 8, 9):
        for k in range(8): jobs.append(("random n=%d" % n, g(n, 3), 50 + k))
    with Pool(int(sys.argv[1])) as p: out = p.map(job, jobs, chunksize=1)
    json.dump(out, open("ex_local.json", "w")); groups = {}
    for tag, n, r, c in out: groups.setdefault(tag, []).append(r)
    for tag, rs in groups.items(): print("%-40s %2d frames | EX r max %.6f min %.6f | worst v_crit %.5f" % (tag, len(rs), max(rs), min(rs), 1 - 3*max(rs)))
    tag, n, r, c = max(out, key=lambda t: t[2]); print("overall largest EX r: %.6f (v_crit %.5f) at '%s', n = %d, c = %s" % (r, 1 - 3*r, tag, n, c))
