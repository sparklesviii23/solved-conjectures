"""python check_two_tides.py CASE   (c: constant N, e: N decays with depth).  Radiating solution for the designed and the plain seabed, M2 and S2, s = +1 and -1."""
import sys
from build_two_tides import *
case = sys.argv[1]; F = flank(case); c = np.load('two_tides_%s.npy' % case); n = int(sys.argv[2]) if len(sys.argv) > 2 else 44; nm = 20; ok = True; tot = np.zeros(2)
for W, name in zip(F.waves, ('M2', 'S2')):
    st = int(.5 * n * n * (F.r1 - F.r0) / float(W.T(F.top))); d, g = F.table(np.vstack([c, 0 * c]), st)
    a, b = (outgoing(W, d[:, i], g[:, i], F.r0, F.r1, F.top, n, nm=nm) for i in (0, 1))
    for s, x, y in zip((1, -1), a, b):
        q = x[1].sum() / y[1].sum(); q0 = x[1][:F.nm].sum() / y[1].sum(); tot += (x[1].sum(), y[1].sum()); ok &= q < 1e-5
        print('%s %s s=%+d: power silent/plain, modes 1-%d: %.1e, cancelled modes 1-%d: %.1e, largest amplitude plain %.1e silent %.1e' % ('PASS' if q < 1e-5 else 'FAIL', name, s, nm, q, F.nm, q0, abs(y[0]).max(), abs(x[0]).max()), flush=True)
r = np.linspace(F.r0, F.r1, 4001); d = F.table(c, 2000)[0][:, 0]; sl = np.gradient(d, r); print('depth %.3f to %.3f km, largest slope %.4f (%.1f degrees), steepness %.2f' % (d.min(), d.max(), abs(sl).max(), np.degrees(np.arctan(abs(sl).max())), max(abs(W.T(d, 1) * sl).max() for W in F.waves)))
