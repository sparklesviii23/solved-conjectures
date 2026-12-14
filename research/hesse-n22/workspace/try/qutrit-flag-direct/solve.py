"""Floating SDP generator for integer lists of scaled ternary measurements."""
from itertools import combinations
from pathlib import Path
import numpy as np
from scipy import sparse as sp
import clarabel as cl
import json,sys
I=np.eye(3)
def Hs():
    for k in [0,1]:
        yield np.outer(I[k],I[k])-np.outer(I[2],I[2])
    for i,j in combinations(range(3),2):
        v=np.outer(I[i],I[j])
        yield v+v.T
        yield 1j*(v-v.T)
H=np.stack(list(Hs()))
B=np.stack([I,*H])
def psd(Y):
    F=np.block([[Y.real,-Y.imag],[Y.imag,Y.real]])
    ix=np.tril_indices(6)
    return F[:,ix[0],ix[1]]*np.where(ix[0]==ix[1],1,np.sqrt(2))
def coords(Y):
    a=Y.trace(axis1=-1,axis2=-2).real/3
    d=[a,Y[:,0,0].real-a,Y[:,1,1].real-a]
    for i,j in combinations(range(3),2):
        d.extend([Y[:,i,j].real,Y[:,i,j].imag])
    return np.stack(d,axis=1)
assert np.allclose(coords(B),np.eye(9))
def frame(o):
    z=np.array(o['z'])@np.array([1.,1j])/1.e9
    d,U=np.linalg.eigh(z.T@z.conj())
    Y=(U*d**-.5)@U.conj().T
    X=z@Y.T
    return X[:,:,None]*X.conj()[:,None,:]
def solve(E,fixed=None):
    n=len(E);J=list(combinations(range(n),3));m=len(J);d=17*m+1
    eq=np.zeros((n,9,d));w=np.zeros((3,9,17))
    w[:,0,0]=1;w[0,1:,1:9]=np.eye(8);w[1,1:,9:]=np.eye(8)
    w[2,1:]=-w[0,1:]-w[1,1:]
    for i,T in enumerate(J):
        eq[list(T),:,i*17:(i+1)*17]=w
    t=coords(E);rhs=t.copy();rhs[:,1:]=0
    eq[:,:,-1]=rhs-t
    D=np.einsum('ij,tjk->tik',psd(B).T,w).reshape(63,17)
    cone=sp.kron(sp.eye(m),-D)
    M=sp.vstack((sp.csc_matrix(eq.reshape(-1,d)),sp.hstack((cone,sp.csc_matrix((63*m,1))))),format='csc')
    y=np.r_[rhs.ravel(),np.zeros(63*m)]
    cost=np.zeros(d);cost[-1]=-1
    K=[cl.ZeroConeT(9*n)]+[cl.PSDTriangleConeT(6)]*(3*m)
    if fixed is not None:
        cost[:]=0
        row=np.zeros((1,d));row[0,-1]=1
        M=sp.vstack([row,M],format='csc')
        y=np.r_[fixed,y]
        K=[cl.ZeroConeT(9*n+1)]+K[1:]
    s=cl.DefaultSettings();s.verbose=False;s.max_threads=1
    s.tol_gap_abs=s.tol_gap_rel=s.tol_feas=2.e-9
    out=cl.DefaultSolver(sp.csc_matrix((d,d)),cost,M,y,K,s).solve()
    val=out.x[-1];A=np.reshape(out.x[:-1],(m,17))
    R=np.einsum('ia,jka,klm->ijlm',A,w,B)
    err=np.linalg.norm(eq.reshape(-1,d)@out.x-rhs.ravel())
    print(n,str(out.status),round(val,10),'balance',err,'least eig',np.min(np.linalg.eigvalsh(R)),flush=True)
    return val,A
def rounded(A,L):
    x=np.rint(A*L).astype(np.int64)
    R=np.einsum('jk,klm->jlm',x[:,1:9],H)
    T=np.einsum('jk,klm->jlm',x[:,9:],H)
    add=np.maximum(0,np.ceil(-np.linalg.eigvalsh(np.stack([R,T,-R-T])).min((0,2))).astype(np.int64)+2-x[:,0])
    x[:,0]+=add
    return x.tolist()
if __name__=='__main__':
    data=json.loads(Path('../qutrit-flag-leakage/frames.json').read_text())
    obj={}
    exploratory=sys.argv[1:]==["maximize"]
    for o in data:
        print(o['id'],end=' ')
        val,A=solve(frame(o),None if exploratory else .815)
        if val<.79:continue
        L=10**11
        obj[o['id']]={'scale':L,'visibility':int(val*L),'weights':rounded(A,L)}
    Path('trial.json' if exploratory else 'strategies.json').write_text(json.dumps(obj,separators=(',',':'))+'\n')
