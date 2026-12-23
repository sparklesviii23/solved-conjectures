# Value of the covering game for the alpha-caps of a convex body A in R^3:
#   v(A,alpha) = max_mu min_{x in X} mu{u : <x,u> >= t_A(u)}
# X = sample of boundary points (plus optional outside points).
# If v >= alpha for all A, the conjecture follows (see proof_attempt.md, Lemma 1).
import numpy as np, sys
from scipy.optimize import linprog
from scipy.spatial import ConvexHull
rng = np.random.default_rng(0)
def fib(n):
    i = np.arange(n)+0.5; phi = np.arccos(1-2*i/n); th = np.pi*(1+5**0.5)*i
    return np.c_[np.cos(th)*np.sin(phi), np.sin(th)*np.sin(phi), np.cos(phi)]
def sample_poly(V, N):
    H = ConvexHull(V); lo, hi = V.min(0), V.max(0); out = []
    eq = H.equations
    while sum(len(o) for o in out) < N:
        P = lo + (hi-lo)*rng.random((N, 3))
        ok = (P@eq[:, :3].T + eq[:, 3] <= 0).all(1); out.append(P[ok])
    return np.vstack(out)[:N], H
def boundary_poly(V, H, n):
    # area-weighted points on facets + vertices + edge points
    pts = []
    tri = V[H.simplices]; ar = np.linalg.norm(np.cross(tri[:,1]-tri[:,0], tri[:,2]-tri[:,0]), axis=1)/2
    k = rng.choice(len(tri), n, p=ar/ar.sum()); a = rng.random((n,1)); b = rng.random((n,1))
    m = a+b > 1; a[m] = 1-a[m]; b[m] = 1-b[m]
    pts.append(tri[k,0]+a*(tri[k,1]-tri[k,0])+b*(tri[k,2]-tri[k,0]))
    pts.append(V[H.vertices])
    for s in H.simplices:
        for i in range(3):
            p, q = V[s[i]], V[s[(i+1)%3]]
            for w in np.linspace(0.1, 0.9, 5): pts.append((p+w*(q-p))[None])
    return np.vstack(pts)
def value(S, X, alpha, U):
    t = np.quantile(S@U.T, 1-alpha, axis=0)
    M = (X@U.T >= t[None, :]-1e-9).astype(float)
    m, n = M.shape
    c = np.zeros(n+1); c[-1] = -1
    A_ub = np.c_[-M, np.ones(m)]; b_ub = np.zeros(m)
    A_eq = np.r_[np.ones(n), 0][None]; b_eq = [1]
    r = linprog(c, A_ub=A_ub, b_ub=b_ub, A_eq=A_eq, b_eq=b_eq, bounds=[(0, None)]*n+[(None, None)], method='highs')
    mu = r.x[:-1]
    return -r.fun, mu, M, r
SHAPES = {
 'cube': np.array([[x,y,z] for x in (0,1) for y in (0,1) for z in (0,1)], float),
 'simplex': np.array([[0,0,0],[1,0,0],[0,1,0],[0,0,1]], float),
 'flatsimplex': np.array([[0,0,0],[1,0,0],[0,1,0],[0.3,0.3,0.15]], float),
 'tri_prism': np.array([[0,0,0],[1,0,0],[0,1,0],[0,0,3],[1,0,3],[0,1,3]], float),
 'square_pyr': np.array([[0,0,0],[1,0,0],[0,1,0],[1,1,0],[0.5,0.5,1.0]], float),
 'octa': np.array([[1,0,0],[-1,0,0],[0,1,0],[0,-1,0],[0,0,1],[0,0,-1]], float),
 'wedge_long': np.array([[0,0,0],[1,0,0],[0,1,0],[0,0,6],[1,0,6],[0,1,6]], float)@np.diag([1,1,1]),
 'tetra_skew': np.array([[0,0,0],[4,0,0],[0,1,0],[0,0,0.3]], float),
}
if __name__ == '__main__':
    U = fib(int(sys.argv[1]) if len(sys.argv) > 1 else 1500)
    for name, V in SHAPES.items():
        S, H = sample_poly(V, 300000); X = boundary_poly(V, H, 1200)
        res = []
        for alpha in (0.05, 0.15, 0.25, 0.35, 0.45, 0.49):
            v, mu, M, r = value(S, X, alpha, U)
            res.append(f'{alpha}:{v:.3f}')
        print(name, ' '.join(res), flush=True)
