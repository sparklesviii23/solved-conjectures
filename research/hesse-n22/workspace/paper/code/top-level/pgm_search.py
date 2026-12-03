"""Numerical fixed-frame adversaries and PGM trials. Requires NumPy, SciPy and CVXPY."""
import argparse
import json
import warnings
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import cvxpy as cp
import numpy as np
from scipy.optimize import minimize
from mixed_diagnostic import make

def array(row):
    return np.array([float(F(t)) for t in row])

def adversary(rows):
    frame=np.array([array(r['frame']) for r in rows])
    n=len(rows); c=(frame*frame).sum(1); rays=frame/np.sqrt(c[:,None])
    subsets=[(idx,np.linalg.det(frame[list(idx)])**2) for idx in combinations(range(n),3)]
    subsets=[(idx,p) for idx,p in subsets if p>1e-15]
    A=[cp.Variable((3,3),symmetric=True) for _ in rows]
    tr=cp.hstack([cp.trace(a) for a in A]);v=cp.Parameter()
    constraints=[c@tr==3,tr>=.1,tr<=4]
    for a,r in zip(A,rays):
        V=np.linalg.svd(r[None])[2][1:].T
        constraints.extend([a@r==0,V.T@a@V >> 0])
    margin=cp.Variable()
    for i,j in combinations(range(n),2):
        for a,b in ((i,j),(j,i)):
            constraints.append(A[b]-A[a]+(tr[a]+margin-(1-v)*(2*tr[a]+tr[b])/3)*np.eye(3)>>0)
    terms=[]
    for idx,p in subsets:
        Y=cp.Variable((3,3),symmetric=True);t=cp.Variable(3)
        constraints.extend([t[0]==0]+[A[k]-Y-t[j]*np.eye(3)>>0 for j,k in enumerate(idx)])
        terms.append(p*(cp.trace(Y)+cp.sum(t)))
    constraints.append(sum(terms)>=1-v-margin)
    problem=cp.Problem(cp.Minimize(margin),constraints)
    lo,hi=.60,1.
    for _ in range(9):
        v.value=(lo+hi)/2
        problem.solve(solver='CLARABEL')
        if margin.value<=0:hi=v.value
        else:lo=v.value
    seed=[np.rint(a.value*10**7).astype(int).tolist() for a in A]
    return [dict(frame=r['frame'],seed=m) for r,m in zip(rows,seed)],(lo,hi)

def trial(rows):
    X=np.array([array(r['frame']) for r in rows]);c=(X*X).sum(1);rays=X/np.sqrt(c[:,None]);P=rays[:,:,None]*rays[:,None,:]
    A=np.array([(np.eye(3)-p)@((np.array(r['seed'])/10**7+1e-6*np.eye(3)))@(np.eye(3)-p) for p,r in zip(P,rows)])
    s=np.trace(A,axis1=1,axis2=2);dvals,vec=np.linalg.eigh(A)
    R=np.eye(3)-P-vec[:,:,-1,None]*vec[:,None,:,-1]
    alpha=np.clip((dvals[:,-1]-dvals[:,-2])/s,0,1)
    n=len(c);binary=0.;norm=c@s
    for i,j in combinations(range(n),2):
        lam=np.linalg.eigvalsh(A[j]-A[i])
        binary=max(binary,1-3*(s[i]+lam[0])/(2*s[i]+s[j]),1-3*(s[j]-lam[-1])/(2*s[j]+s[i]))
    z=1e-5+(1-.659*c)*np.maximum(0,np.sqrt((1+2*.757)/(2-2*.757))-1/np.sqrt(2*np.maximum(1-c,1e-15)))**2
    params=[(b,e) for b in (.03,.2,.6,1.) for e in (0,1,2)]
    costs=np.zeros(len(params)+1);sdp=0.;maxres=0.
    Y=cp.Variable((3,3),symmetric=True);t=cp.Variable(3)
    D=[cp.Parameter((3,3),symmetric=True) for _ in range(3)]
    problem=cp.Problem(cp.Maximize(cp.trace(Y)+cp.sum(t)),[t[0]==0]+[d-Y-t[j]*np.eye(3)>>0 for j,d in enumerate(D)])
    for S in combinations(range(n),3):
        ids=list(S);mass=np.linalg.det(X[ids])**2
        if mass<1e-15:continue
        for d,a in zip(D,A[ids]):d.value=(a+a.T)/2
        sdp+=mass*problem.solve(solver='CLARABEL')
        for l in range(len(costs)):
            if l==0:
                U,_,V=np.linalg.svd(rays[ids].T*np.sqrt(z[ids]));cols=(U@V).T
                effects=cols[:,:,None]*cols[:,None,:]
            else:
                b,e=params[l-1]
                M=P[ids]+(b*alpha[ids]**e)[:,None,None]*R[ids]
                def obj(y):
                    logw=np.r_[y,0.];Fmat=np.exp(logw)[:,None,None]*M
                    T=Fmat.sum(0);sign,logdet=np.linalg.slogdet(T)
                    if sign<=0:return 1e9,np.zeros(2)
                    return logdet-logw.sum(),(np.einsum('ij,kji->k',np.linalg.inv(T),Fmat)-1)[:2]
                sol=minimize(obj,np.zeros(2),jac=True,method='L-BFGS-B',bounds=[(-22,22)]*2,options=dict(ftol=1e-14,gtol=1e-9))
                Fmat=np.exp(np.r_[sol.x,0])[:,None,None]*M; lam,V=np.linalg.eigh(Fmat.sum(0))
                inv=(V*(1/np.sqrt(lam)))@V.T
                effects=inv@Fmat@inv
                tr=np.trace(effects,axis1=1,axis2=2)
                maxres=max(maxres,max(abs(tr-1)))
                kept=effects/np.maximum(1,tr)[:,None,None]
                rem=(effects-kept).sum(0); deficit=np.maximum(0,1-tr)
                if deficit.sum()>1e-12:kept+=deficit[:,None,None]/deficit.sum()*rem
                effects=kept
            costs[l]+=mass*np.einsum('ijk,ikj->',effects,A[ids])
    vs=1-3*costs/norm
    return dict(binary=binary,pgm=max(binary,max(vs)),sdp_average=1-3*sdp/norm,sdp_hybrid=max(binary,1-3*sdp/norm),pgm_schedule=int(np.argmax(vs)),max_trace_residual=maxres)

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('output',type=Path);args=parser.parse_args()
    entries=[]
    for n in range(4,10):
        rows,bracket=adversary(make(n))
        result=trial(rows)
        entries.append(dict(n=n,rows=rows,bracket=bracket,result=result))
        print(n,result,flush=True)
    with args.output.open('x') as out:json.dump(entries,out,indent=2)
