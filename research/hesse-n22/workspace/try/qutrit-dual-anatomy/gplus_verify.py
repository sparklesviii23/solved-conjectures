"""Floating-point consistency check of the SOCP model of G1+: at the SOCP-optimal Y, rebuild each triple's bound by actually
performing the Givens rotation (numpy eigh on the 2x2 block) and evaluating the loss of the resulting orthonormal basis."""
import json
import numpy as np
from avg import *
from gate import weight, conf
from gplus import A_plus, starts
def direct(R, wt, live, y):
    Yh = lift(R, y); tot = 0.; den = 0.
    for q, T in enumerate(triples(len(R))):
        if wt[q] <= 1e-15 or not all(live[i] for i in T): continue
        Ys = Yh[list(T)]; best = 9.
        for U in starts(R, T):
            assert np.allclose(U.conj().T @ U, np.eye(3), atol=1e-9)
            for a, b in ((0, 1), (0, 2), (1, 2)):
                W = U[:, [a, b]]; ev, E = np.linalg.eigh(W.conj().T @ (Ys[a] - Ys[b]) @ W); U2 = U.copy(); U2[:, a] = W @ E[:, 0]; U2[:, b] = W @ E[:, 1]
                assert np.allclose(U2.conj().T @ U2, np.eye(3), atol=1e-9); best = min(best, loss(U2, Ys))
        mu = sum(2*y[i, 0] for i in T); tot += wt[q]*best; den += wt[q]*TAU*mu
    return tot/den - 1
S = sets()[:2] + [("polished k=7 extremal", conf(np.array(sorted(json.load(open("gplus_polish.json")), key=lambda r: -r["rho"])[0]["x"])))]
for name, R in S:
    ks, wt, live = weight(R, "www D"); rho, y = A_plus(R, wt, live, rel=True); print("%-28s SOCP rho %+.8f | rebuilt from explicit orthonormal bases %+.8f" % (name, rho, direct(R, wt, live, y)))
