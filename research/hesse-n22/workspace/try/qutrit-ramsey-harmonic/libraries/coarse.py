"""Visibility LP for libraries of projective measurements with elements of any rank,
and the mixing-oblivious (coarse) library at reducible frames."""
import numpy as np,sys,warnings
warnings.filterwarnings("ignore")
from itertools import combinations
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
from core import hvec,projs,clock_basis,W
def vis_pvm(pvms,P,v_only=True):
    n=len(P); I=np.eye(3)
    off=[];tot=0
    for m in pvms: off.append(tot); tot+=len(m)*n
    nb=len(pvms); nv=tot+nb+1
    rows=[];cols=[];vals=[];beq=[];r=0
    for b,m in enumerate(pvms):
        for c in range(len(m)):
            for i in range(n): rows.append(r);cols.append(off[b]+c*n+i);vals.append(1.)
            rows.append(r);cols.append(tot+b);vals.append(-1.);beq.append(0.);r+=1
    for b in range(nb): rows.append(r);cols.append(tot+b);vals.append(1.)
    beq.append(1.);r+=1
    Qv=[[hvec(q) for q in m] for m in pvms]
    for i in range(n-1):
        dirv=hvec(P[i]/3-I/9);u0=hvec(I/9)
        for k in range(9):
            for b,m in enumerate(pvms):
                for c in range(len(m)):
                    q=Qv[b][c][k]
                    if abs(q)>1e-14: rows.append(r);cols.append(off[b]+c*n+i);vals.append(q)
            rows.append(r);cols.append(nv-1);vals.append(-dirv[k]);beq.append(u0[k]);r+=1
    A=coo_matrix((vals,(rows,cols)),shape=(r,nv)).tocsr()
    c=np.zeros(nv);c[-1]=-1
    res=linprog(c,A_eq=A,b_eq=beq,bounds=[(0,None)]*(nv-1)+[(None,None)],method='highs')
    return res.x[-1] if res.status==0 else np.nan
def pr(v): return np.outer(v,v.conj())
def fine(B): return [pr(B[:,c]) for c in range(3)]
def coarse(u): q=pr(u); return [q,np.eye(3)-q]
