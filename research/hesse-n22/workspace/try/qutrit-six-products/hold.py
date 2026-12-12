from spin import *
import numpy as np
from points import group
def points(count,seed=45):
    rng=np.random.default_rng(seed)
    P=[]
    for i in range(count):
        H=rng.standard_normal((3,3))
        if i%3:H=H+1j*rng.standard_normal((3,3))
        H=np.tril(H,-1)+np.tril(H,-1).conj().T
        a=np.linalg.eigvalsh(H)
        H=H/max(abs(a))
        G=np.eye(3)+[1,.9,.72,rng.uniform(),rng.uniform(.4,1)][i%5]*H
        l,u=np.linalg.eigh(G)
        P.append(u*np.sqrt(l.clip(0)))
    return P
def assess(P,c,deg=3,level=4,n=1):
    B,_=family.compute(P,deg,level,n,False)
    Z=B@c
    ret=[]
    for j,p in enumerate(P):
        H=Oracle(p,th)
        t=H.value(Z[j])
        if t is None:continue
        obj,x=t
        if H.residual(x)>1e-6:continue
        g=p@p.conj().T
        ret.append((float(obj),j,[*np.round(abs(g[[0,1,2],[1,2,0]])**2,4),round(np.linalg.det(g).real,4)]))
    ret.sort(reverse=True)
    print(len(P),len(ret),'positive',sum(t[0]>0 for t in ret),'top',ret[:2],flush=True)
    return ret
if __name__=='__main__':
    c=np.load('linear.npz')['c']
    assess(group(270),c)
    assess(points(3500),c)
