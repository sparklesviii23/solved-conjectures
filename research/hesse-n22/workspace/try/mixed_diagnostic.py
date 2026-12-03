"""Reproducible numerical selector diagnostic. Requires NumPy. No proof uses its scores."""
from itertools import combinations
from fractions import Fraction as F
from pathlib import Path
import argparse
import json
import numpy as np

rng=np.random.default_rng(20261129)
def make(n):
    # Rational Givens products produce exact Parseval frames.
    X=[[F(i==j) for j in range(3)] for i in range(n)]
    for k in range(5*n):
        i,j=(k%3,3+k%(n-3)) if k<n else rng.choice(n,2,replace=False)
        t=F(int(rng.choice([-7,-4,-2,2,4,7])),5)
        c,s=(1-t*t)/(1+t*t),2*t/(1+t*t)
        X[i],X[j]=[c*u+s*v for u,v in zip(X[i],X[j])],[c*v-s*u for u,v in zip(X[i],X[j])]
    rows=[]
    for row in X:
        if not any(row):return make(n)
        ray=rng.integers(-4,5,size=3).tolist()
        a=int(rng.integers(10,86));t=int(rng.integers(8,19))
        rows.append(dict(frame=list(map(str,row)),axis=ray,alpha=str(F(a,100)),trace=str(F(t,10))))
    return rows

def scores(rows):
    X=np.array([[float(F(x)) for x in r['frame']] for r in rows]); c=(X*X).sum(1); P=X/np.sqrt(c[:,None])
    s=np.array([float(F(r['trace'])) for r in rows]); alpha=np.array([float(F(r['alpha'])) for r in rows])
    h=np.cross(P,np.array([r['axis'] for r in rows]))
    if min(np.linalg.norm(h,axis=1))<1e-8:return None
    h/=np.linalg.norm(h,axis=1)[:,None]
    A=s[:,None,None]*((1-alpha[:,None,None])*(np.eye(3)-P[:,:,None]*P[:,None,:])/2+alpha[:,None,None]*h[:,:,None]*h[:,None,:])
    binary=0.
    for i,j in combinations(range(len(P)),2):
        eig=np.linalg.eigvalsh(A[j]-A[i])
        binary=max(binary,1-3*(s[i]+eig[0])/(2*s[i]+s[j]),1-3*(s[j]-eig[-1])/(s[i]+2*s[j]))
    sums=np.zeros(3);triple=binary
    z=1e-5+(1-.659*c)*np.maximum(0,np.sqrt((1+2*.757)/(2-2*.757))-1/np.sqrt(2*np.maximum(1-c,1e-15)))**2
    for S in combinations(range(len(P)),3):
        idx=list(S); T=P[idx].T
        mass=np.linalg.det(X[idx])**2
        left,_,right=np.linalg.svd(T*np.sqrt(z[idx]));U=left@right
        costs=A[idx]
        cost=lambda U:np.einsum('ji,ijk,ki->',U.conj(),costs,U).real
        sums+=mass*np.array([cost(U),sum(s[idx]),1])
        U=U.astype(complex)
        for _ in range(3):
            for i,j in ((0,1),(1,2),(0,2)):
                plane=U[:,[i,j]]
                _,vec=np.linalg.eigh(plane.conj().T@(costs[i]-costs[j])@plane)
                U[:,[i,j]]=plane@vec
        triple=max(triple,1-3*cost(U)/sum(s[idx]))
    assert abs(sums[2]-1)<1e-9
    polar=1-3*sums[0]/sums[1]
    return dict(binary=binary,polar=polar,envelope=max(binary,polar),steered=max(triple,polar))

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output',type=Path,help='New file for the initial sample')
    output=parser.parse_args().output
    best={};summary=[]
    for n in range(4,10):
        group=[]
        for _ in range(20):
            rows=make(n);out=scores(rows)
            if out is None:continue
            group.append(out)
            for key in ('envelope','steered'):
                if key not in best or out[key]<best[key]['scores'][key]:
                    best[key]=dict(rows=rows,scores=out)
        summary.append(dict(n=n,count=len(group),minima={k:min(q[k] for q in group) for k in ('envelope','steered')}))
    with output.open('x') as handle:
        json.dump(dict(seed=20261129,per_n=summary,lowest_sampled=best),handle,indent=2)
        handle.write('\n')
