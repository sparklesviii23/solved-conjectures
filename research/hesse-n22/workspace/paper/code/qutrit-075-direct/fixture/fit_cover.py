"""Fit nonnegative B1/B2 mixtures. Only cover.py accepts an exact certificate."""
import argparse
import json
from pathlib import Path
from itertools import combinations
from fractions import Fraction as F
import numpy as np
import cvxpy as cp
from scipy.linalg import null_space
from make import complex_matrix,quantize
from replay import zrange,load
from cover import verify_cover


def fit(path, output):
    data=json.loads(path.read_text())
    _,_,c,A,_=load(data)
    A=np.array([complex_matrix(a) for a in A])
    z=np.array([float(zrange(ci)[0]) for ci in c])
    c=np.array(c,float)
    raw=complex_matrix(data['rays'])
    rays=raw/np.linalg.norm(raw,axis=1)[:,None]
    Q=np.array([null_space(v.conj()[None,:]) for v in rays])
    Fvol=np.zeros((9,3,3),complex)
    for S in combinations(range(9),3):
        ind=list(S)
        T=rays[ind].T
        U,_,V=np.linalg.svd(T*np.sqrt(z[ind])[None,:])
        for n,k in enumerate(ind):
            p=(U@V)[:,n]
            Fvol[k]+=np.prod(c[ind])*abs(np.linalg.det(T))**2*np.outer(p,p.conj())
    def projected(Fk):
        H=np.trace(Fk,axis1=1,axis2=2)[:,None,None]*np.eye(3)/12-Fk
        return Q.conj().transpose(0,2,1)@H@Q
    matrices=[projected(Fvol)]
    strategies=[None]
    diag=np.eye(3)
    def append(cost,polar=False):
        for i in range(9):
            F0=np.zeros((9,3,3),complex)
            averaged_normal=np.zeros((3,3),complex)
            axes=[None]*9
            for j in range(9):
                if j==i:continue
                T=rays[[i,j]].T
                left,sv,right=np.linalg.svd(T,full_matrices=False)
                if sv[-1]<1e-12:continue
                if polar:
                    g=(left@right)[:,0]
                else:
                    g=left@np.linalg.eigh(left.conj().T@(cost[i]-cost[j])@left)[1][:,0]
                coef=np.linalg.lstsq(raw[[i,j]].T,g,rcond=None)[0]
                axes[j]=quantize(coef/np.linalg.norm(coef),10**9)
                B=left@left.conj().T
                u=np.outer(g,g.conj())
                w=c[j]/2*np.prod(sv)**2
                F0[i]+=w*u
                F0[j]+=w*(B-u)
                averaged_normal+=w*(diag-B)
            for b in range(9):
                Fs=F0.copy()
                Fs[b]+=averaged_normal
                strategies.append(dict(pivot=i,default=b,planes=axes))
                matrices.append(projected(Fs))
    append(A,True)
    append(A)
    for it in range(12):
        arr=np.array(matrices)
        fractions=cp.Variable(len(arr),nonneg=True)
        t=cp.Variable()
        constraints=[cp.sum(fractions)==1]
        for i in range(9):
            cone=cp.reshape(arr[:,i].reshape(-1,4).T@fractions,(2,2),order='C')-t*c[i]*np.eye(2)
            constraints.append(cone >> 0)
        problem=cp.Problem(cp.Maximize(t),constraints)
        problem.solve(solver='CLARABEL')
        print(path.stem,it,t.value,flush=True)
        if t.value>1e-5:
            ww=np.maximum(0,np.rint(fractions.value*10**7)).astype(int)
            den=int(ww.sum())
            cert=dict(volume=str(F(int(ww[0]),den)),gamma=str(F(max(1,int(t.value*10**6)-3),10**6)),pairs=[])
            for k in np.flatnonzero(ww[1:])+1:
                cert['pairs'].append(dict(**strategies[k],weight=str(F(int(ww[k]),den))))
            verify_cover(data,cert)
            output.write_text(json.dumps(cert,separators=(',',':'))+'\n')
            return
        dual=[constraint.dual_value for constraint in constraints[1:]]
        append(Q@np.array(dual)@Q.conj().transpose(0,2,1))
    print('No certified mixture from this restricted dictionary.')


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('fixture',type=Path)
    parser.add_argument('certificate',type=Path)
    args=parser.parse_args()
    fit(args.fixture,args.certificate)
