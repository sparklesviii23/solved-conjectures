"""Numerical search for simultaneous directional failure on *distinct* labels."""
from oracle import *
from scipy.optimize import minimize
from atlas_frames import hesse_rows
from time import perf_counter as clock
import sys,os

@lru_cache(None)
def tables():
    bases=basis(3)
    E=np.eye(14)
    B=np.einsum('ip,pab->iab',E[:,3:11],bases[1:])
    lam=np.column_stack([E[:,11],E[:,12],-E[:,11]-E[:,12]])
    W=B[:,None]+(lam-E[:,13,None])[:,:,None,None]*np.eye(3)
    # A_i enters in each of columns 0,1,2
    A=np.vstack([np.r_[np.ones(3),np.zeros(11)],-np.eye(14)[:3],-pack(W).reshape(14,-1).T])
    d=np.zeros(len(A));d[0]=1;q=np.zeros(14);q[-1]=-1
    cones=[cl.ZeroConeT(1),cl.NonnegativeConeT(3)]+[cl.PSDTriangleConeT(6) for _ in range(3)]
    p=solver_params();p.tol_gap_abs=1.e-10;p.tol_feas=1.e-10
    return A,d,q,cones,p
def single(Y):
    A,d,q,cones,s=tables()
    C=A.copy()
    for i in range(3):C[4+21*i:4+21*(i+1),i]=-pack(Y[i])
    prob=cl.DefaultSolver(csc_matrix((14,14)),q,csc_matrix(C),d,cones,s)
    r=prob.solve()
    p=np.array(r.x[:3])
    # Each dual block has trace 1/3.
    a,b=np.tril_indices(6)
    H=np.zeros((3,6,6))
    H[:,b,a]=H[:,a,b]=np.array(r.z[4:]).reshape(3,21)/np.where(a==b,1,np.sqrt(2))
    Z=3*(H[:,:3,:3]+H[:,3:,3:]+1j*(H[:,3:,:3]-H[:,:3,3:]))
    return 3*r.x[-1],p[:,None,None]*Z

def make(Y,w,h=0):
    return np.concatenate([np.ascontiguousarray(Y).view(float).ravel(),w.ravel(),[h]])
def extract(u,n):
    Y=u[:6*n].view(complex).reshape(n,3)
    return Y,u[6*n:-1].reshape(n,8)
def costs(Y,w):
    r=np.maximum(norm(Y,axis=1),1.e-9)
    V=Y/r[:,None];Q=np.eye(3)-projector(V);W=np.einsum('ip,pab->iab',w,basis(3)[1:])
    s=(1-(Q@W).trace(axis1=1,axis2=2).real)/2
    A=Q@W@Q+s[:,None,None]*Q
    return A,Q,s,V,r,W
def adjgrad(state,T,inds):
    A,Q,s,V,r,W=[x[inds] for x in state]
    k=(T@Q).trace(axis1=-2,axis2=-1).real[...,None,None]/2
    gw=vec(Q@T@Q-k*Q)[...,1:]
    H=2*herm(W@Q@T)+s[...,None,None]*T-k*W
    gy=-2*(Q@H@V[...,None])[...,0]/r[...,None]
    return np.ascontiguousarray(gy).view(float),gw

class Game:
    def __init__(self,n,mode='complex'):
        self.n=n;self.mode=mode
        self.ids=np.array(list(combinations(range(n),3)))
        self.last=None
    def eq(self,u):
        Y,w=extract(u,self.n)
        return vec(Y.conj().T@Y-np.eye(3))
    def eqjac(self,u):
        Y,w=extract(u,self.n);g=(Y@basis(3)).copy().view(float)*2
        return np.pad(g.reshape(9,-1),((0,0),(0,self.n*8+1)))
    def update(self,u):
        if self.last is not None and np.array_equal(u,self.last):return
        self.last=u.copy()
        n=self.n;Y,w=extract(u,n)
        state=costs(Y,w);A,Q,s,V,r,W=state
        ids=self.ids;N=len(ids)
        h=[];Z=[]
        for i in ids:
            val,z=single(A[i])
            h.append(val);Z.append(z)
        h=np.array(h)
        self.h=h
        self.con=np.r_[h-u[-1],1-norm(A,axis=(1,2))**2,r*r-.0025]
        J=np.zeros((N+2*n,len(u)))
        t=np.arange(N)[:,None]
        gy,gw=adjgrad(state,np.array(Z),ids)
        YJ=J[:,:6*n].reshape(-1,n,6);WJ=J[:,6*n:-1].reshape(-1,n,8)
        YJ[t,ids]=gy;WJ[t,ids]=gw
        J[:N,-1]=-1
        j=np.arange(n)
        YJ[j+N,j],WJ[j+N,j]=adjgrad(state,-2*A,j)
        YJ[j+N+n,j]=2*Y.copy().view(float)
        self.J=J
    def fun(self,u):self.update(u);return self.con
    def jac(self,u):self.update(u);return self.J
    def attack(self,u,its):
        g=np.zeros(len(u));g[-1]=-1
        u[-1]=0;u[-1]=self.fun(u)[:len(self.ids)].min()
        r=minimize(lambda x:-x[-1],u,method='SLSQP',jac=lambda x:g,constraints=[
        dict(type='eq',fun=self.eq,jac=self.eqjac),dict(type='ineq',fun=self.fun,jac=self.jac)],options=dict(ftol=5.e-9,maxiter=its))
        Y,w=extract(r.x,self.n);t,V=np.linalg.eigh(Y.conj().T@Y);Y=Y@(V*t**(-.5))@V.conj().T
        a,Q,*_=costs(Y,w)
        w=w/np.maximum(np.sqrt(2)*norm(a-Q/2,axis=(1,2)),1)[:,None]
        x=make(Y,w)
        self.update(x)
        return x,self.h.min(),r.nit,r.success
def samples(n,num):
    rng=np.random.default_rng(2026+n)
    for i in range(num):
        R=rng.normal(size=(n,3))+1j*rng.normal(size=(n,3))
        if i%7==6:R=R.real+0j
        if n==9 and i%3==2:R=hesse_rows()+.07*R
        Y=np.linalg.qr(R)[0]
        w=rng.normal(size=(n,8))*.22 if i%2 else np.zeros((n,8))
        yield make(Y,w)
def check():
    n=5;g=Game(n);u=next(samples(n,1));d=3.e-4*np.random.default_rng(77).normal(size=len(u))
    for f,J in [(g.eq,g.eqjac),(g.fun,g.jac)]:
        err=np.abs((f(u+d)-f(u-d))/2-J(u)@d)/norm(d)
        print('jac',np.round(err.max(),8),flush=True)
        assert err.max()<5.e-5
    print('Hesse',single(costs(hesse,np.zeros((3,8)))[0])[0],(1-th)/3,flush=True)
def go(n,ns,its):
    t0=clock();best=0
    g=Game(n)
    for j,u in enumerate(samples(n,ns)):
        x,h,m,status=g.attack(u,its)
        if h>best+1e-7:
            best=h;np.save(f'd{n}',x)
            print(n,j,'min',h,'v',1-3*h,m,status,'time',round(clock()-t0,3),flush=True)
    print(n,'end',ns,round(clock()-t0,3),flush=True)
if __name__=='__main__':
    check()
    if len(sys.argv)>1:go(*map(int,sys.argv[1:]))
