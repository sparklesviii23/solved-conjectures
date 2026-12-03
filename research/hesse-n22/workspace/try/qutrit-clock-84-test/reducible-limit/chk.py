import numpy as np,warnings
warnings.filterwarnings("ignore")
from core import *
import sys; sys.argv=['x','1','2211']
import ideal3 as I
rng=np.random.default_rng(5)
# 1. resonance law: kernel phase of plane triple independent of splitting
lam=np.array([1,W**2,W])
for trial in range(3):
    psi=rng.normal(size=(3,2))+1j*rng.normal(size=(3,2)); psi/=np.linalg.norm(psi,axis=1,keepdims=True)
    n=np.linalg.svd(psi.T)[2][-1].conj()   # sum n_k psi_k = 0
    pred=np.angle((lam*abs(n)**2).sum())
    out=[]
    for rep in range(3):
        a=rng.normal(size=3)+1j*rng.normal(size=3); eps=1e-4
        r=np.c_[psi,eps*a]; P=projs(r)
        C=(lam[:,None,None]*P).sum(0); u,s,vh=np.linalg.svd(C); U=u@vh
        out.append(np.angle(U[2,2]))
    print("pred",round(pred,5),"got",np.round(out,5), "U2 eigphases",np.round(np.sort(np.angle(np.linalg.eigvals(U[:2,:2]))),4))
# 2. trine doubled (2,2,2) idealized: fixed + adversary bases
import cma
pts=[np.array([np.cos(t),0,np.sin(t)]) for t in (0,2*np.pi/3,4*np.pi/3)]
def build(p):
    d=[I.ray(v) for v in pts]; e3=np.array([0,0,1.+0j])
    rays=[e3]*3+[d[0]]*2+[d[1]]*2+[d[2]]*2; P=projs(np.array(rays)); lib=[]
    from itertools import combinations
    for i,j in combinations((3,5,7),2): lib.append(clock_basis(P,0,i,j)[0])
    lib.append(I.plane_basis(P,(3,5,7)))
    base=len(lib); n=0
    for psi in d: lib.append(I.mix(psi,e3,I.perp2(psi),p[n],p[n+1]));n+=2
    for a in range(3):
        for x in range(3):
            if x==a: continue
            H=(np.outer(d[x],d[x].conj())-np.outer(d[a],d[a].conj()))[:2,:2]; w,V=np.linalg.eigh(H)
            lib.append(I.mix(np.append(V[:,1],0),np.append(V[:,0],0),e3,p[n],p[n+1]));n+=2
    for a in range(3): lib.append(I.mix(e3,d[a],I.perp2(d[a]),p[n],p[n+1]));n+=2
    G=(p[n:n+9]+1j*p[n+9:n+18]).reshape(3,3); lib.append(np.linalg.qr(G)[0])
    return P,lib,base
P,lib,base=build(rng.normal(size=60)); print("trine fixed-only",vis(lib[:base],P))
f=lambda p:(lambda r:vis(r[1],r[0]))(build(p))
best=9
for s in range(3):
    es=cma.CMAEvolutionStrategy(rng.uniform(0,6,42),1.,{'seed':s+1,'verbose':-9,'maxfevals':2500}); es.optimize(f); best=min(best,es.result.fbest)
print("trine idealized min",best)
v=0.769934; print("qubit-equivalent", 3*v/(v+2), "sqrt(3/5)->",2*np.sqrt(.6)/(3-np.sqrt(.6)))
