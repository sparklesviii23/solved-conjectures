"""n = 4 warmup (floating point).  A four-ray Parseval frame in C^3 is the row set of an isometry V (4x3) with V V^* = I - |z><z|,
z a unit vector of C^4; phases of z are a gauge, so the family is the simplex x_i = |z_i|^2 >= 0, sum x_i = 1:
   c_i = 1 - x_i,   |<psi_i|psi_j>|^2 = x_i x_j / ((1 - x_i)(1 - x_j)),   w(triple omitting l) = x_l,   D = x_l / prod_{i != l} (1 - x_i).
Full scan of the simplex (step 1/N) for the given kinds; prints the maximum and its location, and the value along two lines."""
import sys
import numpy as np
from multiprocessing import Pool
from core import *
def fr(x):
    z = np.sqrt(np.asarray(x, float)); q, _ = np.linalg.qr(np.c_[z, np.eye(4)]); return frame(q[:, 1:4].astype(complex))
def f(a):
    kind, x = a
    try:
        c, R = fr(x); return rv(c, R, kind)
    except Exception: return float("nan")
if __name__ == "__main__":
    N = int(sys.argv[1]); kinds = sys.argv[3:]; pts = [(i/N, j/N, k/N, (N - i - j - k)/N) for i in range(N + 1) for j in range(i, N + 1 - i) for k in range(j, N + 1 - i - j) if N - i - j - k >= k]
    pts = [p for p in pts if max(p) < 1 - 1e-9 and sorted(p)[1] > 0]      # sorted x, at least three non-zero entries (else no weighted triple)
    c, R = fr((1/3, 1/3, 1/3, 0)); print("check: x = (1/3,1/3,1/3,0) gives c = %s (flagged trine)" % np.round(np.sort(c), 4).tolist())
    with Pool(int(sys.argv[2])) as p:
        for kind in kinds:
            v = np.array(p.map(f, [(kind, x) for x in pts])); j = int(np.nanargmax(v)); o = np.argsort(-np.nan_to_num(v))[:5]
            print("%-8s simplex step 1/%d, %d points (%d solver failures) | max r = %.6f  v_crit = %.5f at x = %s | r at flagged trine %.6f" % (kind, N, len(pts), int(np.sum(v != v)), v[j], 1 - 3*v[j], np.round(pts[j], 4).tolist(), f((kind, (1/3, 1/3, 1/3, 0)))))
            print("         next: " + "; ".join("%.6f at %s" % (v[k], np.round(pts[k], 3).tolist()) for k in o[1:]))
            print("         line x = (t, t, t, 1-3t)/..: " + " ".join("t=%.2f:%.5f" % (t, f((kind, (t, t, t, 1 - 3*t)))) for t in (0.05, 0.15, 0.25, 0.30, 0.3333)), flush=True)
            print("         line x = ((1-u)/3 x3, u): " + " ".join("u=%.2f:%.5f" % (u, f((kind, ((1-u)/3,)*3 + (u,)))) for u in (0., 0.02, 0.05, 0.1, 0.25)), flush=True)
