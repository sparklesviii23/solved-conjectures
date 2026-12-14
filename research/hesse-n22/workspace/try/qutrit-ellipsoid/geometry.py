"""NumPy/SciPy regression of the entire construction. No acceptance tests for the proof."""
import numpy as np
from scipy.optimize import linprog
rng=np.random.default_rng(202612149)
rho=np.sqrt(8/9); delta=1-rho
def mat(n,m):
    return rng.normal(size=(n,m))+1j*rng.normal(size=(n,m))
def ket(a):return a[:,:,None]*a[:,None,:].conj()
def face(P,g,Y):
    n=len(g)
    N=np.vstack([np.ones(n),2*P[:,1,0].real,2*P[:,1,0].imag,P[:,0,0].real-P[:,1,1].real])
    e=np.eye(4)[0]
    res=linprog(g,A_eq=N,b_eq=e,method='highs')
    assert res.success and res.fun<=.50000001
    ix=np.flatnonzero(res.x>1.e-10)
    if len(ix)<4:return ix,res.x[ix],0
    N=N[:,ix];g=g[ix];x,y,z=Y
    B=((x+y)**2-2*delta*x*y)/(x+y+z)
    h=np.linalg.solve(N.T,g)
    force=np.array([0.,0.,(x+y-B)*(x-y)/2])-B*z*h[1:]
    force/=x*y
    f=np.linalg.norm(force)
    inv=np.linalg.inv(N)
    p0=inv@e
    if f>=rho:
        m=force/f
        mode=1
    else:
        center=rho*force/(1+f*f)
        p=inv@np.r_[1,center]
        if min(p)<=0:
            m=center
            mode=2
        else:
            d=p/np.linalg.norm(inv[:,1:],axis=1)
            j=d.argmin()
            m=center-d[j]*inv[j,1:]/np.linalg.norm(inv[j,1:])
            mode=3
    target=inv@np.r_[1,m]
    factor=min(1.,np.min(p0[target<=1.e-10]/(p0-target)[target<=1.e-10]))
    p=p0+factor*(target-p0)
    mask=p>1.e-8
    assert mask.sum()<=3 and abs(p.sum()-1)<1.e-6
    return ix[mask],p[mask],mode
def run(U,weight,Y,mixed):
    t=(abs(U[:,:2])**2).sum(1)
    sub=np.flatnonzero(t>1.e-13)
    X=U[sub]/np.sqrt(t[sub,None])
    ix,p,mode=face(ket(X[:,:2]),abs(X[:,2])**2,Y)
    X=X[ix]
    x,y,z=Y
    den=(abs(X)**2)@Y
    F=(X*Y)/np.sqrt(den[:,None])
    # Isometry extending a qubit polar factor. Top rows optimized by SVD.
    Z=X*Y*np.sqrt(p[:,None])
    Z=np.vstack([Z,np.zeros((3-len(p),3))])
    A,_,C=np.linalg.svd(Z[:,:2].T,full_matrices=True)
    basis=np.vstack([A@C[:2],C[2:]])
    # Give the third row the phase maximizing the polar inner product.
    tr=np.vdot(basis[2],Z[:,2])
    if abs(tr)>1.e-13:basis[2]*=tr/abs(tr)
    Q=ket(F)
    if mixed:
        Q=.7*Q+.3*np.diag(Y)[None,:,:]
    B=basis[:,:len(p)].T
    got=np.einsum('ki,kij,kj',B.conj(),Q,B).real.sum()
    base=((x+y)**2-2*delta*x*y)/(x+y+z)
    slack=got-base
    assert slack>=-1.e-8 and np.max(abs(basis.conj().T@basis-np.eye(3)))<1.e-10
    return slack,mode
def main():
    stats=np.zeros(4,dtype=int);lo=np.inf
    for n in range(3,14):
        for j in range(100):
            T=np.linalg.qr(mat(n,3))[0].conj()
            weight=(abs(T)**2).sum(1);U=T/np.sqrt(weight[:,None])
            assert np.max(abs((ket(U)*weight[:,None,None]).sum(0)-np.eye(3)))<1.e-10
            Y=np.array([np.exp(rng.uniform(0,4)),1.,rng.uniform(0,.0868 if j%2 else 1.)])
            slack,m=run(U,weight,Y,j%7==0)
            lo=min(lo,slack);stats[m]+=1
    print('random trials',sum(stats),'minimum slack',lo,'modes',stats.tolist())
    w=np.exp(2j*np.pi/3)
    U=np.array([[1,0,0]]+[[1/np.sqrt(3),np.sqrt(2/3)*w**i,0] for i in range(3)]+[[0,0,1]])
    gap,_=run(U,np.array([.5]*4+[1]),np.array([1.,1.,0.]),False)
    print('tetrahedral slack',gap)
    assert abs(gap)<1.e-10
    print('PASS')
if __name__=='__main__':main()
