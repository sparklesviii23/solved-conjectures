# Independent check by exact clipping: K∩{<x,u> >= t} = conv(vertices above, pairwise segment crossings).
import numpy as np, sys, itertools
from scipy.spatial import ConvexHull
from scipy.special import softmax
from scipy.optimize import minimize
def capvol(P, u, t):
    h = P@u; up = P[h >= t]
    pts = [up]
    a, b = np.where(h[:,None] - t > 0), None
    I, J = np.where((h[:,None] > t) & (h[None,:] < t))
    if len(I):
        lam = (h[I]-t)/(h[I]-h[J]); pts.append(P[I] + lam[:,None]*(P[J]-P[I]))
    Q = np.vstack(pts)
    if len(Q) < 4: return 0.0
    try: return ConvexHull(Q).volume
    except Exception: return 0.0
def tlevel(P, u, alpha, V):
    h = P@u; lo, hi = h.min(), h.max()
    for _ in range(70):
        mid = (lo+hi)/2
        if capvol(P,u,mid) > alpha*V: lo = mid
        else: hi = mid
    return (lo+hi)/2
def margin(K, L, u, alpha):
    u = u/np.linalg.norm(u); VL = ConvexHull(L).volume; VK = ConvexHull(K).volume
    return capvol(K, u, tlevel(L,u,alpha,VL))/VK - alpha
if __name__ == '__main__':
    p = np.load(sys.argv[1]); nL, m, alpha = int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4])
    L = p[:3*nL].reshape(nL,3); K = softmax(p[3*nL:].reshape(m,nL), axis=1)@L
    from caps3 import fib
    U = fib(3000); M = np.array([margin(K,L,u,alpha) for u in U])
    print('clip check: min over 3000 dirs', M.min())
    idx = np.argsort(M)[:15]; best = []
    for i in idx:
        r = minimize(lambda x: margin(K,L,x,alpha), U[i], method='Nelder-Mead', options={'xatol':1e-10,'fatol':1e-13,'maxiter':3000})
        best.append((r.fun, r.x/np.linalg.norm(r.x)))
    best.sort(key=lambda z: z[0]); print('local minima of margin:', [round(b[0],8) for b in best[:8]]); print('argmin', best[0][1])
