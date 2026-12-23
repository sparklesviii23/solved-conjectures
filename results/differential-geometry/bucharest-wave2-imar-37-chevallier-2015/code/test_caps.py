import numpy as np
from caps3 import *
from scipy.spatial import HalfspaceIntersection, ConvexHull
rng=np.random.default_rng(1); P = rng.normal(size=(12,3)); T,v=tets(P)
U = fib(5); t = rng.normal(size=5)*0.3
print(cap(T,v,U,t))
H = ConvexHull(P)
for u,tt in zip(U,t):
    hs = np.r_[H.equations, [np.r_[-u, tt]]]
    c = P[H.vertices].mean(0); 
    try:
        q = HalfspaceIntersection(hs, c + 1e-9*u if u@c>=tt else c)  # need interior point
        print(ConvexHull(q.intersections).volume/H.volume, end=' ')
    except Exception as e: print('x', end=' ')
