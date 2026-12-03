"""Fixed-t SOCP feasibility followed by bisection (all columns retain their labels)."""
from itertools import combinations
import numpy as np
from scipy import sparse
import clarabel as cl
T=list(combinations(range(7),3))
SIG=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]],complex)
I=np.eye(3)
def build(r,both):
    r=r/np.linalg.norm(r,axis=1)[:,None]
    p=r[:,:,None]*r[:,None,:].conj();q=I-p
    v=np.linalg.qr(np.concatenate([r[:,:,None],np.tile(I,(7,1,1))],axis=2))[0][:,:,1:]
    basis=[];keys=[];d=[]
    for t in T:
        a=r[list(t)].T;u,s,h=np.linalg.svd(a);basis.append(u@h);d.append(np.prod(s)**2)
        if both and s[-1]>1e-10:
            for i in t:keys.append((i,*[j for j in t if i!=j]))
    n=35+4*len(keys);e=np.zeros((7,n,3,3),complex)
    for k,t in enumerate(T):
        for j,c in zip(t,basis[k].T):e[j,k]=np.outer(c,c.conj())
    for k,(i,j,l) in enumerate(keys):
        a=35+4*k;e[i,a]=p[i];e[j,a]=e[l,a]=q[i]/2
        e[j,a+1:a+4]=v[i]@SIG@v[i].conj().T/2;e[l,a+1:a+4]=-e[j,a+1:a+4]
    m=v[:,None].conj().swapaxes(-1,-2)@e@v[:,None]
    h=np.stack([m.trace(axis1=-1,axis2=-2).real/2,m[:,:,0,1].real,m[:,:,0,1].imag,(m[:,:,0,0]-m[:,:,1,1]).real/2],axis=1)
    return h,e.trace(axis1=-1,axis2=-2).real,keys,basis,np.array(d),v
def solve(r,both=True,steps=19):
    h,tr,keys,basis,d,v=build(r,both);n=tr.shape[1];mass=tr.sum(0)/3
    mass[np.abs(mass)<1e-12]=0
    base=sparse.vstack([sparse.csr_matrix(mass),-sparse.eye(n)],format='csc')
    cones=[cl.ZeroConeT(1),cl.NonnegativeConeT(35)]+[cl.SecondOrderConeT(4) for _ in keys]+[cl.SecondOrderConeT(4) for _ in range(7)]
    b=np.zeros(1+n+28);b[0]=1;P=sparse.csc_matrix((n,n));c=np.zeros(n)
    settings=cl.DefaultSettings();settings.verbose=False;settings.max_iter=130;settings.tol_feas=2e-10
    def trial(t):
        H=h.copy();H[:,0]-=t*tr
        A=sparse.vstack([base,sparse.csc_matrix(H.reshape(28,n))],format='csc')
        sol=cl.DefaultSolver(P,c,A,b,cones,settings).solve()
        if 'Infeasible' in str(sol.status):return None
        x=np.array(sol.x)
        if max(abs(mass@x-1),-min(x[:35]),np.max((H[:,0]@x)+np.linalg.norm(H[:,1:]@x,axis=1)))>5e-9:return None
        if keys:
            blocks=x[35:].reshape(-1,4)
            if np.max(np.linalg.norm(blocks[:,1:],axis=1)-blocks[:,0])>5e-9:return None
        return x
    lo=0;hi=.5;x=trial(hi)
    assert x is not None
    for _ in range(steps):
        t=(lo+hi)/2;new=trial(t)
        if new is None:lo=t
        else:hi=t;x=new
    return dict(v=1-3*hi,polar=float(x[:35].sum()),x=x.tolist(),D=float(max(d)),width=3*(hi-lo))
