"""Branch-activity audit (floating point): which of the 12 branches of G1+ are active at the saddle point.
For each frame: solve the G1+ SOCP at tight tolerance, report per branch type (a) total dual weight (the primal mixture weight on that
branch, summed over triples with w_T) and (b) the number of weighted triples on which the branch is tight (within 1e-7 of the minimum).
Branch names are positional; the audit also classes anchored branches as L (basis-free plane, the two columns other than the anchor)
or X (a plane containing the anchor column).  Also checks solve2 against pg.r_value and L_s against the anchored-Lowdin version."""
import sys, json
import numpy as np
from core import *
from atlas_frames import atlas
def cls(b):
    if b[0] == "P": return "polar Givens"
    s = int(b[1]); return "anchored, plane without anchor (= L)" if str(s) not in b[2:] else "anchored, plane with anchor"
def frames():
    out = named()
    for fid, zone, Y, vt, dm in atlas():
        if fid == "X01-01550": c = np.linalg.norm(Y, axis=1)**2; out.append(("atlas X01-01550 (n = 9)", c, Y/np.sqrt(c)[:, None])); break
    return out
if __name__ == "__main__":
    for name, c, R in frames():
        r, y, info = solve2(c, R, "G1+", tol=1e-12, want_dual=True); r0 = r_value(c, R, "G1+")[0]
        print("=== %s | G1+ r = %.9f (pg.r_value %.9f) | v_crit %.6f | weighted triples %d" % (name, r, r0, 1 - 3*r, len(info)))
        tot = {}; tight = {}; ntight = []
        for q, d in info.items():
            names = [next(iter(cu)) for cu in d["cuts"]]; m = d["bound"]; t = [b for b in names if d["vals"][b] < m + 1e-7]; ntight.append(len(t))
            for ic, b in enumerate(names): tot[cls(b)] = tot.get(cls(b), 0.) + d["dual"][ic]*d["w"]
            for b in t: tight[cls(b)] = tight.get(cls(b), 0) + 1
        for k in ("polar Givens", "anchored, plane without anchor (= L)", "anchored, plane with anchor"):
            print("    %-40s dual weight %.6f | tight on %d (triple, branch) pairs" % (k, tot.get(k, 0.), tight.get(k, 0)))
        print("    tight branches per triple: min %d max %d" % (min(ntight), max(ntight)))
        if len(info) <= 6:
            for q, d in info.items():
                names = [next(iter(cu)) for cu in d["cuts"]]
                print("      T %s D %.4f bound %.7f | " % (d["T"], d["D"], d["bound"]) + " ".join("%s:%.5f(%.3f)" % (b, d["vals"][b], d["dual"][ic]) for ic, b in enumerate(names)))
        print("    y = %s" % np.round(y, 6).tolist())
        for kind in ("F1", "G1", "Core-3", "Core-4", "Core-6", "Core-9"):
            print("    %-7s r = %.7f  v_crit = %.5f  rho(3/4) = %+.4f" % (kind, rv(c, R, kind), 1 - 3*rv(c, R, kind), 12*rv(c, R, kind) - 1))
        sys.stdout.flush()
