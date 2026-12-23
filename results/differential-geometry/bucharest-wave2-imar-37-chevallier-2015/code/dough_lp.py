# "Dough" LP (non-convex L = K + measure lambda outside K): find lambda>=0, sum 1, with lambda(C_K(alpha,u)) <= alpha - s
# for all u; maximise s.  s>0 (robust under refinement) <=> condition (*) of literature.md fails for K.
import numpy as np, sys, itertools
from scipy.optimize import linprog
from scipy.spatial import ConvexHull, Delaunay
from caps3 import tets, level, fib
def run(K, alpha, nU=1500, npts=2500, rmax=3.0, seed=0):
    rng = np.random.default_rng(seed)
    H = ConvexHull(K); c = K[H.vertices].mean(0); D = Delaunay(K)
    # candidate points: outside K, within rmax-scaled copy about c
    P = []
    while len(P) < npts:
        x = c + (rng.random((20000,3))*2-1)*rmax*np.abs(K-c).max()
        x = x[D.find_simplex(x) < 0]; P.extend(x[:npts-len(P)])
    P = np.array(P)
    U = fib(nU); T, v = tets(K); tK = level(T, v, U, alpha, 50)
    M = (P@U.T >= tK[None]).T.astype(float)     # (nU, npts) membership
    n = len(P)
    res = linprog(np.r_[np.zeros(n), -1], A_ub=np.c_[M, np.ones(nU)], b_ub=np.full(nU, alpha),
                  A_eq=np.r_[np.ones(n), 0][None], b_eq=[1], bounds=[(0,None)]*n+[(None,None)], method='highs')
    return -res.fun, res.x[:n], P
if __name__ == '__main__':
    shapes = {
      'simplex': np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]],float),
      'cube': np.array(list(itertools.product([-1,1],repeat=3)),float),
      'octa': np.array([p for p in itertools.product([-1,0,1],repeat=3) if sum(map(abs,p))==1],float),
      'triprism': np.array([[np.cos(a),np.sin(a),z] for a in 2*np.pi*np.arange(3)/3 for z in (-1,1)]),
      'sq_pyramid': np.array([[1,1,0],[1,-1,0],[-1,1,0],[-1,-1,0],[0,0,1.5]],float),
      'flat_box': np.array(list(itertools.product([-1,1],[-1,1],[-0.1,0.1])),float),
      'needle_box': np.array(list(itertools.product([-1,1],[-0.1,0.1],[-0.1,0.1])),float),
    }
    for name, K in shapes.items():
        out = []
        for a in [0.15, 0.25, 0.35, 0.45]:
            s, lam, P = run(K, a)
            out.append(round(s,4))
        print(name, out, flush=True)
