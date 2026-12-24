"""V6: hypothesis (1) of the proof on real slices: |pi - alpha_j| <= eps_j (exterior angle of Q
at c_j), both sides, generic planes and planes through 1 or 2 vertices.  Reports worst ratio."""
import numpy as np, warnings
warnings.filterwarnings('ignore')
from slicecone import Poly, analyse_slice
rng = np.random.default_rng(21)
worst = -9; cnt = 0; vis_fail = 0
for t in range(4000):
    k = rng.integers(4, 25)
    X = rng.normal(size=(k, 3)) * rng.uniform(0.05, 3, 3)
    P = Poly(X)
    n = rng.normal(size=3)
    mode = t % 3
    if mode:
        i, j = rng.choice(P.used, 2, replace=False)
        if mode == 2:
            e = X[j] - X[i]; n -= np.dot(n, e) / np.dot(e, e) * e
        n /= np.linalg.norm(n); d = X[i] @ n
    else:
        n /= np.linalg.norm(n); pr = X @ n; d = rng.uniform(pr.min(), pr.max())
    a = analyse_slice(P, n, d)
    if a is None: continue
    pts = a['sl']['pts']
    # exterior angles of Q at each corner (pts in plane, CCW w.r.t. +n side on left)
    u = pts - np.roll(pts, 1, 0); w = np.roll(pts, -1, 0) - pts
    ext = np.arctan2(np.einsum('ij,j->i', np.cross(u, w), n), np.einsum('ij,ij->i', u, w))
    eps = np.abs(ext)
    for side in (+1, -1):
        al = a[side]['alphas']
        if side == -1: al = al[::-1]  # back to original corner order
        ratio = np.where(eps > 1e-9, np.abs(np.pi - al) / np.maximum(eps, 1e-300), np.where(np.abs(np.pi - al) < 1e-9, 0, 9))
        worst = max(worst, ratio.max()); cnt += 1
        vis_fail += not a[side]['visible']
print('V6: %d slice sides; max |tau_j|/eps_j = %.12f (<1 required); visibility failures %d' % (cnt, worst, vis_fail))
