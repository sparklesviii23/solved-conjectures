"""Numerical tests for arbitrary strengths under the rank-one score and shorting reductions."""
import numpy as np
from itertools import combinations
from functools import lru_cache
from scipy.optimize import minimize
I=np.eye(3);v=(1+4*np.cos(np.pi/9))/6;al=(1-v)/3
rng=np.random.default_rng(20261214)
def mat(n,m):return rng.normal(size=(n,m))+1j*rng.normal(size=(n,m))
def haar(n):
    a=np.linalg.qr(mat(n,3))[0]
    p=(abs(a)**2).sum(axis=1)/3
    return a/np.sqrt(3*p[:,None]),p
def frames():
    w=np.exp(2j*np.pi/3)
    for t in (0,np.pi/9):
        U=np.stack([np.roll(np.array([0,1,-w**i*np.exp(1j*t)])/np.sqrt(2),k) for i in range(3) for k in range(3)])
        yield 'SIC'+str(t),U,np.ones(9)/9
    U=np.zeros((5,3),complex);U[0,0]=1;U[1,2]=1;U[2:,0]=1/np.sqrt(3);U[2:,1]=np.sqrt(2/3)*w**np.arange(3)
    yield 'tetra',U,np.array([1,2,1,1,1])/6
    U=np.zeros((7,3),complex);U[0,0]=1;U[1:,0]=.5;U[1:4,1]=U[4:,2]=np.sqrt(.75)*w**np.arange(3)
    yield 'two-trine',U,np.array([3]+[4]*6)/27
    U=np.array([[np.cos((i//2)*2*np.pi/3)*np.sqrt(2/3),np.sin((i//2)*2*np.pi/3)*np.sqrt(2/3),(-1)**i/np.sqrt(3)] for i in range(6)])
    yield 'real6',U,np.ones(6)/6
    yield 'basis',I,np.ones(3)/3
@lru_cache(None)
def triples(n):
    return np.array(list(combinations(range(n),3)))
def calc(U,p,s,sh=False,opt=False):
    # sh=False positive rank-one scores W_i at target v. tr(Y)=1.
    # sh=True shorted matrix of trace-one Y common to all losses.
    n=len(p);t=triples(n)
    D=abs(np.linalg.det(U[t]))**2
    pr=27*np.prod(p[t],axis=1)*D
    assert abs(sum(pr)-1)<1.e-7
    a=abs(U)**2;l=a@s;d=a@(s*s)
    if sh:
        Z=U*s;h=l;R=1-al*(1-d/l)[t].sum(1)
    else:
        z=(1-al)*l;delta=z*z-4*al*(v+al)*d
        if delta.min()<-1.e-9:return None
        lam=2*d/(z+np.sqrt(delta.clip(0)))
        if min(s)-al*lam.max()<-1.e-9 or (l-al*lam).min()<=0:return None
        Z=U*(s-al*lam[:,None]);h=l-al*lam
        R=v*np.ones(len(t))
        assert np.max(abs(np.sum(abs(Z)**2,axis=1)-v*lam*h))<1.e-7
    C=Z[t];L=h[t].sum(1)
    if opt:
        C=C/np.sqrt(h[t][...,None])
        L=np.full_like(L,3.)
    G=C@C.conj().transpose(0,2,1)
    d=np.linalg.det(G).real.clip(0);w=np.trace(G,axis1=-2,axis2=-1).real
    F=.5*(w*w-(abs(G)**2).sum((1,2)));B=.25*(R*L-w)**2
    pos=2*np.sqrt(R*L*d);good=pos+F-B
    den=np.mean(s[np.arange(3)]*s[np.roll(np.arange(3),1)])*3
    active=pr>1.e-12
    # square (4 R L det C - max(0,B-F)^2), and direct radical
    sq=pos**2-(B-F).clip(0)**2
    m=(np.sqrt(np.linalg.eigvalsh(G).clip(0)).sum(1)**2/L-R)
    out=np.array([pr@sq/den**4, pr@good/den**2,pr@m/den,pr@(D*m)/(pr@D)/den,m[active].max()/den])
    return out
if __name__=='__main__':
    F=list(frames())
    for name,U,p in F:
        for sh in (False,True):
            z=[]
            for j in range(1000):
                s=rng.dirichlet(np.full(3,[.5,2,12,10000000][j%4]))
                if 1-s.max()<.0001:continue
                Q=np.linalg.qr(mat(3,3))[0]
                r=calc(U@(Q if j%3 else I),p,s,sh)
                if r is not None:z.append(r)
            print(name,sh,len(z),'min',np.round(np.min(z,0),7),'negative',np.sum(np.array(z)<-1.e-8,0),flush=True)
    for sh in (False,True):
        z=[]
        for j in range(8000):
            s=rng.dirichlet(np.full(3,[.5,2,12,10000000][j%4]))
            if 1-s.max()<.0001:continue
            r=calc(*haar(rng.integers(4,10)),s,sh)
            if r is not None:z.append(r)
        print('haar',sh,len(z),'min',np.round(np.min(z,0),7),'negative',np.sum(np.array(z)<-1.e-8,0),flush=True)
