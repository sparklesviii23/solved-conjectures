"""One seabed that is silent for M2 and S2 and all tidal ellipses.  Case c: constant N.  Case e: N(z) = 3e-3 exp(z / 2 km) 1/s.  Lengths in km."""
import sys, numpy as np
from ocean import *
f, FREQ, DEPTH, TOP = 7.0263e-5, (1.40519e-4, 1.45444e-4), 4.5, 1.5
PROF = {'c': lambda z: 1e-3 + 0 * z, 'e': lambda z: 3e-3 * np.exp(z / 2.)}
CASE = {'c': (20., 310., 130, 8, 32), 'e': (20., 340., 140, 8, 32)}          # radius of the flat top, foot radius, splines, cancelled modes, grid


def flank(case):
    r0, r1, nb, nm, n = CASE[case]; return Flank([Wave(PROF[case], f, w, DEPTH) for w in FREQ], r0, r1, TOP, DEPTH, nb, nm, n)


if __name__ == '__main__':
    F = flank(sys.argv[1]); c, e = F.solve(it=8, tol=3e-12, smooth=4); np.save('two_tides_%s.npy' % sys.argv[1], c); print('largest cancelled amplitude', e)
