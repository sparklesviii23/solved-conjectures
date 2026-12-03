import time, numpy as np
from itertools import combinations
from lock import hesse, Lock
from kappa import kappa_star, kappa_one
H = hesse(); pts = [(a, b) for a in range(3) for b in range(3)]
line = lambda T: all(sum(pts[i][k] for i in T) % 3 == 0 for k in range(2))
for K in (6, 7):
    rows = {}
    for S in combinations(range(9), K):
        ks, w = kappa_star(H[list(S)]); nl = sum(line(T) for T in combinations(S, 3)); rows.setdefault(nl, []).append((round(ks, 4), round(kappa_one(H[list(S)]), 4), np.round(np.sort(w/w.sum()), 3).tolist()))
    for nl, r in sorted(rows.items()): print("Hesse %d-subsets with %d lines: count %d  kappa* %s  kappa_1 %s  weights e.g. %s" % (K, nl, len(r), sorted({x[0] for x in r}), sorted({x[1] for x in r}), r[0][2]))
L6 = Lock(6); t = time.time()
S = next(S for S in combinations(range(9), 6) if kappa_star(H[list(S)])[0] < 2.01)
print("Hesse six-subset with kappa* 2: lock value %.5f  (%.1fs per value)" % (L6.best(H[list(S)], lo=0.6, hi=0.95, steps=11)[0], time.time()-t))
