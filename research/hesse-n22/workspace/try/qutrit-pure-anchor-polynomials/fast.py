"""Pointwise dual generation using a sparse coefficient map and a trace budget."""
from exact import *
import numpy as np
sys.path.insert(0,str(Path(__file__).parent.resolve()))
from compare import encode,decode,matrix
import scipy.sparse as sp,clarabel as cl,time
import os
from domains import factor
def numerical_tensors():
    return tensors(factor(os.environ.get("N22PATCH","outer")))
def sq(n):
    i,j=np.tril_indices(n)
    return i,j,np.where(i==j,1.,np.sqrt(2.))
@lru_cache(None)
def hm():
    i,j,v=sq(19)
    t=np.zeros((191,190))
    t[0]=[int(x==y)for x,y in pairs]
    for r,(a,b,c) in enumerate(zip(i,j,v)):
        t[r+1,pairs.index((b,a))]=c
    return t
@lru_cache(None)
def transform():
    b=0;l=0;rows=[];cols=[];val=[];ntrace=[]
    C=[cl.ZeroConeT(1),cl.PSDTriangleConeT(19)]
    for n in O.dims:
        m=2*n if n>1 else 1
        C.append(cl.PSDTriangleConeT(m)if n>1 else cl.NonnegativeConeT(1))
        i,j,h=sq(m)
        for a,b0,g in zip(i,j,h):
            x=a%n;y=b0%n
            imag=a>=n and b0<n
            ntrace.append(float(a==b0))
            if not (imag and x==y):
                k,w=max(x,y),min(x,y)
                cols.append(b+(w*n+k if imag else k*n+w))
                r= -1 if imag and x<y else 1
                val.append(g*r/(1+(x!=y)))
                rows.append(l)
            l+=1
        b+=n*n
    assert b==N
    C.append(cl.NonnegativeConeT(1))
    return sp.csr_matrix((val,(rows,cols)),shape=(l,N)),np.array(ntrace),C
@lru_cache(None)
def meta(sign=1):
    T,G=numerical_tensors()
    Q=sorted(set(q for _,q,_,_ in T+G))
    I={q:i for i,q in enumerate(Q)}
    J={q:i for i,q in enumerate(pairs)}
    L=[(J[p]*(1+N)+k+1,I[q],float(c)*((-1)**q[6]if sign==-1 else 1))for p,q,k,c in T+G]
    i,r,c=zip(*L)
    return np.array(i),np.array(r),np.array(c),np.array(Q)
def coefficients(sign,x):
    i,r,c,Q=meta(sign)
    p=np.array([trig(s,k)for k,s in enumerate(x)]).ravel()
    q=(p[None,:]**Q).prod(axis=1)
    return np.bincount(i,c*q[r],minlength=190*(N+1)).reshape(190,N+1)
def inputs(sign,x):
    f=coefficients(sign,x)
    B,b,C=transform()
    G=B@f[:,1:].T
    return f,G,b,C
def dual(data,W=250,p=.00015,prt=False):
    f,G,b,C=data
    g=np.zeros((192+len(G),191))
    g[:191,:190]=hm()
    g[191:-1,:190]=G;g[191:-1,-1]=b;g[-1,-1]=1.
    beta=np.r_[-1.,np.zeros(190),p*b,0.]
    s=cl.DefaultSettings();s.verbose=False
    s.max_iter=200;s.max_threads=1
    s.tol_gap_abs=s.tol_gap_rel=s.tol_feas=2.e-8
    sol=cl.DefaultSolver(sp.csc_matrix((191,191)),np.r_[f[:,0],W],sp.csc_matrix(-g),beta,C,s).solve()
    z=np.array(sol.z[191:-1])
    Z=transform()[0].T@z
    U=decode(Z*unit)
    def clean(n,M):
        if n==1:return max(0.,M)
        d,H=np.linalg.eigh(M)
        return (H*np.maximum(d,0))@H.conj().T
    Z=encode([clean(n,M)for n,M in zip(O.dims,U)])
    R=matrix((f[:,0]-f[:,1:]@np.array(Z)/unit)*np.where(hm()[0],1.,.5))
    d=np.linalg.eigvalsh(R)[0]
    if prt:print(sol.status,sol.iterations,"min",round(d,7),"tr",round(b@z,5),flush=True)
    return d,Z,R,b@z
def vertex(sign,x):
    data=inputs(sign,x)
    best=(-np.inf,None)
    for W,p in [(100,.0004),(350,.00006),(1000,.00001),(5000,.000001),(100000,0.)]:
        q,z,m,h=dual(data,W,p)
        if q>best[0]:best=q,z
        if q>.00025:break
    if best[0]<=1.e-5:raise ValueError((sign,x,best[0]))
    return best
if __name__=="__main__":
    L=[(.15,.43,.5,.75),(.25,.25,0.,0.),(.19,.366,.5,.27),(.17,.18,0.,.26),(.5,.2,.1,.9),(.0,.0,1.,0.),(.5,.5,.8,.2)]
    meta();meta(-1)
    print("prepared")
    for x in L:
        for i in [1,-1]:
            data=inputs(i,x)
            t0=time.perf_counter()
            d,z,R,h=dual(data,prt=True)
            print(x,i,time.perf_counter()-t0)
            check(z)
            err=np.max(abs(matrix(pointval(i,(None,)*4,x,z))-R))
            assert err<1.e-7,err
