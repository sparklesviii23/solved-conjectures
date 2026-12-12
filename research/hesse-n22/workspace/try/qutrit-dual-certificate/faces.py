"""Locate rational kernel candidates by elimination on each numerical dual block."""
import os,sys,json,gzip,math,collections
from pathlib import Path
import numpy as np
from scipy import linalg as la, sparse
from fractions import Fraction as F
def freeze(t):return tuple(map(freeze,t)) if isinstance(t,list) else t
def raw(tag):
    return {p['n']:p for p in json.load(gzip.open(Path('../qutrit-dual-autopsy')/(tag+'.json.gz')))['layers']}
def info(tag,j):return json.load(open(tag+str(j)+'.json'))
def weights(tag):
    layers=raw(tag)
    vv=[]
    for j in sorted(layers):
        p=layers[j]
        d={freeze(k):v for k,v in p['moments']}
        D=info(tag,j)
        assert len(d)==len(D['keys'])
        vv.extend(d[freeze(k)] for k in D['keys'])
    return np.array(vv)
def matrix(tag,j):
    X=sparse.load_npz(('p3' if j==3 else tag+str(j))+'.npz')
    X.resize(X.shape[0],len(info(tag,j)['keys']))
    return X
def triangle(x,n):
    i,j=np.tril_indices(n)
    M=np.zeros((n,n));M[i,j]=M[j,i]=x
    return M
def sections(tag):
    e=0
    for j in range(3,5+(tag=='f')):
        D=info(tag,j)
        f=e+len(D['keys'])
        yield j,D,slice(e,f)
        e=f
def matblocks(y,D):
    a=0
    for i,(k,n,d) in enumerate(zip(D['names'],D['sizes'],D['scales'])):
        b=a+n*(n+1)//2
        yield i,tuple(k),n,d,triangle(y[a:b],n)/d,slice(a,b)
        a=b
    assert a==len(y)
def basis(M,tol=2.e-8):
    w,u=la.eigh(M)
    r=np.sum(abs(w)<=tol)
    if r==0:return w,np.empty((len(w),0))
    V=u[:,:r]
    a,b,p=la.qr(V.T,pivoting=True,mode='economic')
    N=la.solve(V[p[:r]].T,V.T).T
    return w,N
def check(tag):
    y=weights(tag)
    C=sparse.load_npz(tag+'c.npz')
    den=json.load(open(tag+'c.json'))
    u=C@y/den;u[-1]-=1
    print(tag,"C residual",max(abs(u)),np.sum(abs(u)),flush=True)
    for j,D,S in sections(tag):
        T=matrix(tag,j)
        ref=np.array(raw(tag)[j]['spectra'])[:,2]
        print("layer",j,"rows",T.shape,"nnz",T.nnz,flush=True)
        stats=collections.Counter();ndim=0;worst=0;missing=0
        out=[];F=[]
        for i,k,n,d,M,a in matblocks(T@y[S],D):
            w,N=basis(M)
            worst=max(worst,abs(w[0]-ref[i]))
            if not N.size:continue
            for z in N.T:
                gap=np.min([np.max(abs(z*m-np.rint(z*m))) for m in [1,2,3,4,6,9,12,24,36,72]])
                if gap>1.e-3:
                    missing+=1
                    if missing<=10:print("odd",i,k,n,len(N.T),"diff",round(gap,5), np.round(z[abs(z)>.0005],5)[:12])
            stats[str(k[0])]+=N.shape[1];ndim+=n*N.shape[1]
            out.append((i,k,N.T.tolist()))
            F.extend(abs(w)[abs(w)>2.e-8])
        print("kernel blocks",len(out),"equations",ndim,"stats",stats,"unrounded",missing,"first",min(F),"difference",worst,flush=True)
        json.dump(out,open(tag+str(j)+'-faces.json','w'))
if __name__=='__main__':check(sys.argv[1])
