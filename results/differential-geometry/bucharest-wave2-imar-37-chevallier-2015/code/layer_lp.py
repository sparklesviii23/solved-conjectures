# First-order (L -> K) LP for CONVEX L ⊃ K, K a polytope in R^3, any alpha:
# L = K + eps*tau-layer, tau concave >= 0 on each facet (PL on a triangular grid). Counterexample (first order) iff
#   int_{dK ∩ C_K(alpha,u)} tau  <  alpha * int_{dK} tau   for all u.
# Maximise s with LHS <= (alpha - s) * total, total = 1.
import numpy as np, sys, itertools
from scipy.optimize import linprog
from scipy.spatial import ConvexHull
from caps3 import tets, level, fib
def facets(K):
    H = ConvexHull(K); out = []
    # merge coplanar simplices into polygons -> triangulate as given (ok for simplex/cube since PL on each triangle;
    # concavity across coplanar triangles is imposed too)
    return H
def grid_tri(N):
    nodes = [(i,j) for i in range(N+1) for j in range(N+1-i)]
    idx = {n:k for k,n in enumerate(nodes)}
    tris = []
    for i in range(N):
        for j in range(N-i):
            tris.append((idx[(i,j)], idx[(i+1,j)], idx[(i,j+1)]))
            if i+j < N-1: tris.append((idx[(i+1,j)], idx[(i+1,j+1)], idx[(i,j+1)]))
    return nodes, idx, tris
def build(K, alpha, N=12, nU=1500, nsamp=60, seed=0):
    H = ConvexHull(K); U = fib(nU); T, v = tets(K); tK = level(T, v, U, alpha, 55)
    nodes, idx, tris = grid_tri(N); nn = len(nodes)
    # group hull triangles by plane (coplanar facets share variables via a common planar grid only if triangle; we
    # keep per-hull-triangle grids and add continuity/concavity only within each triangle; for a simplex this is exact)
    F = H.simplices; nF = len(F)
    cols = nF*nn
    Acap = np.zeros((nU, cols)); tot = np.zeros(cols)
    # quadrature: regular sub-sampling of each small grid triangle
    rs = (np.arange(nsamp)+0.5)/nsamp
    a_, b_ = np.meshgrid(rs, rs); m = a_ + b_ < 1; a_, b_ = a_[m], b_[m]
    w0 = 1/len(a_)
    for f, simp in enumerate(F):
        A, B, C = K[simp]
        area = np.linalg.norm(np.cross(B-A, C-A))/2
        for (p, q, r) in tris:
            # node lattice coords -> points
            P = [A + (B-A)*nodes[t][0]/N + (C-A)*nodes[t][1]/N for t in (p,q,r)]
            X = P[0][None] + np.outer(a_, P[1]-P[0]) + np.outer(b_, P[2]-P[0])
            wts = np.c_[1-a_-b_, a_, b_]          # hat weights
            sub = area/N**2*w0
            inside = (X@U.T >= tK[None])         # (ns, nU)
            for k, t in enumerate((p,q,r)):
                col = f*nn + t
                Acap[:, col] += sub*(inside*wts[:,k:k+1]).sum(0)
                tot[col] += sub*wts[:,k].sum()
    # concavity constraints within each facet grid: for each interior edge (c,d) with opposite a,b: tau_a+tau_b-tau_c-tau_d <= 0
    edges = {}
    for t in tris:
        for e in itertools.combinations(t, 2):
            o = [x for x in t if x not in e][0]; edges.setdefault(tuple(sorted(e)), []).append(o)
    rows = []
    for (c, d), opp in edges.items():
        if len(opp) == 2:
            for f in range(nF):
                r = np.zeros(cols); r[f*nn+opp[0]] += 1; r[f*nn+opp[1]] += 1; r[f*nn+c] -= 1; r[f*nn+d] -= 1; rows.append(r)
    Cc = np.array(rows)
    return Acap, tot, Cc, U, F, nodes
def solve(K, alpha, **kw):
    Acap, tot, Cc, U, F, nodes = build(K, alpha, **kw)
    cols = Acap.shape[1]; nU = len(U)
    Aub = np.r_[np.c_[Acap, np.ones(nU)], np.c_[Cc, np.zeros(len(Cc))]]
    bub = np.r_[np.full(nU, alpha), np.zeros(len(Cc))]
    res = linprog(np.r_[np.zeros(cols), -1], A_ub=Aub, b_ub=bub, A_eq=np.r_[tot, 0][None], b_eq=[1],
                  bounds=[(0,None)]*cols+[(None,None)], method='highs')
    return -res.fun, res.x[:cols]
if __name__ == '__main__':
    K = np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]],float)
    for a in [float(x) for x in sys.argv[1].split(',')]:
        for N in [8, 14]:
            s, tau = solve(K, a, N=N, nU=1200, nsamp=12)
            print('simplex alpha', a, 'N', N, 's', round(s,5), flush=True)
