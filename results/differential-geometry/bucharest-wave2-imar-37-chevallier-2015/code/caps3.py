# Fast exact-formula cap volumes for polytopes in R^3 (tetrahedral decomposition), vectorised over directions.
import numpy as np
from scipy.spatial import ConvexHull
def tets(P):
    H = ConvexHull(P); c = P[H.vertices].mean(0)
    T = np.array([[c, P[s[0]], P[s[1]], P[s[2]]] for s in H.simplices])  # (m,4,3)
    vol = np.abs(np.einsum('ij,ij->i', T[:,1]-T[:,0], np.cross(T[:,2]-T[:,0], T[:,3]-T[:,0])))/6
    return T, vol
def frac_above(h, t):
    # h: (..., 4) heights, t broadcastable: fraction of tet volume with height >= t (stable: min gap enforced)
    h = np.sort(h, axis=-1)
    rng = np.maximum(h[...,3]-h[...,0], 1e-300)
    g = 1e-9*rng
    h0 = h[...,0]; h1 = np.maximum(h[...,1], h0+g); h2 = np.maximum(h[...,2], h1+g); h3 = np.maximum(h[...,3], h2+g)
    t = np.broadcast_to(t, h0.shape)
    top = lambda: (h3-t)**3/((h3-h0)*(h3-h1)*(h3-h2))
    bot = 1 - (t-h0)**3/((h1-h0)*(h2-h0)*(h3-h0))
    a = (h3-t)**3/((h3-h0)*(h3-h1)*(h3-h2))
    # middle t in [h1,h2]: choose formula with larger outer gap
    mid_top = a - (h2-t)**3/((h2-h0)*(h2-h1)*(h3-h2))
    mid_bot = 1 - ((t-h0)**3/((h1-h0)*(h2-h0)*(h3-h0)) - (t-h1)**3/((h1-h0)*(h2-h1)*(h3-h1)))
    mid = np.where(h3-h2 >= h1-h0, mid_top, mid_bot)
    out = np.where(t >= h3, 0.0, np.where(t <= h0, 1.0, np.where(t >= h2, a, np.where(t <= h1, bot, mid))))
    return np.clip(out, 0, 1)
def cap(T, vol, U, t):
    # U (n,3), t (n,) -> volume fraction of polytope with <x,u> >= t
    h = np.einsum('mkj,nj->nmk', T, U)        # (n,m,4)
    return (frac_above(h, t[:,None])*vol[None]).sum(1)/vol.sum()
def level(T, vol, U, alpha, it=60):
    h = np.einsum('mkj,nj->nmk', T, U); lo = h.min((1,2)); hi = h.max((1,2))
    for _ in range(it):
        mid = (lo+hi)/2
        f = (frac_above(h, mid[:,None])*vol[None]).sum(1)/vol.sum()
        lo = np.where(f > alpha, mid, lo); hi = np.where(f > alpha, hi, mid)
    return (lo+hi)/2
def fib(n):
    i = np.arange(n)+0.5; phi = np.arccos(1-2*i/n); th = np.pi*(1+5**0.5)*i
    return np.c_[np.cos(th)*np.sin(phi), np.sin(th)*np.sin(phi), np.cos(phi)]
def margin(PK, PL, alpha, U):
    TK, vK = tets(PK); TL, vL = tets(PL)
    tL = level(TL, vL, U, alpha)
    return cap(TK, vK, U, tL) - alpha
