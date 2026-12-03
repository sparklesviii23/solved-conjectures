"""Numerical inner approximations using actual labeled projective bases; not rigorous threshold certificates."""
from itertools import combinations
from math import sqrt
import numpy as np
from scipy.optimize import linprog
rng=np.random.default_rng(1515)
d=4
L,H=np.triu_indices(d,1)
def flat(P):
    return np.r_[np.diag(P).real,P[L,H].real,P[L,H].imag]
def polar(X):
    U,_,W=np.linalg.svd(X)
    return U@W
def probe(name,V):
    n=V.shape[1]
    T=np.array([np.outer(v,v.conj()) for v in V.T])
    assert np.linalg.norm(T.sum(0)-np.eye(d))<1e-10
    noise=np.array([np.trace(E).real*np.eye(d)/d for E in T])
    params=[]
    def add(U,ids):
        col=np.zeros((n,16))
        for k,i in enumerate(ids):
            col[i]+=flat(np.outer(U[:,k],U[:,k].conj()))
        params.append(col[:-1].ravel())
    for ids in combinations(range(n),d):
        U=polar(V[:,ids])
        add(U,ids)
        for j in range(3):
            X=(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))*.16
            add(polar(U+X),ids)
    for i in range(n):
        add(np.eye(d),[i]*d)
    offset=np.array([flat(P) for P in noise])[:-1].ravel()
    change=np.array([flat(P) for P in T-noise])[:-1].ravel()
    lhs=np.block([[np.asarray(params).T,-change[:,None]],[np.ones((1,len(params))),np.zeros((1,1))]])
    res=linprog(np.r_[np.zeros(len(params)),-1],A_eq=lhs,b_eq=np.r_[offset,1],bounds=[(0,None)]*len(params)+[(0,1)],method="highs")
    if res.success:
        return name,len(params),res.x[-1],np.max(np.abs(lhs@res.x-np.r_[offset,1]))
    return name,len(params),None,res.message
for n,freq in [(5,[0,1,2,3]),(7,[0,2,3,4]),(8,[0,1,3,5]),(9,[0,1,3,7]),(10,[0,2,5,7]),(12,[0,1,5,9])]:
    print(probe(f"harmonic {n}/{freq}",np.exp(2j*np.pi*np.outer(freq,np.arange(n))/n)/sqrt(n)),flush=True)
for n in [7,9,11]:
    for j in range(3):
        V=np.linalg.qr(rng.normal(size=(n,d))+1j*rng.normal(size=(n,d)))[0].conj().T
        print(probe(f"random tight {n}/{j}",V),flush=True)
