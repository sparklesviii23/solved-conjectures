"""Builds the silent seamounts of the paper and stores them.  usage: python build_mountains.py CASE  (0..4)"""
import sys, time
import numpy as np
from design import Mountain
CASES = [(5., 3., .5), (2., 1.6, .5), (5., 1.6, .9), (40., 1.6, .5), (1.2, 3., .5)]      # R, H, F  (flat top at depth 1)
i = int(sys.argv[1]); R, H, F = CASES[i]; t = time.time(); M = Mountain(R, H, F, nm=18, n=36, per=750); print('case', i, 'R', R, 'H', H, 'F', F)
c, e = M.solve(it=6, tol=1e-11); c = M.refine(c); np.savez('mountain_%d.npz' % i, R=R, H=H, F=F, nm=18, c=c); print('time %.0f' % (time.time() - t))
