"""Fit both sides of the fixed-frame B1/B2 minimax problem, for exact replay."""
import argparse
import json
from pathlib import Path
from itertools import combinations
import numpy as np
import cvxpy as cp
from scipy.linalg import null_space
from make import complex_matrix, quantize
from replay import load, pairs, volume, decimal_interval, zrange
from fractions import Fraction as F
from cover import verify_cover


def fit(path):
    data=json.loads(path.read_text())
    _,_,c,_,_=load(data)
    z=np.array([float(zrange(ci)[0]) for ci in c])
    c=np.asarray(c,float)
    raw=complex_matrix(data['rays'])
    rays=raw/np.linalg.norm(raw,axis=1)[:,None]
    Q=np.array([null_space(r.conj()[None,:]) for r in rays])
    P=np.einsum('ai,aj->aij',rays,rays.conj())
    V=np.zeros_like(P)
    for S in combinations(range(9),3):
        idx=list(S)
        T=rays[idx].T
        u,sv,vh=np.linalg.svd(T*np.sqrt(z[idx])[None,:])
        basis=u@vh
        for j,i in enumerate(S):
            g=basis[:,j]
            V[i]+=abs(np.linalg.det(T))**2*np.prod(c[idx])*np.outer(g,g.conj())
    # Coordinates below describe independent Hermitian costs on each contact plane.
    pauli=np.array([np.eye(2),[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]])/2
    ops=np.einsum('iak,tkm,ibm->itab',Q,pauli,Q.conj())
    contacts=np.einsum('itab,jba->ijt',ops,P).real
    x=np.minimum(1,abs(rays.conj()@rays.T)**2)
    coef=np.einsum('itab,iba->it',ops,V).real
    y=cp.Variable((9,4))
    t=cp.Variable()
    d=cp.Variable((9,9))
    a=cp.vstack([contacts[i]@y[i] for i in range(9)])
    constraints=[c@y[:,0]==3,cp.SOC(y[:,0],y[:,1:],axis=1)]
    vol_constraint=t>=.25-cp.sum(cp.multiply(coef,y))
    constraints.append(vol_constraint)
    for i,j in combinations(range(9),2):
        constraints.append(cp.SOC(d[i,j],cp.hstack([np.sqrt(1-x[i,j])*(a[i,j]+a[j,i]),np.sqrt(x[i,j])*(a[i,j]-a[j,i])])))
    pivot_constraints=[]
    for i in range(9):
        score=y[i,0]/12
        for j in range(9):
            if i==j: continue
            root=d[min(i,j),max(i,j)]
            score+=c[j]/2*((1-x[i,j])*y[j,0]/12-(a[i,j]+a[j,i]-root)/2)
        con=t>=score+a[:,i]/2-5*y[:,0]/12
        pivot_constraints.append(con)
        constraints.append(con)
    cp.Problem(cp.Minimize(t),constraints).solve(solver='CLARABEL')
    print('numerical fixed-frame minimax',t.value,flush=True)
    yy=y.value
    cost=np.einsum('it,itab->iab',yy,ops)
    factors=[]
    for A in cost:
        eig,U=np.linalg.eigh(A)
        factors.append(quantize((U*np.sqrt(np.maximum(1e-10,eig))).reshape(-1),10**10))
    adversary=dict(data,factors=factors)
    adversary.pop('operator_cap',None)
    tup=load(adversary)
    adversary['expected']={name:decimal_interval(*span) for name,span in
                        [('B1',volume(adversary,tup)),('B2',pairs(tup))]}
    path.with_name('minimax_upper.json').write_text(json.dumps(adversary,separators=(',',':'))+'\n')
    # Each cone's dual subgradient determines the exact plane mixtures to round.
    pivot_weights=np.array([p.dual_value for p in pivot_constraints])
    volume_weight=vol_constraint.dual_value
    W=np.r_[volume_weight,pivot_weights.reshape(-1)]
    wi=np.rint(np.maximum(W,0)*1e9).astype(int)
    den=int(wi.sum())
    cert=dict(volume=str(F(int(wi[0]),den)),gamma=str(F(max(1,int(t.value/3*1e6)-15),10**6)),pairs=[])
    # Nondegenerate pair optima use the basis directly from the fitted costs.
    for i in range(9):
        axes=[None]*9
        for j in range(9):
            if i==j:continue
            left,sv,_=np.linalg.svd(rays[[i,j]].T,full_matrices=False)
            vec=left@np.linalg.eigh(left.conj().T@(cost[i]-cost[j])@left)[1][:,0]
            coeff=np.linalg.lstsq(raw[[i,j]].T,vec,rcond=None)[0]
            axes[j]=quantize(coeff/np.linalg.norm(coeff),10**9)
        for b in range(9):
            w=int(wi[1+9*i+b])
            if w>0:cert['pairs'].append(dict(weight=str(F(w,den)),pivot=i,default=b,planes=axes))
    try:
        verify_cover(data,cert,tighten=True)
        path.with_name('minimax_lower.json').write_text(json.dumps(cert,separators=(',',':'))+'\n')
    except AssertionError:
        print('Active axes do not certify this margin; use exact rounded primal SDP.')


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('fixture',type=Path)
    fit(parser.parse_args().fixture)
