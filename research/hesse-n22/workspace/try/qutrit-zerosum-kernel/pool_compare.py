"""Same pool, different column sets (floating point): what the positive-definite terms buy.  Reads <run>_pool.npz written by --save-pool."""
import sys, numpy as np
from scipy.optimize import linprog
def lp(M, A, nfree, bound=1e3):
    sc = np.maximum(np.abs(A).max(0), 1e-12); n = A.shape[1]
    res = linprog(np.r_[np.zeros(n), 1], A_ub=np.c_[A/sc, -np.ones(len(M))], b_ub=-M, bounds=[(-bound, bound)]*nfree + [(0, bound)]*(n - nfree) + [(None, None)], method="highs"); return res.x[-1]
for f in sys.argv[1:]:
    d = np.load(f); M, Phi, NZ, NP = d["M"], d["Phi"], int(d["NZ"]), int(d["NPSD"]); third = (NP - 21)  # columns: 3 per m = 2..6 (one-ray weight), then 3 per m = 0..6 (pair weight)
    print("%s: pool %d, %d zero-sum + %d PSD columns" % (f, len(M), NZ, NP))
    print("   zero-sum only                          t = %+.6f" % lp(M, Phi[:, :NZ], NZ))
    print("   + mu/lmax/lmin(Y_c) Z_m(x_ab), m>=2    t = %+.6f" % lp(M, Phi[:, :NZ + third], NZ))
    print("   + pair-weighted Z_m, m>=0 (no one-ray) t = %+.6f" % lp(M, np.c_[Phi[:, :NZ], Phi[:, NZ + third:]], NZ))
    print("   + all PSD columns                      t = %+.6f" % lp(M, Phi, NZ))
    print("   all PSD columns with FREE sign (invalid as a proof; shows what the sign constraint costs)  t = %+.6f" % lp(M, Phi, NZ + NP))
