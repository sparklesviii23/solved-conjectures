"""Floating-point side of the n = 4 proof: best lock value t*(z) of the library in n4lib.py (SDP at a point), cross-check against the
SOCP of core.py (kind Lin-15: same bases without the crude entries), and a scan of the sorted simplex."""
import sys, math
import numpy as np, cvxpy as cp
from n4lib import *
def best(z, allow=None):
    """min t s.t. lock at t; returns (t, W) with W[t] = {entry: weight}."""
    q = [cp.Variable(len(ENTRIES), nonneg=True) for _ in range(4)]; t = cp.Variable(); cons = [cp.sum(v) == 1 for v in q]; A = [0]*4
    for ti, (T, l) in enumerate(TRIPLES):
        for ei, e in enumerate(ENTRIES):
            if allow is not None and e[0] not in allow: cons.append(q[ti][ei] == 0); continue
            try: d = entry(list(z), T, l, e)
            except ZeroDivisionError: cons.append(q[ti][ei] == 0); continue
            for i, u in d.items():
                co = [j for j in range(4) if j != i]; f = z[l]**2/(1 - z[i]**2)
                if f < 1e-300: continue
                M = np.eye(3) if u == "I" else np.outer([u[j] for j in co], [u[j] for j in co]); A[i] = A[i] + q[ti][ei]*(f*M)
    for i in range(4):
        ze = np.array([z[j] for j in range(4) if j != i]); Q, _ = np.linalg.qr(np.c_[ze, np.eye(3)]); E = Q[:, 1:]
        if not isinstance(A[i], int): cons.append(t*np.eye(2) - E.T @ A[i] @ E >> 0)
    pr = cp.Problem(cp.Minimize(t), cons); pr.solve(solver=cp.CLARABEL)
    return float(t.value), [{ei: float(max(v.value[ei], 0)) for ei in range(len(ENTRIES)) if v.value[ei] > 1e-9} for v in q]
if __name__ == "__main__":
    from core import rv
    from n4 import fr
    rng = np.random.default_rng(1)
    for _ in range(4):
        x = rng.dirichlet(np.ones(4)); z = np.sqrt(x); t, W = best(z, allow=("G", "S", "B")); c, R = fr(x); print("x = %s | library SDP %.6f | core.py Lin-15 %.6f | with crude entries %.6f" % (np.round(x, 3).tolist(), t, rv(c, R, "Lin-15"), best(z)[0]))
    N = int(sys.argv[1]); pts = [(i/N, j/N, k/N, (N-i-j-k)/N) for i in range(N+1) for j in range(i, N+1) for k in range(j, N+1) if N-i-j-k >= k]; best_t = (0, None)
    for x in pts:
        if max(x) > 1 - 1e-9: continue
        t, W = best(np.sqrt(x))
        if t > best_t[0]: best_t = (t, x)
    print("scan of the sorted simplex, step 1/%d, %d points: largest library lock value %.6f at x = %s  (1/12 = %.6f)" % (N, len(pts), best_t[0], np.round(best_t[1], 4).tolist(), 1/12))
