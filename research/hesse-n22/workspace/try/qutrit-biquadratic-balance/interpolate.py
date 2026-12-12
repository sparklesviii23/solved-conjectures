"""Split the earlier polynomial interpolation into raw square matrices and balance each."""
from pathlib import Path
import sys,os,contextlib,io
import numpy as np
from balance import channel,tr,P,I,star
here=Path(__file__).resolve().parent
stress=here.parent/'qutrit-interpolation-stress'
sys.path[:0]=[str(here.parent/'qutrit-two-frame-interpolation'),str(stress)]
old=Path.cwd()
try:
    os.chdir(stress)
    import stress as prior
finally:os.chdir(old)
n=prior.n
def raw(V):
    G=star(V)@V
    D=np.linalg.det(G).real
    E=V@(G@G-3*G+(9-tr(G@G))[...,None,None]/2*I)
    J=D[...,None,None]*V
    R=n.a*E+n.b*J+n.c*J@G
    xx={u:abs(G[...,u[0],u[1]])**2-.25 for u in n.pairs}
    S=sum(xx.values())
    for i,j in n.pairs:
        k=3-i-j
        t=(3*xx[i,j]-1.8*S)[...,None]
        def vec(c,h):
            return t*(c[0]*J[...,h]+c[1]*E[...,h])
        r,s,f=n.rule[0,1]
        for l,h in [(0,i),(0,j),(2,k)]:R[...,h]-=vec(r[l],h)
        for h,o in ((i,j),(j,i)):
            A=np.zeros_like(R)
            B=np.zeros_like(R)
            for l,z in enumerate([h,o,k]):
                A[...,z]=vec(s[l],h)
                B[...,z]=(1 if l==0 else -1)*vec(f[l],k)
            yield A+B,.25
            yield A-B,.25
    yield R,1
def generators(V,plain=False):
    return sum(channel(Y,plain)*m for Y,m in raw(V))
def verify(plain=True):
    rng=np.random.default_rng(17)
    V=rng.normal(size=(120,3,3))+1j*rng.normal(size=(120,3,3))
    V/=np.linalg.norm(V,axis=-2,keepdims=True)
    ph=np.exp(1j*rng.normal(size=(120,1,3)))
    U=np.linalg.qr(V)[0]
    perm=[1,2,0]
    err=[]
    for X in (V,V[...,perm]):
        M=generators(X)
        e=np.max(abs(M.sum(1)-tr(M).mean(1)[:,None,None]*I))
        b=np.max(abs(tr(M)-tr(M).mean(1,keepdims=True)))
        p=np.max(abs(generators(X*ph)-M))
        u=np.max(abs(generators(U@X)-U[:,None]@M@star(U)[:,None]))
        err.extend([e,b,p,u])
    err.append(np.max(abs(generators(V)[...,perm,:,:]-generators(V[...,perm]))))
    print('balance and covariance',err)
    if plain:
        print('max difference from earlier extension before balancing',np.max(abs(generators(V,True)-prior.generators(V))))
    assert max(err)<2e-10
def examples():
    yield 'hesse',n.H.T,np.ones(9)/3
    yield from prior.special()
def report():
    prior.generators=generators
    print('local balance | total balance | worst leakage | trace one loss | ratio loss')
    for tag,V,w in examples():
        print(tag,prior.stress(V[None],w[None])[0])
if __name__=='__main__':
    verify()
    report()
