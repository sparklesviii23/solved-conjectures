"""Real, conjugation-symmetric form of the node search."""
from field import *
import numpy as np
import clarabel as cl
import scipy.sparse as sp
import time
imag=[4,8,12,14,16]
re=[i for i in range(19)if i not in imag]
use=[k for k,(i,j)in enumerate(pairs) if (i in imag)==(j in imag)]
assert len(use)==120
diag=np.array([1. if pairs[k][0]==pairs[k][1] else 0. for k in use])
rt=np.sqrt(2.)
def sq(n):
    i,j=np.tril_indices(n)
    return i,j,np.where(i==j,1.,rt)
@lru_cache(None)
def meta(sign):
    ix=[0];fac=[1.];b=[]
    C=[cl.ZeroConeT(1)]
    H=[diag]
    for Q in (re,imag):
        C.append(cl.PSDTriangleConeT(len(Q)))
        i,j,h=sq(len(Q))
        A=np.zeros((len(i),len(use)))
        for k,(a,c,f) in enumerate(zip(i,j,h)):A[k,use.index(L.block(Q[a],Q[c]))]=f
        H.extend(A)
    H=np.array(H)
    assert H.shape==(121,120)
    cols=1
    for n in L.dims:
        C.append(cl.PSDTriangleConeT(n) if n>1 else cl.NonnegativeConeT(1))
        for i in range(n):
            for j in range(n):
                u,v=max(i,j),min(i,j)
                ix.append(cols+u*(u+1)//2+v)
                fac.append(1. if u==v else 1./rt)
        cols+=n*(n+1)//2
        b.extend((sq(n)[2]==1).astype(float))
    A=L.design(sign)
    shapes=sorted(set(f for p in A for t in p for f in t[:2]))
    terms=[]
    for i,Q in enumerate(A):
        if i not in use:
            assert all(not c and not any(v for k,v in ks)for a,b0,ks,c in Q)
            continue
        r=use.index(i)
        for a,b0,ks,c in Q:
            j=shapes.index(a);k=shapes.index(b0)
            if c:terms.append((j,k,r,0,c/den*(1-diag[r]/2)))
            for t,h in ks:
                if h:terms.append((j,k,r,ix[t+1],-fac[t+1]*(h*L.scale/den)*(1-diag[r]/2)))
    j,k,r,t,u=zip(*terms)
    return np.array(shapes,dtype=float),np.array(j),np.array(k),np.array(r)*cols+np.array(t),np.array(u),H,C,np.array(b),cols
def calc(sign,x,y):
    shapes,j,k,i,u,H,C,b,n=meta(sign)
    def f(t):
        z=float(t)
        return shapes@(z**np.arange(17))/(1+z*z)**8
    M=np.bincount(i,u*f(x)[j]*f(y)[k],minlength=n*120).reshape(120,n).T
    return M[0],M[1:],H,C,b
def matrix(d):
    M=np.zeros((19,19))
    for k,t in zip(use,d):
        i,j=pairs[k]
        M[i,j]=M[j,i]=t/(1+(i!=j))
    return M
def getdual(data,W,p,verbose=False):
    q,G,H,C,b=data
    g=np.column_stack([np.vstack([H,G]),np.r_[np.zeros(len(H)),b]])
    g=np.vstack([g,np.r_[np.zeros(120),1.]])
    beta=np.r_[-1.,np.zeros(120),b*p,0.]
    s=cl.DefaultSettings();s.verbose=False
    s.max_iter=200
    s.tol_gap_abs=s.tol_gap_rel=s.tol_feas=2.e-8
    s.max_threads=1
    S=cl.DefaultSolver(sp.csc_matrix((121,121)),np.r_[q,W],sp.csc_matrix(-g),beta,C+[cl.NonnegativeConeT(1)],s)
    t=S.solve()
    z=np.array(t.z[len(H):-1])
    U=[];w=0
    for n in L.dims:
        i,j,h=sq(n)
        A=np.zeros((n,n));A[i,j]=A[j,i]=z[w:w+len(i)]/h;w+=len(i)
        ev,v=np.linalg.eigh(A)
        M=(v*np.maximum(ev,0))@v.T
        U.extend((np.rint(M*L.scale).astype(np.int64)+50*np.eye(n,dtype=np.int64)).ravel().tolist())
    assert w==len(z)
    d=np.linalg.eigvalsh(matrix(q-G.T@z)).min()
    if verbose:print(t.status,t.iterations,d,b@z)
    return d,U
def vertex(sign,x,y):
    data=calc(sign,x,y)
    for W,p in [(250,.001),(800,.0001),(5000,.00001),(100000,.0)]:
        d,z=getdual(data,W,p)
        if d>.0004:
            E.check_z(z)
            return z,bind(sign,z)
    raise ArithmeticError((sign,x,y,d))
if __name__=="__main__":
    t=time.perf_counter()
    for x,y in [(.15,.35),(.25,.25),(.28,.28),(.354,.436),(.125,.375),(.36,.5),(.05,.498)]:
        A=calc(-1 if x!=.05 else 1,x,y)
        print(x,y)
        for W in [10.,30.,100.,300.]:getdual(A,W,.00015,True)
    print("seconds",time.perf_counter()-t)
