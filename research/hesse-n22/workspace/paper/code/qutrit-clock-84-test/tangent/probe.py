"""Column-scaled membership LP for frames close to the real locus."""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np
from scipy.sparse import coo_matrix,eye,kron,hstack,vstack,csr_matrix
from scipy.optimize import linprog
from scipy.linalg import schur
from itertools import combinations
import json
from pathlib import Path
tri=np.array(list(combinations(range(9),3)))
om=np.exp(2j*np.pi/3)
n=84; labels=9
aux=np.zeros((169,84,3,9))
for k in range(n):
    for j in range(2):
        aux[2*k+j,k,0,:]=-1
        aux[2*k+j,k,j+1,:]=1
aux[-1,:,0,:]=1
AX=csr_matrix(aux.reshape(169,-1)); br=np.zeros(169);br[-1]=1

def coords(p):
    c=p[..., [0,1,2],[1,2,0]]
    return np.concatenate([p.diagonal(axis1=-2,axis2=-1).real,c.real,c.imag],axis=-1)

def lp(rays,details=False):
    P=rays[:,:,None]*rays[:,None,:].conj()
    c=P[tri[:,0]]+om**2*P[tri[:,1]]+om*P[tri[:,2]]
    u,s,v=np.linalg.svd(c);uu=u@v
    # Unitary with distinct spectrum has orthogonal eigenvectors.
    ev,vec=np.linalg.eig(uu)
    err=abs(np.swapaxes(vec.conj(),1,2)@vec-np.eye(3)).max(axis=(1,2))
    for i in np.flatnonzero(err>1.e-8):
        _,vec[i]=schur(uu[i],output='complex')
    q=vec.transpose(0,2,1);Q=q[:,:,:,None]*q[:,:,None,:].conj()
    vals=coords(Q).reshape(-1,9);target=coords(P/3);white=coords(np.eye(3)/9)
    scale=np.maximum(np.max(np.abs(vals),axis=0),1e-10)
    target=(target-white)/scale
    a=kron((vals/scale).T,eye(8,9),format='csr')
    mat=hstack([vstack([AX,a]),csr_matrix(np.r_[np.zeros(169),-target[:8].T.ravel()][:,None])],format='csc')
    res=linprog(np.r_[np.zeros(84*27),-1],A_eq=mat,b_eq=np.r_[br,np.repeat(white/scale,8)],bounds=(0,1),method='highs',options={'threads':1})
    if not res.success: return -1 if not details else None
    if details:return res,Q,scale
    return res.x[-1]

def balance(x):
    for _ in range(800):
        x=x/np.linalg.norm(x,axis=1)[:,None]
        g,V=np.linalg.eigh(x.conj().T@x)
        if max(abs(g-3))<3e-14:return x
        x=x@((V*(3/g)**.5)@V.conj().T)
    return x

def seed(rng,nr):
    if nr%3==0:
        return np.concatenate([np.linalg.qr(rng.normal(size=(3,3)))[0] for _ in range(3)])
    x=rng.normal(size=(9,3))
    if nr%3==2:
        x[:5,2]*=.1; x[5:,:2]*=.1
    return balance(x)
def bend(a,angles,t):
    x=a.astype(complex).copy()
    for (i,j),u in zip(combinations(range(9),2),angles):
        if u==0:continue
        # The infinitesimal coefficient is pure imaginary on a real frame.
        z=np.vdot(x[i],x[j]); ph=z.conjugate()/abs(z) if abs(z)>1e-15 else 1
        c,s=np.cos(t*u),np.sin(t*u)
        x[i],x[j]=c*x[i]+1j*s*ph*x[j],c*x[j]+1j*s*ph.conjugate()*x[i]
    return x
if __name__=='__main__':
    rng=np.random.default_rng(914)
    best=2
    for i in range(150):
        x=seed(rng,i)
        if np.max(abs(x.T@x-3*np.eye(3)))>1e-9: continue
        for j in range(3):
            angles=rng.uniform(-1,1,36)
            if j==0: angles[rng.choice(36,33,replace=False)]=0
            t=(.001,.01,.08)[j]
            y=bend(x,angles,t)
            v=lp(y)
            if v>=0 and v<best:
                best=v
                print(i,j,v,flush=True)
                np.savez(Path(__file__).with_name('near-real.npz'),rays=y,real=x,angles=angles,t=t)
