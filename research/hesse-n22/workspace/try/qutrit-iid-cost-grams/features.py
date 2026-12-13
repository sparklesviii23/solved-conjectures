"""Conditional quadratic forms on iid triples. All feature fitting is numerical."""
from triples import *
from scipy.special import eval_jacobi
from itertools import combinations
def tr(A):return A.trace(axis1=-2,axis2=-1).real
def ct(A,B):return np.einsum("...ij,...ji->...",A,B).real
def ip(A,B):return np.einsum("...ij,...ij->...",A.conj(),B)
def adj(A):return A.conj().swapaxes(-1,-2)
def col(X):return X[...,None,None]
def expand(R,Z):
    X,Q=build(R)
    V=X[...,None]
    A=Q@np.einsum("ijk,klm->ijlm",Z.reshape(-1,3,4),P)@adj(Q)
    J=(R[:,None,4]>np.array([[0,1,1]])).astype(float)
    return V@adj(V),A,J
def shift(A,s=1):return np.roll(A,s,axis=1)
def common(Pi,A,J,degree=4,full=0):
    # Signed contractions of an arbitrary function of two marks with the centered third draw.
    Q=I-Pi
    si=tr(A)
    B=2*A-col(si)*Q
    N=ct(B,B)/2
    def aops(s):
        Pj=shift(Pi,s);T=shift(B,s);sj=shift(si,s)
        D=shift(Pi,-s)-I/3;R=shift(J,-s)
        x=ct(Pi,Pj)
        f=ct(Pi,D);g=ct(Pj,D);h=ct(Pi@Pj,D)
        a=ct(B,Pj);b=ct(T,Pi)
        u=ct(B,D);l=ct(B@Pj,D);m=ct(B@Pj@Pi,D)
        c=ct(B,T);d=ct(B@Pj@Pi,T)
        signed=[]
        for t in (si*si,N,si*sj,a*sj,si*a,a*a,a*b,c,d):
            for r in (f,g,h):signed.append(t*r)
        for t in (si,sj,a,b):
            for r in (u,l,m):signed.append(t*r)
        signed.extend((ct(B@T,D),ct(B@Pj@Pi@T,D)))
        if full:
            signed.extend((ct(B@Pj@D,B@Pj),ct(B@Pj@D,B),ct(B@Pj@D,Pi@T),ct(B@Pj@Pi@D,T),ct(B@Pj@Pi@T,Pj@D),
                           ct(B@Pj@Pi@T,D@Pi)))
        for j in range(degree):
            v=np.polynomial.chebyshev.chebval(2*x-1,[0.]*j+[1])
            for t in signed:yield (v*t).mean(axis=1)
        yield (R*si**2*f).mean(axis=1)
        yield (R*N*f).mean(axis=1)
        yield (R*si*u).mean(axis=1)
    return np.stack([(a+b)/2 for a,b in zip(aops(1),aops(-1))],axis=1)
