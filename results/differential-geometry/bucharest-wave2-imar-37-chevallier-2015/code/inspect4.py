import numpy as np, sys
from scipy.special import softmax
from scipy.spatial import ConvexHull
from caps3 import tets, level, cap, fib
p = np.load(sys.argv[1]); nL, m, ALPHA = int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4])
L = p[:3*nL].reshape(nL,3); W = softmax(p[3*nL:].reshape(m,nL), axis=1); K = W@L
np.set_printoptions(precision=5, suppress=True)
print('L=\n', L); print('K=\n', K); print('W=\n', W)
HK = ConvexHull(K); print('K hull vertices', HK.vertices, 'volK/volL', HK.volume/ConvexHull(L).volume)
TL,vL = tets(L); TK,vK = tets(K)
U = fib(40000); tL = level(TL,vL,U,ALPHA,60); tK = level(TK,vK,U,ALPHA,60); beta = cap(TK,vK,U,tL)
i = np.argmin(beta); print('min beta-alpha on 40000 dirs', beta.min()-ALPHA, 'at', U[i])
hL = L@U.T; w = hL.max(0)-hL.min(0); print('min (tK-tL)/w', ((tK-tL)/w).min())
