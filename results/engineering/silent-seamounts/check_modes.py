"""The total leftover falls when more modes are designed (case 4: R = 1.2, H = 3, F = 0.5).  usage: check_modes.py NM"""
import sys, numpy as np
from design import Mountain
nm = int(sys.argv[1]); M = Mountain(1.2, 3., .5, nm=nm, n=36 if nm <= 18 else 46, per=750 if nm <= 18 else 1200); c, e = M.solve(it=5, tol=1e-9, verbose=False); c = M.refine(c, n=56, per=1900, it=2, verbose=False)
q = M.residual(c, n=66, steps=int(2500 * (M.x1 - M.x0)), nm=36)[0][0].reshape(4, 36); k = np.arange(1, 37); E = (k * (q ** 2).sum(0)).sum(); q0 = M.residual(0 * c, n=52, steps=int(1600 * (M.x1 - M.x0)), nm=36)[0][0].reshape(4, 36)
print('%s modes designed %2d: largest amplitude in modes 1..36 %.1e, power %.1e (limit flank without design %.1e)' % ('PASS' if abs(q[:, :nm]).max() < 1e-7 else 'FAIL', nm, abs(q).max(), E, (k * (q0 ** 2).sum(0)).sum()))
