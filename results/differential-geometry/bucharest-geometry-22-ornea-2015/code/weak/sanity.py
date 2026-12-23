import numpy as np
from liealg import *
from search1 import build, Jmat, NIL
C = build([(1,2,5),(3,4,5)], np.zeros(5))
for signs in [(1,1,1),(1,-1,-1),(-1,1,1)]:
    J = Jmat([(0,5),(1,2),(3,4)], signs)
    print(signs, nijenhuis_ok(C,J))
    th = np.eye(6)[0]
    for lam in (1,-1,2):
        ex, eta = best_exact(C,J,lam*th,restarts=6)
        q = Q(C,J,lam*th); g,_ = metric(q,J)
        print(' lam',lam,'exact',round(ex,4),'Q eig',np.round(np.linalg.eigvalsh(g),3))
