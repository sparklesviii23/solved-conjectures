import sys; sys.path.insert(0,'.')
import numpy as np, ttoexact as X, time
for q in [0.5,0.25]:
  for n in [6,10,16,24]:
    a=[1-q**k for k in range(1,n+1)]
    s_hi=np.log2(2/q**n)
    grid=X.hp_grid(-3,s_hi+3,ds=0.5,U=(6,13),extra=(16,64))
    fine=X.hp_grid(-4,s_hi+4,ds=0.125,U=(8,65),extra=(12,16,24,32,64,128))
    t=time.time()
    (b,th),T,R=X.search(a,grid,fine,iters=8,restarts=2)
    print('q',q,'n',n,'ratio %.3f'%b,'%.0fs'%(time.time()-t),flush=True)
