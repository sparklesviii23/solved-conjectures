# First-order test for Conjecture 8.1 (Chevallier–Fruchard–Vilcu) in R^3, centrally symmetric K ⊂ L:
# near alpha = 1/2 the conjecture fails iff A_K(u)/V_K < A_L(u)/V_L for every direction u (A = central section area).
import numpy as np, itertools, sys
from scipy.spatial import ConvexHull
def section_area(V, H, u):
    pts = []
    s = V @ u
    for simplex in H.simplices:
        for a, b in itertools.combinations(simplex, 2):
            if s[a] * s[b] < 0:
                t = s[a] / (s[a] - s[b]); pts.append(V[a] + t * (V[b] - V[a]))
            elif s[a] == 0: pts.append(V[a])
    P = np.array(pts)
    e1 = np.cross(u, [1, 0, 0] if abs(u[0]) < 0.9 else [0, 1, 0]); e1 /= np.linalg.norm(e1); e2 = np.cross(u, e1)
    Q = np.c_[P @ e1, P @ e2]
    return ConvexHull(Q).volume
def fib(n):
    i = np.arange(n) + 0.5; phi = np.arccos(1 - 2 * i / n); th = np.pi * (1 + 5 ** 0.5) * i
    U = np.c_[np.cos(th) * np.sin(phi), np.sin(th) * np.sin(phi), np.cos(phi)]
    return U[U[:, 2] >= 0]
def ratio_max(VK, VL, n=4000):
    HK, HL = ConvexHull(VK), ConvexHull(VL)
    U = fib(n); r = []
    for u in U:
        r.append((section_area(VK, HK, u) / HK.volume) / (section_area(VL, HL, u) / HL.volume))
    r = np.array(r); i = r.argmax()
    return r.max(), U[i], r.min()
oct_ = np.array([p for p in itertools.product([-1, 0, 1], repeat=3) if sum(map(abs, p)) == 1], float)
cube = np.array(list(itertools.product([-1/3, 1/3], repeat=3)))
print('cube in octahedron: max ratio, argmax, min', ratio_max(cube, oct_))
