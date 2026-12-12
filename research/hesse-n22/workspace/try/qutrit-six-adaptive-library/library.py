"""Adversarial-cost SOCP for a prescribed library. All quantities are floating point."""
import numpy as np
from itertools import combinations,product
import clarabel as cl
import scipy.sparse as sp
from functools import lru_cache
I=np.eye(3,dtype=complex)
alpha=(5-4*np.cos(np.pi/9))/18
flag=(1-.798452204471364)/3
pauli=np.array([[[1,0],[0,1]],[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]],complex)
def star(X):return X.swapaxes(-1,-2).conj()
def P(v):return v[...,None]*v[...,None,:].conj()
def norm(V):return np.linalg.norm(V,axis=-1)
def normalize(V):return V/norm(V)[...,None]
def comp(h):
    x=I[np.argmin(abs(h),axis=-1)]
    y=normalize(np.cross(h,x).conj())
    return np.stack([y,np.cross(h,y).conj()],axis=-1)
def pieces(h):
    Y=comp(h)
    return (Y[...,None,:,:]@pauli@star(Y)[...,None,:,:])/2
@lru_cache(None)
def triples(n):
    return np.array(list(combinations(range(n),3)),int)
@lru_cache(None)
def pairs(n):
    return np.array([(i,j,k) for i,j in combinations(range(n),2) for k in range(n) if k not in (i,j)],int)
def polar(V,gains):
    G=np.array(gains,float)
    U,s,W=np.linalg.svd(V[:,None,:,:]*G[None,:,None,:])
    return U@W,s
def projectors(X):
    return P(X.swapaxes(-1,-2))
def rawcoef(cost,ids,effects):
    # cost (n,4,3,3), effects (m,3,3,3)
    c=np.empty((len(ids),len(cost),4))
    c.fill(0)
    for k in range(ids.shape[1]):
        z=ids[:,k]
        v=np.einsum('mdij,mji->md',cost[z],effects[:,k],optimize=True).real
        c[np.arange(len(ids)),z]+=v
    return c.reshape(len(ids),-1)
def pairsplit(R,sig=1):
    x,y=R[:,0,:],R[:,1,:]
    inner=np.sum(y.conj()*x,axis=-1)
    y=y*sig*np.where(abs(inner)>1e-14,inner/np.maximum(abs(inner),1e-14),1)[:,None]
    p,m=normalize(x+y),normalize(x-y)
    f=normalize(np.cross(p,m).conj())
    return p,m,f
def tilted(axes,q):
    p,m,f=axes
    x=p/np.sqrt(2)
    y=np.sqrt(.5-q)*m
    Z=np.stack([x+y,x-y,np.sqrt(2*q)*m],axis=-1)
    B=f[...,None]*np.array([np.sqrt(q),-np.sqrt(q),-np.sqrt(1-2*q)])[None,None,:]
    return Z,B
