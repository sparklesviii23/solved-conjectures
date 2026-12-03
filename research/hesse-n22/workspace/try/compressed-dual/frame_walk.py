"""Numerical contact search. Frames move on the complex Stiefel manifold.
Each LP uses finite PSD cost generators. Binary and polar responses give cuts.
Floating-point results are diagnostics only.
"""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
os.environ['VECLIB_MAXIMUM_THREADS']='1'
import json
from pathlib import Path
from itertools import combinations
import numpy as np
from scipy.optimize import linprog

root=Path(__file__).resolve().parent
rng=np.random.default_rng(20261129)

def noise(shape):
    return rng.normal(size=shape)+1j*rng.normal(size=shape)

def evaluate(f,v):
    n,d=f.shape
    c=np.sum(abs(f)**2,axis=1)
    r=f/np.sqrt(c[:,None])
    P=r[:,:,None]*r[:,None,:].conj()
    Q=np.eye(d)-P
    # Both endpoint-rank and full-rank costs with freely variable traces.
    e=np.einsum('nij,nkj->nki',Q,noise((n,7,d)))
    e/=np.linalg.norm(e,axis=-1)[:,:,None]
    A=np.concatenate([Q[:,None]/(d-1),e[:,:,:,None]*e[:,:,None,:].conj()],axis=1)
    W=(1-v)/d*np.eye(d)-A
    S=np.array(list(combinations(range(n),d)))
    u,s,vh=np.linalg.svd(f[S].transpose(0,2,1));ok=s[:,-1]>1e-8
    U=(u@vh)[ok].transpose(0,2,1)
    G=U[:,:,:,None]*U[:,:,None,:].conj()
    volume=np.prod(s[ok],axis=1)**2
    x=abs(r.conj()@r.T)**2
    rho=np.einsum('i,j,ij,ipq,jkpq->jk',c,c,x,P.conj(),A).real
    pairs=np.array(list(combinations(range(n),2)))
    i,j=pairs.T
    norm=c[:,None]*np.ones(A.shape[:2])
    cuts=[]; best=np.inf; maxrho=None
    y=np.ones(A.shape[:2])/(d*A.shape[1])
    for step in range(24):
        H=np.einsum('nk,nkij->nij',y,W)
        val,U=np.linalg.eigh(H[i]-H[j])
        proj=(U*(val>0)[:,None,:])@U.conj().transpose(0,2,1)
        bs=np.trace(H[j],axis1=1,axis2=2).real+np.maximum(val,0).sum(1)
        sc=(G.reshape(-1,d*d)@H.reshape(n,-1).conj().T).real.reshape(-1,d,n)
        ids=sc.argmax(2); poltotal=volume@sc.max(2).sum(1)
        gap=float(max(poltotal,bs.max()))
        best=min(best,gap)
        if gap < -1e-8:
            valrho=float(np.sum(rho*y))
            maxrho=valrho if maxrho is None else max(maxrho,valrho)
        targets=np.zeros((1+min(7,len(bs)),n,d,d),complex)
        np.add.at(targets[0],ids.ravel(),(volume[:,None,None,None]*G).reshape(-1,d,d))
        for k,b in enumerate(np.argsort(bs)[-len(targets)+1:],1):
            targets[k,i[b]]=proj[b];targets[k,j[b]]=np.eye(d)-proj[b]
        rows=np.einsum('lnij,nkij->lnk',targets.conj(),W).real.reshape(len(targets),-1)
        cuts.extend(rows)
        mat=np.array(cuts)
        if maxrho is None:
            fit=linprog(np.r_[np.zeros(y.size),1],A_ub=np.c_[mat,-np.ones(len(mat))],
              b_ub=np.zeros(len(mat)),A_eq=[np.r_[norm.ravel(),0]],b_eq=[1],
              bounds=[(0,None)]*y.size+[(None,None)],method='highs')
            if not fit.success or fit.fun>=0:break
            y=fit.x[:-1].reshape(y.shape)
        else:
            fit=linprog(-rho.ravel(),A_ub=mat,b_ub=np.full(len(mat),-1e-7),
              A_eq=[norm.ravel()],b_eq=[1],bounds=(0,None),method='highs')
            if not fit.success:break
            y=fit.x.reshape(y.shape)
    return best,maxrho

def main():
    rows=[]
    for d,v in ((3,.75),(4,.65)):
        for n in range(d+1,d*d+1):
            f=np.linalg.qr(noise((n,d)))[0];best=np.inf
            for k in range(5):
                prop=f if not k else np.linalg.qr(f+.14*noise(f.shape))[0]
                g,r=evaluate(prop,v)
                rows.append(dict(d=d,n=n,step=k,tested_margin=g,feasible_rho=r))
                if g<best:best=g;f=prop
            print(d,n,best,flush=True)
            (root/'frame_walk_results.json').write_text(json.dumps(rows,indent=2))

if __name__=='__main__':main()
