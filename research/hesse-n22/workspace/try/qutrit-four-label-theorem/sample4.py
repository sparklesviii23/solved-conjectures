"""Stage 2 (floating point): four-label lock value on sampled four-ray configurations, with simple invariants.
argv: samples, seed."""
import sys, json
from itertools import combinations
import numpy as np
from lock import Lock, hesse
L4 = Lock(4)
def invariants(R):
    G = R.conj() @ R.T; A = abs(G); iu = np.triu_indices(4, 1)
    dets = [np.linalg.det(G[np.ix_(T, T)]).real for T in combinations(range(4), 3)]
    return dict(tmax=float(A[iu].max()), tmin=float(A[iu].min()), dmin=float(min(dets)), dmax=float(max(dets)), l3=float(np.sort(np.linalg.eigvalsh(G))[1]),
                frob=float(np.linalg.norm(G - np.eye(4))))
def sample(rng):
    kind = rng.integers(0, 4); g = lambda *s: rng.normal(size=s) + 1j*rng.normal(size=s)
    if kind == 0: X = g(4, 3)
    elif kind == 1: X = np.eye(3)[[0, 1, 2, 0]] + rng.uniform(0.2, 1.2)*g(4, 3)           # near a basis plus one
    elif kind == 2:
        H = hesse(); S = list(rng.choice(9, 4, replace=False)); X = H[S] + rng.uniform(0, 0.5)*g(4, 3)
    else: X = g(4, 3) + rng.uniform(0, 2)*g(1, 3)                                          # clustered toward one direction
    return X/np.linalg.norm(X, axis=1)[:, None]
if __name__ == "__main__":
    n, seed = int(sys.argv[1]), int(sys.argv[2]); rng = np.random.default_rng(seed); rows = []
    for k in range(n):
        R = sample(rng); v = L4.best(R, lo=0.0, hi=1.0, steps=14)[0]; inv = invariants(R); inv["v"] = float(v); rows.append(inv)
    json.dump(rows, open("sample4_%d.json" % seed, "w"))
    a = lambda key: np.array([r[key] for r in rows]); v = a("v")
    print("samples", n, "pass 3/4:", int((v >= 0.75).sum()))
    for t in (0.40, 0.45, 0.50, 0.55, 0.60):
        for d in (0.0, 0.2, 0.3, 0.375):
            m = (a("tmax") <= t) & (a("dmin") >= d)
            if m.sum(): print("  tmax <= %.2f, dmin >= %.3f: %4d samples, min value %.4f, failures %d" % (t, d, m.sum(), v[m].min(), int((v[m] < 0.75).sum())))
    for c in (0.3, 0.4, 0.5):
        m = a("l3") >= c
        if m.sum(): print("  second-smallest eigenvalue of G_4 >= %.1f: %4d samples, min value %.4f, failures %d" % (c, m.sum(), v[m].min(), int((v[m] < 0.75).sum())))
