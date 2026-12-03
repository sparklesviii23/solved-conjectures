"""No-min combinations (floating point) on the fixed pool (named frames + 192 saved maximisers of the previous folder).
(1) S:theta = theta P + (1-theta)/3 (L0+L1+L2), theta constant: per-frame best theta (grid of 21) and the worst frame of min_theta r.
(2) SD:a:b, theta = clip(a + b D_T, 0, 1): grid over (a, b); for each rule the largest r over the pool; print the best rules."""
import sys
import numpy as np
from multiprocessing import Pool
from core import *
from joint2 import pool_frames
P = pool_frames()
def f(a):
    kind, idx = a; nm, c, R = P[idx]
    try: return rv(c, R, kind)
    except Exception: return float("nan")
if __name__ == "__main__":
    ths = np.linspace(0, 1, 21); kinds = ["S:%.2f" % t for t in ths]
    with Pool(int(sys.argv[1])) as p:
        V = np.array(p.map(f, [(k, i) for k in kinds for i in range(len(P))])).reshape(len(kinds), len(P))
        print("constant theta: largest r over the pool, per theta:"); [print("   theta %.2f: %.6f  (v_crit %.5f)  fails on %d of %d" % (t, np.nanmax(v), 1 - 3*np.nanmax(v), int(np.sum(v > 1/12 + 1e-9)), len(P))) for t, v in zip(ths, V)]
        m = np.nanmin(V, axis=0); j = int(np.nanargmax(m)); print("best theta chosen per frame: largest min_theta r = %.6f (v_crit %.5f) at '%s' (theta %.2f); frames with min_theta r > 1/12: %d" % (m[j], 1 - 3*m[j], P[j][0], ths[int(np.nanargmin(V[:, j]))], int(np.sum(m > 1/12 + 1e-9))), flush=True)
        for nm in ("Hesse SIC (n = 9)", "flagged tetrahedron (n = 5)", "flagged trine (n = 4)"):
            j = [x[0] for x in P].index(nm); print("   %s: r(theta) = %s" % (nm, " ".join("%.4f" % v for v in V[::2, j])))
        rules = [(a, b) for a in np.linspace(-1, 2, 13) for b in np.linspace(-4, 4, 17)]; kinds = ["SD:%.3f:%.3f" % ab for ab in rules]
        W = np.array(p.map(f, [(k, i) for k in kinds for i in range(len(P))])).reshape(len(kinds), len(P)); mx = np.nanmax(W, axis=1); o = np.argsort(mx)[:8]
        print("theta = clip(a + b D_T, 0, 1): best rules by largest r over the pool:"); [print("   a %.3f b %.3f: largest r %.6f (v_crit %.5f) fails on %d" % (*rules[k], mx[k], 1 - 3*mx[k], int(np.sum(W[k] > 1/12 + 1e-9)))) for k in o]
