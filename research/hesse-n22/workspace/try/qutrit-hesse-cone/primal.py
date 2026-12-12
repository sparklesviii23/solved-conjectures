"""Numerical dual search for a larger input POVM neighborhood."""
from orbit import *
import gzip,json
labs,n=orbits()
PP=(labs[:72]==np.arange(n)[:,None,None]).astype(float)
R=PP@(Proj-np.ones((72,72))/72)
Y=(R+R.transpose(0,2,1))/2
F2=Ki@(8*K-7*gram(D))@Ki
A=np.vstack([np.ones((1,72,72)),Y]);i,j=np.tril_indices(72)
res=linprog(np.r_[1,np.zeros(n)],A_ub=-A[:,i,j].T,b_ub=-F2[i,j],bounds=(None,None))
assert res.success
T=np.einsum("i,ijk->jk",res.x[1:],R)
print("bound",res.fun,"coefficient",abs(T).max(),"sum",abs(T.sum(1)).max(),"image",abs(T@K).max())
assert abs(T).max()<4
s=json.dumps(np.rint(T*10**11).astype(np.int64).tolist(),separators=(',',':')).encode()
open('primal.gz','wb').write(gzip.compress(s,mtime=0))
