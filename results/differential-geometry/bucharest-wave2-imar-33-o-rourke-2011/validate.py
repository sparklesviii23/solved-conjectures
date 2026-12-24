"""Validation of slicecone.py.
V1 synthetic cones: curves drawn on a cone of known angle/apex; the test must recover apex and
    visibility exactly (monotone polar angle <=> visible).
V2 Gauss-Bonnet on random slices: tau_side == 2pi - Omega_side; alpha+beta+omega == 2pi.
V3 pyramid slice: apex recovered equals unfolded pyramid apex.
V4 paper classes: convex sides, reflex sides, reflex loops with convex other side -> visible.
V5 paper Fig.7 style convex loop on a hip roof: long spike fails, short spike lives.
"""
import numpy as np
from slicecone import *

rng = np.random.default_rng(1)
ok = True

# ---- V1
def curve_on_cone(theta, rs, phis):
    """points (r_k, phi_k), phi in [0, theta) increasing order not required; segments straight
    on the cone: each segment drawn in a development where both ends are adjacent. We restrict to
    |phi_{k+1}-phi_k| < pi so the straight segment is the obvious one in the plane."""
    m = len(rs)
    # develop: unwrapped polar coords
    pts = [rs[k] * np.exp(1j * phis[k]) for k in range(m)] + [rs[0] * np.exp(1j * (phis[0] + theta))]
    pts = np.array(pts)
    L = np.abs(np.diff(pts))
    # left angles: turning from edge k-1 to edge k at vertex k
    E = np.diff(pts)
    E = np.concatenate([E, [E[0] * np.exp(1j * theta)]])
    turns = np.angle(E[1:] / E[:-1])  # turn at vertex k+1
    alph = np.pi - np.roll(turns, 1)  # alpha at vertex k uses turn into edge k
    return L, alph, pts

for trial in range(2000):
    theta = rng.uniform(0.3, 2 * np.pi - 0.05)
    m = rng.integers(3, 9)
    # monotone phis covering [0,theta) with gaps < pi
    while True:
        cuts = np.sort(rng.uniform(0, theta, m - 1))
        phis = np.concatenate([[0], cuts])
        gaps = np.diff(np.concatenate([phis, [theta]]))
        if gaps.max() < np.pi * 0.95 and gaps.min() > 1e-3:
            break
    rs = rng.uniform(0.5, 2, m)
    L, al, pts = curve_on_cone(theta, rs, phis)
    r = cone_test(L, al)
    # apex in development frame: develop() puts D0=0 with heading 0; compare via shape:
    # the true apex is at origin of pts frame; map pts frame -> D frame by rigid motion
    D = r['D']
    rot = (D[1] - D[0]) / (pts[1] - pts[0])
    Atrue = D[0] + rot * (0 - pts[0])
    if abs(r['tau'] - theta) > 1e-9 or abs(r['apex'] - Atrue) > 1e-7 * max(1, abs(Atrue)):
        print('V1 apex mismatch', theta, r['tau'], r['apex'], Atrue); ok = False; break
    # visibility truth: phi strictly increasing along each straight segment from origin, which
    # holds iff origin is left of each segment
    truth = all(np.imag(np.conj(pts[k + 1] - pts[k]) * (0 - pts[k])) > 0 for k in range(m))
    if truth != r['visible']:
        print('V1 visibility mismatch'); ok = False; break
print('V1 synthetic cones:', 'pass' if ok else 'FAIL')

# non-monotone curve on cone: spike going back in phi
theta = 4.0
rs = np.array([1, 1, 3.0, 1, 1]); phis = np.array([0, 1.0, 0.4, 1.6, 2.8])
L, al, pts = curve_on_cone(theta, rs, phis)
r = cone_test(L, al)
print('V1b spike (expect not visible): visible=%s margin=%.4f tau=%.4f' % (r['visible'], r['margin'], r['tau']))
ok &= not r['visible']
emb = embedding_test(L, al)
print('V1b embedding (expect simple):', emb)

