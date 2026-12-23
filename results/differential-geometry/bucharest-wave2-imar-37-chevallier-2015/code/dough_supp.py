import numpy as np, sys
from dough_bd import run
K = np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]],float)
a = float(sys.argv[1]); nU = int(sys.argv[2]); npts = int(sys.argv[3])
s, lam, P = run(K, a, nU, npts, seed=int(sys.argv[4]))
B = np.linalg.solve(np.r_[K.T, np.ones((1,4))], np.r_[P.T, np.ones((1,len(P)))]).T   # barycentric
sel = lam > 1e-7
bs = np.sort(B[sel], axis=1)[:, ::-1]
print('alpha', a, 'nU', nU, 'npts', npts, 's', s, 'support', sel.sum())
np.set_printoptions(precision=3, suppress=True)
order = np.argsort(-lam[sel])
print('top support (sorted barycentrics, mass):'); 
for i in order[:25]: print(bs[i], round(lam[sel][i],4))
np.save(f'dough_supp_{a}_{npts}.npy', np.c_[P[sel], lam[sel]])
