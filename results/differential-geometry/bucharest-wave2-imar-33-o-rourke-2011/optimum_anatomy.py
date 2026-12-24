"""Anatomy of search optima: ratios tau_j/eps_j (Lemma A sharp case = all +-1), relative
thickness, and which side is worst."""
import sys, json, numpy as np, warnings
warnings.filterwarnings('ignore')
from slicecone import Poly, analyse_slice
out = json.load(open(sys.argv[1]))
for r in out[:int(sys.argv[2]) if len(sys.argv) > 2 else 6]:
    X = np.array(r['x']).reshape(-1, 3); P = Poly(X)
    a = analyse_slice(P, np.array([0, 0, 1.]), 0.0, eps=0.0)
    pts = a['sl']['pts']; n = np.array([0, 0, 1.])
    u = pts - np.roll(pts, 1, 0); w = np.roll(pts, -1, 0) - pts
    eps = np.abs(np.arctan2(np.cross(u, w)[:, 2], np.einsum('ij,ij->i', u, w)))
    diam = np.ptp(X, axis=0).max()
    for s in (+1, -1):
        al = a[s]['alphas'] if s == 1 else a[s]['alphas'][::-1]
        ratio = (np.pi - al) / np.where(eps > 1e-12, eps, np.nan)
        print('k=%2d %-8s side%+d margin2=%.3e tau=%+.3f  tau_j/eps_j=%s  min|z|/diam=%.1e' % (
            r['k'], r['mode'], s, a[s]['margin2'], a[s]['tau'], np.array2string(ratio, precision=3), np.abs(X[:, 2]).min() / diam))
