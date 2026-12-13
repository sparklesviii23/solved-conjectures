from exact import *
import numpy as np
from point import point,residual,setupSOC,objective,unpack
import time
def case(sign,pts):
    a,b,c,t=pts
    R=(1-c*c)/(1+c*c)*complex(sign*(1-t*t)/(1+t*t),2*t/(1+t*t))
    return np.array([(2*a/(1+a*a))**2,(2*b/(1+b*b))**2,R.real,R.imag])
def encode(U):
    z=[]
    for n,v in zip(O.dims,U,strict=True):
        if n==1:z.append(round(v*unit)+128);continue
        X=np.array(v)
        M=np.tril(X.real)+np.triu(X.imag.T,1)
        z.extend((np.rint(M*unit).astype(np.int64)+128*np.eye(n,dtype=np.int64)).ravel().tolist())
    return z
def decode(z):
    w=0;U=[]
    for n in O.dims:
        A=np.array(z[w:w+n*n]).reshape(n,n)/unit;w+=n*n
        A=np.tril(A)+np.tril(A,-1).T+1j*(np.triu(A,1).T-np.triu(A,1))
        U.append(A[0,0].real if n==1 else A)
    return U
def matrix(p):
    M=np.zeros((19,19))
    for (i,j),q in zip(pairs,p,strict=True):M[i,j]=M[j,i]=q
    return M
def test(sign,x,random=0):
    t0=time.perf_counter()
    r=case(sign,x)
    v,U,(M,q,G,opt)=point(r,penalty=.00015)
    rng=np.random.default_rng(random)
    if random:
        def make(n):
            if n==1:return rng.random()
            y=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
            return y@y.conj().T
        U=[make(n)for n in O.dims]
    z=encode(U)
    check(z)
    p=matrix(pointval(sign,(None,)*4,x,z))
    W=residual(q,G,decode(z))-np.eye(19)/margin
    err=abs(W-p)
    print("random",random,"point",x,sign,"margin",np.linalg.eigvalsh(p)[0],"err",err.max(),"index",np.unravel_index(err.argmax(),W.shape),"seconds",time.perf_counter()-t0,flush=True)
    if err.max()>1.e-6:
        print(W[:4,:4],p[:4,:4])
        raise AssertionError()
if __name__=="__main__":
    for p in [(.15,.43,.5,.75),(.13,.236,.009,.005),(.43,.11,.73,.11),(.17,.18,0.,.26)]:
        for i in [1,-1]:
            test(i,p,127)
            test(i,p)
