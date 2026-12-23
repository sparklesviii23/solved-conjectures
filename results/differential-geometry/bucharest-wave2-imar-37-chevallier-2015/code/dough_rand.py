# dough LP on random polytopes K in R^3 (isotropic-normalised): max over lambda of min_u [alpha - lambda(C_K(u))]
import numpy as np
from dough_lp import run
rng = np.random.default_rng(11)
def iso(P):
    c = P.mean(0); C = np.cov((P-c).T); w, V = np.linalg.eigh(C); return (P-c)@V@np.diag(w**-0.5)@V.T
best = {}
for k in range(24):
    n = rng.integers(4, 11); K = iso(rng.normal(size=(n,3)) * rng.uniform(0.3, 1.5, 3))
    row = []
    for a in [0.25, 0.4, 0.45]:
        s, lam, P = run(K, a, nU=900, npts=1500, seed=k)
        row.append(round(s,4)); best[a] = max(best.get(a,-9), s)
    print(k, n, row, flush=True)
print('max s per alpha', best)
