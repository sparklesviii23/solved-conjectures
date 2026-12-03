"""Local feasibility gate on the initial pool for nested bases (floating point): the 9 requested terms, and the systematic family at x-degree 0..XDEG."""
import numpy as np, torch
import zerosum_gpu as z
from scipy.optimize import linprog
dev = torch.device("cpu"); g = torch.Generator().manual_seed(0); psi, Y, lab = z.initial_pool(dev, g, "core4"); M, Phi = z.rows_of(psi, Y, "core4")
def lp(cols, bound=1e3):
    A = Phi[:, cols]; sc = np.maximum(np.abs(A).max(0), 1e-12); res = linprog(np.r_[np.zeros(len(cols)), 1], A_ub=np.c_[A/sc, -np.ones(len(M))], b_ub=-M, bounds=[(-bound, bound)]*len(cols) + [(None, None)], method="highs")
    d = -np.asarray(res.ineqlin.marginals); top = np.argsort(-d)[:5]; return res.x[-1], [(lab[i], round(float(d[i]), 3), round(float(M[i]), 4)) for i in top if d[i] > 1e-9]
print("pool %d points; largest main term over the pool %+.5f (no zero-sum terms: t = that)" % (len(M), M.max()))
for name, cols in (("requested Phi_1..9", list(range(9))), ("requested + degree 0 (28 terms)", list(range(28))), ("requested + degree <= 1 (47)", list(range(47))), ("requested + degree <= 2 (66)", list(range(66)))):
    t, top = lp(cols); print("%-34s t = %+.6f  %s | binding: %s" % (name, t, "FEASIBLE on pool" if t <= 1e-9 else "INFEASIBLE on pool", top))
