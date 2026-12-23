import numpy as np, sys
from scipy.spatial import HalfspaceIntersection, ConvexHull
sys.argv=['x']; exec(open('sections.py').read().split("oct_ =")[0])
def poly_from_halfspaces(Hs):
    hs = HalfspaceIntersection(np.array(Hs, float), np.zeros(3))
    return hs.intersections
def bicone(H, n=48):
    Hs = []
    for k in range(n):
        th = 2*np.pi*k/n; c, s = np.cos(th), np.sin(th)
        for sg in (1, -1):   # c x + s y + z/H*sg <= 1   (apex at z = ±H, base radius 1)
            Hs.append([c, s, sg/H, -1])
    return Hs
def prism(r, n=48):
    return [[np.cos(2*np.pi*k/n), np.sin(2*np.pi*k/n), 0, -r] for k in range(n)]
best = None
for H in [1.5, 2, 3, 5, 8]:
    for r in [0.5, 0.7, 0.8, 0.9, 0.95]:
        VL = poly_from_halfspaces(bicone(H)); VK = poly_from_halfspaces(bicone(H) + prism(r))
        mx, arg, mn = ratio_max(VK, VL, 1500)
        print(f'H={H} r={r}: max ratio {mx:.4f} at {np.round(arg,2)}, min {mn:.4f}')
