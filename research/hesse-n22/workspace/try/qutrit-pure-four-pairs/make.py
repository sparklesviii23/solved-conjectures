"""Numerical discovery for an exact uniform column obstruction."""
import numpy as np
from itertools import combinations_with_replacement
import cvxpy as cp
import json
from pathlib import Path
N=10**5
I=np.eye(3,dtype=complex)
def build(V):
    t=np.rint(V[:,2].real*N).astype(np.int64)
    M=int(t@t)
    W=np.rint(np.stack([V[:,:2].real,V[:,:2].imag],axis=-1)*N*.998).astype(np.int64)
    W=M*W-t[:,None,None]*np.einsum("i,ijk->jk",t,W)[None]
    W=np.concatenate([W,np.stack([M*t,t*0],axis=1)[:,None]],axis=1)
    Z=(W[:,:,0]+1j*W[:,:,1])/(M**1.5)
    print("B",np.linalg.eigvalsh(I-Z.T@Z.conj()))
    return W,Z
def rays(Z):
    return Z/np.linalg.norm(Z,axis=1)[:,None]
def cost(Z):
    R=rays(Z)
    C=I-R[:,:,None]*R[:,None,:].conj()
    return np.concatenate([C,np.diag([0,0,1.])[None]])
def bound(C,ids):
    Z=cp.Variable((3,3),hermitian=True)
    t=cp.Variable(3,nonneg=True)
    z=cp.Variable(3)
    prob=cp.Problem(cp.Maximize(cp.real(cp.trace(Z))),[cp.sum(t)==1,cp.sum(z)==0]+[t[k]*C[i]-Z-z[k]*I>>0 for k,i in enumerate(ids)])
    val=prob.solve(solver="CLARABEL")
    T=np.rint(t.value*10**8).astype(int)
    Y=Z.value-1.e-5*I
    W=np.rint(np.stack([Y.real,Y.imag],axis=-1)*10**8).astype(int)
    return val,[list(ids),T.tolist(),W.tolist(),np.rint(z.value*10**8).astype(int).tolist()]
if __name__=='__main__':
    W,Z=build(np.load("edge.npy"))
    C=cost(Z)
    rows=[]
    for ids in combinations_with_replacement(range(5),3):
        value,row=bound(C,ids)
        print(ids,value,flush=True)
        rows.append(row)
    Path("proof.json").write_text(json.dumps([W.tolist(),rows],separators=(',',':'))+"\n")
