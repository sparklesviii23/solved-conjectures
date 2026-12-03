"""Search a fixed physical frame for failure of the specified averaged tests."""
from itertools import combinations, permutations
from pathlib import Path
import json
import sys

import cvxpy as cp
import numpy as np
from scipy.linalg import null_space

here=Path(__file__).resolve().parent
gram=here.parents[1]/'free-mass-cover/fixedframe/gram/'
sys.path.insert(0,str(here.parents[1]/'free-mass-cover/recovery/conditional-pair/verify_conditional_pair.pyz'))
from star_base import parameters, STAR


def ascomplex(values):
    v=np.array(values)
    return v[...,0]+1j*v[...,1]


def load(source):
    d=json.loads(source.read_text())
    rays=ascomplex(d['rays'])
    rays/=np.linalg.norm(rays,axis=1)[:,None]
    P=np.einsum('na,nb->nab',rays,rays.conj())
    I=np.eye(3)
    coords=lambda a: np.r_[np.diag(a).real,a[0,1].real,a[0,1].imag,a[0,2].real,a[0,2].imag,a[1,2].real,a[1,2].imag]
    p=np.linalg.solve(np.stack([coords(k) for k in P]).T,coords(I))/3
    assert min(p)>0
    R=(I-P)@ascomplex(d['factors']).reshape(len(p),3,3)/d['factor_scale']
    A=R@R.conj().swapaxes(1,2)
    A/=np.sum(p*A.trace(axis1=1,axis2=2).real)
    return rays,p,A,d


def strategies(rays,p,P,X):
    """Fixed assigned-output averages as a list of per-label matrices."""
    n=len(p);I=np.eye(3)
    a,b,c,e,q,g,L,H,J,K=map(float,parameters(STAR)[:10])
    star=np.zeros((3,n,3,3),complex)
    polar=np.zeros((3,n,3,3),complex)
    cweight=3*p
    for inds in combinations(range(n),3):
        inds=np.array(inds)
        k1,k2,k3=inds
        wmass=np.prod(cweight[inds])
        Z=rays[inds].T
        d=abs(np.linalg.det(Z))**2
        x=X[np.ix_(inds,inds)]
        xedge=x[[0,1,2],[1,2,0]]
        prod=np.trace(P[k1]@P[k2]@P[k3]).real
        f=(xedge-1/3)*(np.roll(xedge,1)-1/3)
        h=1/3+a*(sum(xedge)-1)+b*(prod-1/9)+H*sum(f)
        core=[]
        for t in range(3):
            i,j,k=np.roll(inds,-t)
            core.append((c+q*X[j,k])*P[i]+e*(P[j]@P[k]+P[k]@P[j])
                        +g*(P[j]@P[i]@P[k]+P[k]@P[i]@P[j]))
        mean=np.mean(core,axis=0)
        for t in range(3):
            i,j,k=np.roll(inds,-t)
            fi,fj,fk=np.roll(f,-t)
            O=core[t]-mean+(L*(X[i,j]+X[i,k])+J*fi+K*(fj+fk))*P[i]
            O+=(-L*X[j,k]-J*fj/2-K*fi)*P[j]+(-L*X[j,k]-J*fk/2-K*fi)*P[k]
            M=O+(h-np.trace(O).real/3)*I
            for power in range(3):
                star[power,i]+=6*np.prod(p[inds])*d**power*M
        for wi,weights in enumerate((np.ones(3),np.sqrt(cweight[inds]),1/np.sqrt(cweight[inds]))):
            U,_,Vh=np.linalg.svd(Z*weights)
            U=U@Vh
            for ii,i in enumerate(inds):
                polar[wi,i]+=wmass*d*np.outer(U[:,ii],U[:,ii].conj())
    return np.concatenate((star,polar))


def run(source, hard=True):
    rays,p,A0,data=load(source)
    v=.75;al=(1-v)/3;I=np.eye(3);qvis=.81649;beta=(1-qvis)/2
    n=len(p);P=np.einsum('na,nb->nab',rays,rays.conj())
    X=abs(rays@rays.conj().T)**2
    Q=I-P
    spans=[null_space(r.conj()[None]) for r in rays]
    B=[cp.Variable((2,2),hermitian=True) for i in range(n)]
    A=[u@b@u.conj().T for u,b in zip(spans,B)]
    s=cp.hstack([cp.real(cp.trace(b)) for b in B])
    m=min(range(n),key=lambda i:np.trace(A0[i]).real)
    delta=cp.Variable()
    tr=lambda a:cp.real(cp.trace(a))
    Y=[[tr(a@r) for r in P] for a in A]
    cons=[p@s==1,s>=s[m],s[m]>=.36,s[m]<=.50]
    for a,b,u,a0,si in zip(A,B,spans,A0,s):
        _,U=np.linalg.eigh(a0)
        t=U[:,-1]
        cons.extend([b-.055*si*np.eye(2)>>0,tr(a@np.outer(t,t.conj()))>=.61*si])
    for i,j in permutations(range(n),2):
        cons.append(((1-2*al)*s[i]-al*s[j]-delta)*I-A[i]+A[j]>>0)
    for strategy in strategies(rays,p,P,X):
        cons.append(sum(al*np.trace(f).real*si-tr(a@f) for a,f,si in zip(A,strategy,s))<=-delta)
    score={(i,j): None for i,j in combinations(range(n),2)}
    plane={}
    hnormal={}
    for i,j in score:
        x=X[i,j];u2=1-x
        a,b=Y[i][j],Y[j][i]
        plane[i,j]=(a+b-cp.norm(cp.hstack([np.sqrt(u2)*(a+b),np.sqrt(x)*(a-b)])))/2
        if hard:
            N=u2*I-P[i]-P[j]+P[i]@P[j]+P[j]@P[i]
            nv=cp.Variable()
            cons.extend(nv<=tr(A[l]@N)-al*s[l]*u2 for l in range(n))
            hnormal[i,j]=nv
    for i in range(n):
        lhs=al*s[i]+1.5*sum(p[j]*(al*(1-X[i,j])*s[j]-plane[tuple(sorted((i,j)))]) for j in range(n) if j!=i)
        if hard:
            lhs-=1.5*sum(p[j]*hnormal[tuple(sorted((i,j)))] for j in range(n) if j!=i)
        else:
            lhs-=(.5-al)*s[m]-Y[m][i]/2
        cons.append(lhs<=-delta)
        pv=[]
        for j in range(n):
            if i==j:
                continue
            xi=X[i,j];u2=1-xi
            E=qvis*Q[i]@P[j]@Q[i]+beta*u2*Q[i]
            if hard:
                mv=cp.Variable()
                cons.extend(mv>=al*sl*u2-tr(a@E) for sl,a in zip(s,A))
            else:
                mv=cp.maximum(al*s[i]*u2-tr(A[i]@E),al*s[j]*u2-tr(A[j]@E))
            pv.append(p[j]*mv)
        cons.append(al*s[i]+3*sum(pv)<=-delta)
    prob=cp.Problem(cp.Maximize(delta),cons)
    prob.solve(solver='CLARABEL',max_threads=1)
    print(source.name,hard,prob.status,delta.value, s.value if delta.value is not None else None,flush=True)
    if delta.value is not None and delta.value>1e-5:
        np.savez(here/('adverse_'+source.stem+'_'+str(hard)+'.npz'),A=np.stack([a.value for a in A]),rays=rays,p=p)


if __name__=='__main__':
    for name in sys.argv[1:] or ('reweighted_tuple.json','deleted_tuple.json'):
        for hard in (False,True):
            run(gram/name,hard)
