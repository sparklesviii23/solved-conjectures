"""Re-evaluate search optima with the current code and diagnose negative values."""
import sys, json, numpy as np, warnings
warnings.filterwarnings('ignore')
from slicecone import Poly, analyse_slice
fn = sys.argv[1]
out = json.load(open(fn))
N = np.array([0, 0, 1.])
for r in out[:40]:
    k = r['k']; X = np.array(r['x']).reshape(k, 3)
    P = Poly(X); a = analyse_slice(P, N, 0.0)
    if a is None:
        print('k=%d %s: degenerate' % (k, r['mode'])); continue
    info = []
    for s in (+1, -1):
        rr = a[s]
        zmin = np.abs(X[:, 2]).min()
        info.append('side%+d tau=%+.3e m=%.3e m2=%.3e wind=%s ncorn=%d' % (s, rr['tau'], rr['margin'], rr['margin2'], rr['winding_ok'], len(rr['alphas'])))
    Lmin = a['lengths'].min() / a['lengths'].max()
    print('k=%2d %-8s old=%.4g | %s | %s | min|z|=%.2e minL/maxL=%.2e' % (k, r['mode'], r['f'], info[0], info[1], np.abs(X[:, 2]).min(), Lmin))
