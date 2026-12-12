"""Small-basis Schur-complement solver for finding polynomial Gram certificates.
Floating optimization only. Matrices use lower triangular storage with sqrt(2) on off-diagonals.
"""
import numpy as np
from scipy import sparse
import scipy.linalg as la
from time import perf_counter as clock
import os
def tr(a):return a.swapaxes(-1,-2)
def sym(a):return (a+tr(a))*.5
def invsym(a):return sym(np.linalg.inv(a))
class Group:
    def __init__(self,n,inds,A):
        self.n=n;self.inds=inds
        a,b=np.tril_indices(n)
        self.ab=a,b;self.scale=np.where(a==b,1.,np.sqrt(2.))
        self.I=np.broadcast_to(np.eye(n),(len(inds),n,n)).copy()
        self.A=self.unpack(A)
    def unpack(self,y):
        v=y[...,self.inds]/self.scale
        X=np.empty(v.shape[:-1]+(self.n,self.n))
        a,b=self.ab
        X[...,a,b]=v;X[...,b,a]=v
        return X
    def put(self,X,z):
        a,b=self.ab;z[...,self.inds]=X[...,a,b]*self.scale
    def decompose(self,x,s,B):
        X=self.unpack(x);S=self.unpack(s)
        if self.n==1:
            self.G=(X/S)**.25;self.g=1/self.G
            self.d=np.sqrt(X*S)[:,:,0]
        else:
            L=np.linalg.cholesky(X);R=np.linalg.cholesky(S)
            U,self.d,Vt=np.linalg.svd(tr(R)@L,full_matrices=False)
            Dinv=1/np.sqrt(self.d[:,None,:])
            self.G=(L@tr(Vt))*Dinv
            self.g=(R@U)*Dinv
        self.put(tr(self.G)@self.A@self.G,B)
    def rhs(self,rd,r,mu):
        self.dr=tr(self.G)@self.unpack(rd)@self.G
        p=self.I*(mu/self.d-self.d)[:,None,:]-self.dr
        if mu:
            cross=self.x@self.s
            p-=(cross+tr(cross))/(self.d[:,:,None]+self.d[:,None,:])
        self.rr=p
        self.put(p,r)
    def direction(self,b,dx,ds):
        z=self.unpack(b)
        self.s=self.dr-z
        self.x=self.rr+z
        self.put(sym(self.G@self.x@tr(self.G)),dx)
        self.put(sym(self.g@self.s@tr(self.g)),ds)
        Dinv=1/np.sqrt(self.d)
        sc=Dinv[:,:,None]*Dinv[:,None,:]
        return np.linalg.eigvalsh(sc*self.x).min(),np.linalg.eigvalsh(sc*self.s).min()
