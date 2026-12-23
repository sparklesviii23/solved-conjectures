"""One seabed for K1, M2 and S2 and all tidal ellipses, N(z) = 3e-3 exp(z / 2 km) 1/s, f = 5e-5 1/s (latitude 20 degrees).  Lengths in km.
python check_three_tides.py TIDE [n]    TIDE = 0, 1, 2 (K1, M2, S2).  Radiating solution on n+1 nodes (default 44; the design used 32), silent and plain seabed."""
import sys, numpy as np
from ocean import *
f, FREQ, DEPTH, TOP, NAMES = 5.0e-5, (7.2921e-5, 1.40519e-4, 1.45444e-4), 4.5, 1.5, ('K1', 'M2', 'S2')


def flank(tides=(0, 1, 2)): return Flank([Wave(lambda z: 3e-3 * np.exp(z / 2.), f, FREQ[i], DEPTH) for i in tides], 20., 600., TOP, DEPTH, 240, 9, 32)


if __name__ == '__main__':
    i = int(sys.argv[1]); n = int(sys.argv[2]) if len(sys.argv) > 2 else 44; F = flank((i,)); W = F.waves[0]; c = np.load('three_tides.npy'); nm = 20
    st = int(.5 * n * n * (F.r1 - F.r0) / float(W.T(F.top))); d, g = F.table(np.vstack([c, 0 * c]), st)
    a, b = (outgoing(W, d[:, j], g[:, j], F.r0, F.r1, F.top, n, nm=nm) for j in (0, 1))
    for s, x, y in zip((1, -1), a, b):
        q = x[1].sum() / y[1].sum(); q0 = x[1][:F.nm].sum() / y[1].sum(); good = q < 1e-3 and q0 < 1e-8
        print('%s %s s=%+d n=%d: power silent/plain, modes 1-%d: %.1e, cancelled modes 1-%d: %.1e, power plain %.1e silent %.1e' % ('PASS' if good else 'FAIL', NAMES[i], s, n, nm, q, F.nm, q0, y[1].sum(), x[1].sum()))