def profiles(Pi,A,J,hn=4,level=0):
    Q=I-Pi
    si=tr(A);B=2*A-col(si)*Q
    def buildside(s):
        X=shift(Pi,s);T=shift(B,s);sj=shift(si,s)
        l=shift(J,-s)
        x=ct(Pi,X)
        a=ct(B,X);b=ct(Pi,T)
        w=Q@X@Pi;W=Q@T@Pi
        D=Q@X@Q-col((1-x)*.5)*Q
        U=Q@T@Q+col(b*.5)*Q
        S=[si,sj,a,b]
        v=[col(s)*w for s in S]+[B@w,W]
        d=[col(s)*D for s in S]+[B,U]
        return x,l,w,D,S,v,d
    x,j,w,D,S,V,T=buildside(1)
    y,k,u,E,L,W,H=buildside(-1)
    # A tuple contains Gram entries per triple and diagonal weight modes.
    def grams(X,Y,vector=False,ex=0):
        if ex:
            if vector:
                X=X+[col(2*x-1)*v for v in X[:ex]]
                Y=Y+[col(2*y-1)*v for v in Y[:ex]]
            else:
                X=X+[(2*x-1)*v for v in X[:ex]]
                Y=Y+[(2*y-1)*v for v in Y[:ex]]
        if vector:
            a=np.stack(X,axis=2);b=np.stack(Y,axis=2)
            return np.einsum("tjixy,tjlxy->tjil",a.conj(),b).real
        return np.stack(X,2)[...,None]*np.stack(Y,2)[:,:,None,:]
    def blocks(G,distinct=True):
        # Cauchy with at most N-1 non-center marks, or the usual square.
        if distinct:
            h=(1-j)*(1-k)
            R=G*col(h)
            yield -R
            yield R
        else:yield -G
    F=S+[(2*x-1)*v for v in S]
    G=L+[(2*y-1)*v for v in L]
    if level:
        F+= [(2*x-1)**2*v for v in S[:2]]
        G+= [(2*y-1)**2*v for v in L[:2]]
    yield -grams([j*si]+[(1-j)*t for t in F],[k*si]+[(1-k)*t for t in G]),0
    yield col((1-j)*(1-k))*grams(F,G),1
    yield -grams([col(j)*B]+[col(1-j)*t for t in T],[col(k)*B]+[col(1-k)*t for t in H],True),0
    for X,Y in [(V,W),(T,H)]:
        M=grams(X,Y,True,2+level*4)
        yield -M,0
        yield M*col((1-j)*(1-k)),1
    h=ip(w,u)
    # Horizontal inner product phase with polynomial radial scale.
    denom=np.sqrt(np.maximum(1.e-28,x*y*(1-x)*(1-y)))
    z=h/denom
    ok=(x>1.e-10)&(y>1.e-10)&(x<1-1.e-10)&(y<1-1.e-10)
    z=np.where(ok,z,0)
    for n in range(2,hn+1):
        for l in range(n//2+1):
            m=n-2*l
            if m==0 and l==1:continue
            R=(z**m)*eval_jacobi(l,0,m,2*abs(z)**2-1)
            # homogeneous radial weighting, zero for parallel and orthogonal pairs
            R*=4*denom*ok
            X=S[:2+2*level];Y=L[:2+2*level]
            if level and n<5:X=F[:6];Y=G[:6]
            M=grams(X,Y)*col(R.real)
            yield -M,0
            yield M*col((1-j)*(1-k)),1
    # Slot i has arbitrary nonnegative quadratic price and angular weight.
    yield -grams([si],[si]),-1
    yield -grams([B],[B],True),-1
def covariants(Pi,A,J,N=6,degree=4,hn=4,level=0,full=0):
    free=common(Pi,A,J,degree,full)
    Z=[]
    for M,kind in profiles(Pi,A,J,hn,level):
        if kind==1:M=M*col(1/(N-1)-J)
        elif kind<0:M=M*col(J-1/N)
        H=M.mean(axis=1)
        Z.append((H+H.swapaxes(1,2))*.5)
    return free,Z
def homogeneous(H,level=0):
    d=H.shape[1];i=np.arange(d)
    f=H[:,i,i]
    if level>=0:
        l,r=np.tril_indices(d,-1)
        q=f[:,l]+f[:,r];t=2*H[:,l,r]
        f=np.c_[f,q+t,q-t]
    return f
def raw(R,C,opts):
    return covariants(*expand(R,C),*opts)
def matrix(R,C,opts,level=0):
    free,Z=raw(R,C,opts)
    return np.concatenate([free]+[homogeneous(h,level)for h in Z],1),free.shape[1]
def frame(n,seed):
    rng=np.random.default_rng(seed)
    q=np.linalg.qr(rng.normal(size=(n,3))+1j*rng.normal(size=(n,3)))[0]
    p=np.linalg.norm(q,axis=1)**2
    q/=np.sqrt(p[:,None])
    Q=I-q[:,:,None]*q[:,None,:].conj()
    H=rng.normal(size=(n,3,2))+1j*rng.normal(size=(n,3,2))
    H=Q@H
    A=H@adj(H)
    return q,p/3,A
def audit():
    for n in [5,6,7,9]:
        X,p,A=frame(n,n+31)
        P0=X[:,:,None]*X[:,None,:].conj()
        idx=np.array(list(product(range(n),repeat=3)))
        J=(shift(idx,1)==shift(idx,-1)).astype(float)
        free,Z=covariants(P0[idx],A[idx],J,n,4,6,1,1)
        w=p[idx].prod(axis=1)
        err=abs(w@free).max();err2=max(np.linalg.eigvalsh(np.einsum("t,tij->ij",w,M))[-1]for M in Z)
        print(n,"free",free.shape[-1],"blocks",len(Z),"columns",sum(M.shape[1]**2 for M in Z),"mean",err,"largest",err2)
        assert err<1.e-9 and err2<1.e-9
if __name__=="__main__":audit()
