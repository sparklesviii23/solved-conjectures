# dough LP with candidates on dK pushed out by delta (by B2 radial monotonicity the adversarial mass sits near dK)
import numpy as np, sys, itertools
from scipy.optimize import linprog
from scipy.spatial import ConvexHull
from caps3 import tets, level, fib
def bd_points(K, n, delta, rng):
    H = ConvexHull(K); tri = K[H.simplices]; ar = np.linalg.norm(np.cross(tri[:,1]-tri[:,0], tri[:,2]-tri[:,0]),axis=1)/2
    idx = rng.choice(len(tri), n, p=ar/ar.sum()); r1, r2 = rng.random(n), rng.random(n); s = np.sqrt(r1)
    P = (1-s)[:,None]*tri[idx,0] + (s*(1-r2))[:,None]*tri[idx,1] + (s*r2)[:,None]*tri[idx,2]
    return P + delta*H.equations[idx,:3]
def run(K, alpha, nU, npts, delta=1e-3, seed=0):
    rng = np.random.default_rng(seed); P = bd_points(K, npts, delta, rng)
    U = fib(nU); T, v = tets(K); tK = level(T, v, U, alpha, 50)
    M = (P@U.T >= tK[None]).T.astype(float); n = len(P)
    res = linprog(np.r_[np.zeros(n), -1], A_ub=np.c_[M, np.ones(nU)], b_ub=np.full(nU, alpha),
                  A_eq=np.r_[np.ones(n), 0][None], b_eq=[1], bounds=[(0,None)]*n+[(None,None)], method='highs')
    return -res.fun, res.x[:n], P
if __name__ == '__main__':
    K = {'simplex': np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]],float),
         'cube': np.array(list(itertools.product([-1,1],repeat=3)),float)}[sys.argv[1]]
    for a in [0.25, 0.4, 0.45]:
        for nU, npts in [(800, 2000), (1500, 6000)]:
            s, lam, P = run(K, a, nU, npts)
            print(sys.argv[1], a, nU, npts, round(s,5), 'support size', (lam>1e-6).sum(), flush=True)
