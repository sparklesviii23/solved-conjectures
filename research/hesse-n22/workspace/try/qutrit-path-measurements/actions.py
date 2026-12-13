"""Orbit library. Use check.py for the verification formulas."""
import numpy as np
from itertools import product
from functools import lru_cache
def distributions(d):
    return np.array([[i,j,d-i-j] for i in range(d+1) for j in range(d-i+1)],int)
def double(p):
    z=(p[:,0]*p[:,1])**.5
    b=z*z+p[:,2]
    return np.where(4*z*z>=b,np.sqrt(b),.5*(z+np.sqrt(3*p[:,2])))
def single(p):return np.sqrt(p[:,0]*p[:,1])
def templates(d):
    ps=distributions(d)
    zero=np.zeros((1,3))
    eye=np.ones((1,3))
    def cat(g,h,p,q,A,B):
        n=len(A)
        uses=np.array([g,h,d])
        P=np.concatenate([np.broadcast_to(z,(n,3)) for z in [uses,p*d,q*d]],axis=1)
        V=np.column_stack([np.ones(n),np.broadcast_to(p,(n,3)),np.broadcast_to(q,(n,3)),A,B])
        return np.rint(P).astype(int),V
    yield cat(0,0,zero,zero,np.zeros(1),np.zeros(1))
    yield cat(3,0,eye,zero,np.ones(1),np.zeros(1))
    yield cat(0,3,zero,eye,np.zeros(1),np.ones(1))
    p=ps/d
    z=np.zeros(len(ps))
    for k in (0,1):
        q=zero if k==0 else p
        yield cat(2,k,1-p,q,double(p),z if k==0 else single(p[:,::-1]))
        yield cat(k,2,q,1-p,z if k==0 else single(p),double(p[:,::-1]))
    yield cat(1,0,p,zero,single(p),z)
    yield cat(0,1,zero,p,z,single(p[:,::-1]))
    i,j=np.where(np.all(ps[:,None,:]+ps[None,:,:]<=d,axis=2))
    t=ps[i]*ps[j]
    ok=t.sum(1)**2>=2*(t*t).sum(1)
    p,q=ps[i[ok]]/d,ps[j[ok]]/d
    yield cat(1,1,p,q,single(p),single(q[:,::-1]))
def library(grids):
    R,W=map(np.vstack,zip(*(t for d in grids for t in templates(d))))
    k=np.unique(np.round(W,11),axis=0,return_index=True)[1]
    R=R[k];W=W[k]
    # Two nonnegative columns discard an arbitrary excess of coherence.
    return R,np.vstack([W,-np.eye(9)[-2:]]).T
def target(b,t,u,d,v,c1=None,c2=None):
    a=(1-v)/3
    return np.r_[1,v*np.array([b,t,0])+a*(b+t),v*np.array([0,u,d])+a*(u+d),
                 v*np.array([(b*t)**.5 if c1 is None else c1,(u*d)**.5 if c2 is None else c2])]
def support(case,x,y):
    if case=='end':return x,y,1-y,1
    return 1,x,y,1
if __name__=="__main__":
    from scipy.optimize import linprog
    import sys
    R,M=library(list(map(int,sys.argv[1:])))
    print('shape',M.shape,flush=True)
    for name in ['end','mid']:
        for x,y in [(1,.5),(.387,.5354),(.5,.5),(.4,.4),(.45,.45),(.3,.3),(.25,.50),(.75,.25),(.66,.34),(0,.5),(.333333,.333333),(.3,.65),(.1,.3),(.5,.3),(.5,.1)]:
            if name=='mid' and x+y>1:continue
            base=support(name,x,y)
            z=target(*base,0);d=target(*base,1)-z
            l=linprog(np.r_[np.zeros(M.shape[1]),-1],A_eq=np.column_stack([M,-d]),b_eq=z,method="highs")
            print(name,x,y,round(-l.fun,7),flush=True)