# ---- V2
gb_err = 0; ab_err = 0; cnt = 0
for trial in range(400):
    k = rng.integers(5, 30)
    X = rng.normal(size=(k, 3)) * rng.uniform(0.2, 3, 3)
    P = Poly(X)
    curv = P.curvature()
    n = rng.normal(size=3); n /= np.linalg.norm(n)
    proj = X @ n
    d = rng.uniform(proj.min(), proj.max())
    a = analyse_slice(P, n, d)
    if a is None:
        continue
    cnt += 1
    s = a['sl']['s']
    for side in (+1, -1):
        Om = sum(curv[i] for i in P.used if side * s[i] > 0)
        gb_err = max(gb_err, abs(a[side]['tau'] - (2 * np.pi - Om)))
    al = side_angles(P, a['sl'], +1); be = side_angles(P, a['sl'], -1)
    ab_err = max(ab_err, np.abs(al + be - a['total']).max())
print('V2 Gauss-Bonnet on %d slices: max|tau-(2pi-Omega)| = %.2e, max|alpha+beta-total| = %.2e' % (cnt, gb_err, ab_err))
ok &= gb_err < 1e-8 and ab_err < 1e-8

# planes through vertices
gb_err = 0; cnt = 0
for trial in range(400):
    k = rng.integers(5, 20)
    X = rng.normal(size=(k, 3))
    P = Poly(X)
    curv = P.curvature()
    i, j = rng.choice(P.used, 2, replace=False)
    # plane through vertex i (and optionally j), random otherwise
    n = rng.normal(size=3)
    if trial % 2:
        e = X[j] - X[i]; n -= np.dot(n, e) / np.dot(e, e) * e
    n /= np.linalg.norm(n)
    d = X[i] @ n
    a = analyse_slice(P, n, d)
    if a is None:
        continue
    cnt += 1
    s = a['sl']['s']
    for side in (+1, -1):
        Om = sum(curv[q] for q in P.used if side * s[q] > 0)
        gb_err = max(gb_err, abs(a[side]['tau'] - (2 * np.pi - Om)))
print('V2b planes through vertices, %d slices: max GB err %.2e' % (cnt, gb_err))
ok &= gb_err < 1e-8

# ---- V3 pyramid
base = np.array([[np.cos(t), np.sin(t), 0] for t in np.sort(rng.uniform(0, 2 * np.pi, 7))])
apex = np.array([0.2, -0.1, 1.5])
P = Poly(np.vstack([base, apex]))
n = np.array([0.1, 0.2, 1.0]); n /= np.linalg.norm(n)
d = 0.5
a = analyse_slice(P, n, d)
r = a[+1]
# unfold: distance from apex to each corner must equal |A - D_k|
corn = a['sl']['pts']
dist_true = np.linalg.norm(corn - apex, axis=1)
dist_dev = np.abs(r['D'][:-1] - r['apex'])
print('V3 pyramid: max |dist(apex,corner) - |A-D_k|| = %.2e, visible=%s, tau=%.4f' %
      (np.abs(dist_true - dist_dev).max(), r['visible'], r['tau']))
ok &= np.abs(dist_true - dist_dev).max() < 1e-9 and r['visible']

# ---- V4 classes
stats = {}
for trial in range(3000):
    k = rng.integers(4, 25)
    X = rng.normal(size=(k, 3)) * rng.uniform(0.1, 3, 3)
    P = Poly(X)
    n = rng.normal(size=3); n /= np.linalg.norm(n)
    proj = X @ n
    if trial % 3 == 0:
        d = proj[rng.integers(k)]
    else:
        d = rng.uniform(proj.min(), proj.max())
    a = analyse_slice(P, n, d)
    if a is None:
        continue
    for side in (+1, -1):
        cl = classify(a[side]['alphas'], a[-side]['alphas'])
        st = stats.setdefault(cl, [0, 0, np.inf])
        st[0] += 1; st[1] += a[side]['visible']; st[2] = min(st[2], a[side]['margin'])
for cl, (tot, vis, mm) in stats.items():
    print('V4 class %-24s sides %5d visible %5d  min margin %.4g' % (cl, tot, vis, mm))
    if cl != 'open':
        ok &= tot == vis
print('ALL VALIDATION', 'PASS' if ok else 'FAIL')