class Problem:
    def __init__(self,r,al=alpha):
        self.r=r=np.asarray(r,complex)
        self.n=n=len(r)
        self.al=al
        self.cost=pieces(r)
        self.C=self.cost.copy()
        self.C[:,0]-=al*I
        self.rows=[]
        self.socs=[]
        self.linear=[]
        self.conic=[]
        self.names=[]
        self.keep=np.zeros((n,4));self.keep[:,0]=1
    def add(self,ids,E):
        if len(ids):
            self.rows.append(rawcoef(self.C,ids,E))
            self.linear.append((ids,E))
    def phase(self,ids,Z,B,cont=True):
        # Loss under a common phase e^(i*theta).
        D=projectors(Z)+projectors(B)
        if not cont:
            self.add(ids,D)
            return
        E=projectors(Z+B)-D
        F=projectors(Z+1j*B)-D
        self.conic.append(("tilt",ids,Z,B))
        self.socs.append(np.stack([rawcoef(self.C,ids,X) for X in (D,E,F)],axis=1))
    def binary(self):
        # Test all binary assignments at contact columns.
        z=np.array([(i,j) for i in range(self.n) for j in range(self.n) if j!=i])
        H=P(self.r[z[:,0]])
        self.add(z,np.stack([H,I-H],axis=1))
    def polars(self,gains=((1,1,1),),minsv=1e-8):
        t=triples(self.n)
        U,s=polar(self.r[t].swapaxes(-2,-1),gains)
        ok=s[:,:,-1]>minsv
        ids=np.broadcast_to(t[:,None,:],(*ok.shape,3))
        self.add(ids[ok],projectors(U[ok]))
    def tilts(self,qs=(flag,),cont=True,alt=False):
        z=pairs(self.n)
        H=self.r[z]
        ok=abs(np.sum(H[:,0].conj()*H[:,1],axis=1))<1-1.e-10
        z=z[ok]
        for s in ((1,-1) if alt else (1,)):
            axes=pairsplit(H[ok],s)
            for q in qs:self.phase(z,*tilted(axes,q),cont)
    def complete(self,h,ids):
        # Arbitrary completion with the two indicated remaining labels.
        B=comp(h)
        M=B[:,None]@pauli@star(B)[:,None]/2
        R=P(h)
        v=np.stack([R,M[:,0],M[:,0]],axis=1)
        cols=[rawcoef(self.C,ids,v)]
        for t in (1,2,3):
            v=np.stack([np.zeros_like(R),M[:,t],-M[:,t]],axis=1)
            cols.append(rawcoef(self.C,ids,v))
        self.conic.append(("anchor",ids,h,B))
        self.socs.append(np.stack(cols,axis=1))
    def anchors(self):
        t=pairs(self.n)[:,[2,0,1]]
        self.complete(self.r[t[:,0]],t)
    def polaranch(self,weights=((1,1,1),)):
        t=triples(self.n)
        U,s=polar(self.r[t].swapaxes(-2,-1),weights)
        ok=s[:,:,-1]>1.e-8
        ids=np.broadcast_to(t[:,None,:],(*ok.shape,3))
        for a,b,c in [(0,1,2),(1,2,0),(2,0,1)]:
            self.complete(U[ok][:,:,a],ids[ok][:,[a,b,c]])
    def cutbinary(self,x,tol=5.e-9):
        C=np.einsum('ndij,nd->nij',self.C,x[:-1].reshape(self.n,4))
        z=np.array([(i,j) for i in range(self.n) for j in range(self.n) if i!=j])
        a,b=C[z[:,0]],C[z[:,1]]
        val,V=np.linalg.eigh(a-b)
        loss=val[:,0]+np.trace(b,axis1=-2,axis2=-1).real
        ok=loss<x[-1]-tol
        R=P(V[ok,:,0])
        self.add(z[ok],np.stack([R,I-R],axis=1))
        return len(R),min(loss)
    def solve(self,tol=2e-8):
        n=self.n
        a=np.r_[self.keep.ravel(),0.]
        flags=np.r_[np.zeros(4*n),1.]
        neq=[a[None,:]]
        bs=[np.array([float(n)])]
        cones=[cl.ZeroConeT(1)]
        def extend(A,c):
            neq.append(A)
            bs.append(np.zeros(len(A)))
            cones.extend(c)
        if self.rows:
            A=np.vstack(self.rows)
            extend(np.c_[-A,np.ones(len(A))],[cl.NonnegativeConeT(len(A))])
        A=-np.eye(4*n+1)[:-1]
        extend(A,[cl.SecondOrderConeT(4)]*n)
        for mat in self.socs:
            A=-mat.reshape(-1,4*n)
            z=np.zeros(len(A));z[::mat.shape[1]]=1
            extend(np.c_[A,z],[cl.SecondOrderConeT(mat.shape[1])]*len(mat))
        A=sp.csc_matrix(np.vstack(neq))
        b=np.concatenate(bs)
        opt=cl.DefaultSettings()
        opt.verbose=False
        opt.max_threads=1
        opt.max_iter=200
        opt.tol_feas=opt.tol_gap_abs=opt.tol_gap_rel=tol
        res=cl.DefaultSolver(sp.csc_matrix((len(a),len(a))),-flags,A,b,cones,opt).solve()
        if 'Solved' not in str(res.status):raise RuntimeError(res.status)
        self.dual=np.array(res.z)
        return np.array(res.x)
    def optimize(self,cuts=0):
        x=self.solve()
        for _ in range(cuts):
            if self.cutbinary(x)[0]==0:break
            x=self.solve()
        return x
def solve(r,mode=0,al=alpha):
    p=Problem(r,al)
    p.binary()
    p.anchors()
    p.polars()
    if mode>=1:p.tilts()
    if mode>=2:p.polaranch()
    if mode>=3:
        p.tilts((.013,.16),True,True)
        p.polars(np.array(list(product([1,1.8,.56],repeat=3))))
    return p.optimize(12 if mode>=3 else 0)
