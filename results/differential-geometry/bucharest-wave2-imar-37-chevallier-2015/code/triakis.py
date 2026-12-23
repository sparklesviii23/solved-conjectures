# K = regular simplex, L = conv(K ∪ {c_j + h n_j}) (triakis tetrahedron); also alpha* for the 4-centroid dough.
import numpy as np
from scipy.spatial import ConvexHull
from caps3 import tets, level, cap, fib
V = np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]],float)/np.sqrt(3)   # |v|=1
C = np.array([-v/3 for v in V]); N = -V                                 # facet centroid & outward normal of facet opposite v
TK, vK = tets(V); U = fib(20000)
# alpha*: smallest cap fraction of K containing two centroids: halfspace through c_i, c_j
best = 1
for u in fib(200000):
    hc = C@u; t = np.sort(hc)[-2]          # level through the 2nd-highest centroid -> cap contains >= 2 centroids
    f = cap(TK, vK, u[None], np.array([t]))[0]
    best = min(best, f)
print('alpha* (min K-fraction of a cap containing >=2 facet centroids) ~', best)
for h in [0.02, 0.1, 0.3, 0.6, 1.0]:
    L = np.r_[V, C + h*N]; TL, vL = tets(L)
    row = []
    for a in [0.22, 0.25, 0.255, 0.27, 0.3]:
        tK = level(TK, vK, U, a, 55); fr = cap(TL, vL, U, tK)    # L-fraction of K's alpha-caps: counterexample iff < a for all u
        row.append(round((fr/a - 1).max(), 4))
    print('h', h, 'max_u (|L∩C_K|/(a|L|) - 1) for alpha in [.22,.25,.255,.27,.3]:', row, flush=True)
