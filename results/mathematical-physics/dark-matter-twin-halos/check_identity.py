"""Certificate 1: the closed form f1 is positive and gives the same projected density P(R,v) as model 2."""
import numpy as np, sys
from scipy.special import hyp2f1
from twin import *
c = float(sys.argv[1]); big = c > 2.2; F = Table(c, 40 if big else 28, nr=48 if big else 28, nt=28 if big else 14, na=20 if big else 10)
g = np.sin(np.pi/2*(np.arange(10)+.5)/10); q = dict(nz=100, nr=30, na=64) if big else dict(nz=56, nr=20, na=40)
rows = [abs(P1(R, v, c, F, **q)/P2(R, v, c)-1) for R in g for v in g*np.sqrt(W2(R*R, c))]
L = Lmax(c)*np.linspace(0, 1, 41)[:, None]; E2 = 2*L+(1-c*L*L-2*L)*np.linspace(0, 1-1e-9, 41)[None, :]; h = f1(E2, np.broadcast_to(L, E2.shape), c, 40, 24, 16)
ed = abs(h[:-1, -1]-np.sqrt((1-c*c*L[:-1, 0]**2)/(1+c))).max(); ce = abs(h[0, 0]-hyp2f1(-.5, 1.5, 1, -c))
tol = 1e-10 if c <= 1 else 1e-7 if c <= 2 else 1e-4; ok = max(rows) < tol and h[:-1].min() > 0 and ed < 1e-6 and ce < 1e-9
print('%s c=%.2f  max |P1/P2-1| at 100 (R,v) points: %.1e (table error %.0e)  min f1 = %.4f  max f1 = %.4f  edge value error %.0e  centre value error %.0e' % ('PASS' if ok else 'FAIL', c, max(rows), F.err, h[:-1].min(), h.max(), ed, ce)); sys.exit(not ok)