class Solver:
    def __init__(self,A,b,c,sizes):
        # min c'x s.t. Ax=b. A already has independent rows.
        norms=np.maximum(np.linalg.norm(A,axis=1),1.e-14)
        A=A/norms[:,None];b=b/norms
        try:R=la.cholesky(A@A.T,lower=True)
        except la.LinAlgError:
            _,W,p=la.qr(A.T,mode="economic",pivoting=True)
            take=p[:sum(abs(W.diagonal())>1e-10)]
            A=A[take];b=b[take]
            R=la.cholesky(A@A.T,lower=True)
        self.A=la.solve_triangular(R,A,lower=True)
        self.b=la.solve_triangular(R,b,lower=True)
        self.R=R;self.c=c
        self.normb=max(1.,np.linalg.norm(self.b));self.normc=max(1.,np.linalg.norm(c))
        a=0;inds={}
        for n in sizes:
            l=n*(n+1)//2
            inds.setdefault(n,[]).append(np.arange(a,a+l));a+=l
        assert a==A.shape[1]
        self.groups=[Group(n,np.array(ix),self.A) for n,ix in inds.items()]
        self.rank=sum(sizes)
        self.I=np.zeros_like(c)
        for g in self.groups:g.put(g.I,self.I)
    def solve(self,itmax=60,tol=5.e-9,verbose=False):
        A,b,c=self.A,self.b,self.c;I=self.I
        x=I*(2*self.normb/np.sqrt(self.rank))
        s=I*(2*self.normc/np.sqrt(self.rank))
        y=np.zeros_like(b)
        B=np.empty_like(A);r=np.empty_like(c);dx=np.empty_like(c);ds=np.empty_like(c)
        t0=clock();best=1.e30
        for it in range(itmax):
            rd=c-A.T@y-s;rp=b-A@x
            m=x@s/self.rank
            f=x@c;g=y@b
            r1=np.linalg.norm(rp)/self.normb;r2=np.linalg.norm(rd)/self.normc
            err=max(r1,r2,abs(f-g)/(1+abs(f)+abs(g)))
            if err<best:
                best=err;sol=x.copy(),y.copy(),s.copy(),f,g,err,it
            if verbose:print('%2d %.6g %.6g %.2g %.2g %.2g t%.3f'%(it,f,g,r1,r2,m,clock()-t0),flush=True)
            if err<tol or err>max(1e-5,50*best):break
            try:
                for h in self.groups:h.decompose(x,s,B)
            except np.linalg.LinAlgError:break
            H=B@B.T
            d=1/np.sqrt(H.diagonal())
            H=(H*d[None,:])*d[:,None]
            reg=0.
            for k in range(10):
                try:
                    L=la.cho_factor(H+reg*np.eye(len(b)),lower=True)
                    break
                except la.LinAlgError:reg=max(1e-15,reg*10)
            def step(sig):
                for h in self.groups:h.rhs(rd,r,sig)
                target=(rp-B@r)*d
                w=la.cho_solve(L,target)
                u=target-H@w
                if np.linalg.norm(u)>1.e-10*np.linalg.norm(target):w+=la.cho_solve(L,u)
                dy=d*w
                v=B.T@dy
                a1=a2=-1.e-15
                for h in self.groups:
                    e1,e2=h.direction(v,dx,ds)
                    a1=min(a1,e1);a2=min(a2,e2)
                return dy,-1/a1,-1/a2
            try:
                _,a1,a2=step(0.)
                m_aff=(x+min(1,a1)*dx)@(s+min(1,a2)*ds)/self.rank
                sigma=min(.9,max(0,m_aff/m)**3)
                dy,a1,a2=step(sigma*m)
                tau=.985
                alpha=min(1.,tau*a1);beta=min(1.,tau*a2)
                x+=alpha*dx;s+=beta*ds;y+=beta*dy
            except (np.linalg.LinAlgError,ValueError):break
        return sol
def reduce(P,cuts,radius):
    # A X + B u = b, min g'u. eliminate u by an orthogonal projection.
    d=P.d;n=len(P.trace);k=len(cuts);r=P.A.shape[0]
    A=np.zeros((r+1+k,n+1+k))
    A[:r,:n]=P.A[:,d+1:].toarray()
    A[r,:n]=P.trace
    A[r:,n:]=np.eye(1+k)
    B=np.zeros((len(A),d+1));B[:r]=P.A[:,:d+1].toarray()
    B[r+1:,:d]=-np.array(cuts);B[r+1:,d]=1
    b=np.zeros(len(A));b[r]=radius
    g=np.zeros(d+1);g[d]=-1
    Q,s,Vt=la.svd(B,full_matrices=True)
    t=sum(s>1.e-10)
    Z=Q[:,t:]
    inv=Vt[:t].T@(Q[:,:t].T/s[:t,None])
    y0=inv.T@g
    assert np.linalg.norm(g-B.T@y0)<1.e-7
    sizes=sum((z[2] for z in P.cols),[])+[1]*(k+1)
    solver=Solver(Z.T@A,Z.T@b,-A.T@y0,sizes)
    return solver,lambda x:inv@(b-A@x)
def solve(P,radius=100):
    t0=clock()
    solver,free=reduce(P,P.cuts,radius)
    x,y,s,f,g,err,it=solver.solve(verbose=bool(os.getenv('VERB')))
    z=free(x)
    w=x[:len(P.trace)]
    errs=[];a=0
    for C,B in P.full:
        l=B.shape[1];errs.append(max(abs(C@z+B@w[a:a+l])));a+=l
    print('schur',it,'upper %.7g err %.3g gap %.3g trace %.4g time %.3g'%(z[-1],max(errs),err,P.trace@w,clock()-t0),end=' ',flush=True)
    return z[:-1],z[-1],w*P.sc
if __name__=='__main__':
    Q=Solver(np.array([[1.,0.,1.]]),np.array([1.]),np.array([0.,-2**-.5,0.]),[2])
    x,y,s,f,g,err,it=Q.solve(verbose=True)
    assert abs(f+.5)<1.e-6
