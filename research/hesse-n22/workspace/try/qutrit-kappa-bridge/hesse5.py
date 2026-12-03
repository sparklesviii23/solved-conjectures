import numpy as np
from itertools import combinations
from lock import hesse
from kappa import kappa_star
H = hesse(); pts = [(a, b) for a in range(3) for b in range(3)]
line = lambda T: all(sum(pts[i][k] for i in T) % 3 == 0 for k in range(2))
for S in combinations(range(9), 5):
    nl = [T for T in combinations(S, 3) if line(T)]
    if len(nl) == 1:
        k, w = kappa_star(H[list(S)]); w = w/w.sum()
        print("subset", S, "line", nl[0], "kappa* %.6f" % k, "weights", np.round(w, 5), "eigs", np.round(np.linalg.eigvalsh(sum(wi*np.outer(r, r.conj()) for wi, r in zip(w, H[list(S)]))), 5)); break
for S in combinations(range(9), 4):
    if not any(line(T) for T in combinations(S, 3)):
        k, w = kappa_star(H[list(S)]); w = w/w.sum(); print("4-subset", S, "kappa* %.6f (2+sqrt3 = %.6f)" % (k, 2+3**.5), "weights", np.round(w, 5)); break
