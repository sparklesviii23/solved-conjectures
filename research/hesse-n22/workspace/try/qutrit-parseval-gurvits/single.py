"""Part 2 (floating point): the single-triple ratio R(T) = max over (Y_i, Y_j, Y_k) of UB(T; Y)/(mu_i + mu_j + mu_k), against D_T.
A triple satisfies the inequality on its own iff R(T) <= 1/12 = 0.08333. Random triples plus the two-parameter family (pair overlap t, third ray orthogonal)."""
import sys, numpy as np
from pg import *
def RT(R3, kind, rng):
    c = np.ones(3); Ts = [(0, 1, 2)]; wt = np.array([1.]); Vall = np.array([perp_basis(r) for r in R3])
    if kind == "EX":
        lib = starts(R3, Ts[0]); rows = {0: sum((rows_for(Vall, U, False) for U in lib), [])}
        for it in range(60):
            val, y = solve(c, R3, rows, wt, Ts); Ys = lift(R3, y); U = min((jacobi(U0, Ys) for U0 in lib[:4] + lib[-1:] + [haar(rng) for _ in range(4)]), key=lambda U: loss(U, Ys)); l = loss(U, Ys)
            if l > val - 1e-9: return l
            lib.append(U); rows[0] += rows_for(Vall, U, False)
        return l
    return solve(c, R3, {0: bound_rows(R3, Ts[0], kind, Vall)}, wt, Ts)[0]
if __name__ == "__main__":
    rng = np.random.default_rng(4); pts = []
    for k in range(int(sys.argv[1]) if len(sys.argv) > 1 else 400):
        G = rng.normal(size=(3, 3)) + 1j*rng.normal(size=(3, 3))
        if k % 2: G = polar(G) + rng.uniform(0, 1.2)*G                      # spread D over (0, 1)
        R3 = G/np.linalg.norm(G, axis=1)[:, None]; D = abs(np.linalg.det(R3))**2; pts.append((D, RT(R3, "F4", rng), RT(R3, "G1+", rng), RT(R3, "EX", rng)))
    pts = np.array(pts); print("R(T) = max_Y UB/mu_T on %d random triples; pass alone iff R <= 0.08333" % len(pts)); print("  D_T bin      count |  F4: min   max  |  G1+: min   max  |  EX: min   max")
    for lo in np.arange(0, 1, 0.1):
        m = (pts[:, 0] >= lo) & (pts[:, 0] < lo + 0.1)
        if m.sum(): print("  [%.1f, %.1f)   %4d  |  %.4f %.4f  |  %.4f %.4f   |  %.4f %.4f" % (lo, lo + 0.1, m.sum(), pts[m, 1].min(), pts[m, 1].max(), pts[m, 2].min(), pts[m, 2].max(), pts[m, 3].min(), pts[m, 3].max()))
    for j, nm in ((1, "F4"), (2, "G1+"), (3, "EX")):
        ok = pts[:, j] <= 1/12; print("  %-3s: smallest D_T that passes alone %.4f | largest D_T that fails alone %.4f | max of R(T)*... R(T) vs (1-D): max R/(1-D) %.4f" % (nm, pts[ok, 0].min() if ok.any() else np.nan, pts[~ok, 0].max() if (~ok).any() else np.nan, (pts[:, j]/(1 - pts[:, 0])).max()))
    np.save("single_triples.npy", pts)
