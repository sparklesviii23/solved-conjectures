"""Floating point: all five bounds on the named Parseval frames, with cross-checks of the model."""
import time, numpy as np
from pg import *
rng = np.random.default_rng(0)
for name, c, R in named() + [("random n = 7", *frame(rng.normal(size=(7, 3)) + 1j*rng.normal(size=(7, 3))))]:
    Ts, wt, D = gurvits(c, R); cb = max(abs(sum(wt[q] for q, T in enumerate(Ts) if i in T) - c[i]) for i in range(len(c)))
    print("=== %s | Parseval defect %.1e | sum w - 1 = %.1e | max_i |sum_{T ni i} w - c_i| = %.1e" % (name, check_parseval(c, R), wt.sum() - 1, cb))
    for kind in ("F1", "F4", "G1", "G1+"):
        t = time.time(); r, y = r_value(c, R, kind); dt = time.time() - t
        chk = sum(wt[q]*ub_direct(R, y, Ts[q], kind) for q in range(len(Ts)) if wt[q] > 1e-14)/float(np.sum(c*2*y[:, 0]))
        print("   %-3s r = %.6f  rho(3/4) = %+.4f  v_crit = %.5f   (rebuilt from explicit bases %.6f, %.2fs)" % (kind, r, 12*r - 1, 1 - 3*r, chk, dt))
    t = time.time(); r, val, y = r_exact(c, R, rng); print("   EX  r = %.6f  rho(3/4) = %+.4f  v_crit = %.5f   (master %.6f, %.1fs)" % (r, 12*r - 1, 1 - 3*r, val, time.time() - t), flush=True)
