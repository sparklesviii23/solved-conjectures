from features import *
from pathlib import Path
import json
base=Path(__file__).resolve().parent.parent
coeffs=np.array(json.loads((base/'qutrit-pure-symmetric-cone'/'coeff.json').read_text()))/1.e10
def tensors(z):
    m=np.array(list(profiles(8,1)))
    G=np.einsum("pi,pj,kp->kij",m,m,z[135:327].reshape(3,64))
    g=np.array(list(profiles(3,1)))
    U=np.einsum("pi,pj,kp->kij",g,g,z[327:].reshape(12,9))
    return z[:135].reshape(5,27),G,U
resources=tensors(coeffs)
upper=np.arcsin(np.sqrt(.637415))
def angles(row):
    x,y,f,g=row
    return np.array([np.arcsin(np.sqrt(x)),np.arcsin(np.sqrt(y)),np.arccos(min(np.hypot(f,g),1.)),max(0.,np.arctan2(g,f))])
def rays(q):
    r=np.cos(q[2])*np.exp(1j*q[3])
    return np.r_[np.sin(q[:2])**2,r.real,r.imag]
def terms(X,data=resources):
    T,G,U=data
    g,h,k,l,t,a,b,c1,c2,d,f,m1,m2=X[:,:13].T
    c=c1+1j*c2;m=m1+1j*m2
    x=np.sin(g)**2;y=np.sin(h)**2
    u=np.sin(g)*np.cos(g);v=np.sin(h)*np.cos(h)
    r=np.cos(k)*np.exp(1j*l);e=np.sin(k)
    j=abs(r)**2
    def free(x,y,v,r,e,a,b,c):
        B=np.polynomial.chebyshev.chebvander(2*x/.637415-1,4)@T
        W=np.stack([t*t,t*a,t*b,a*a,a*b,b*b,abs(c)**2],axis=1)
        L=np.stack([y-1/3,v*r.real,(1-y)*(j-.5)],axis=1)
        D=np.stack([t,a,b],axis=1)
        M=np.stack([c.real*e*v,(c*r.conj()).real*e*(1-y)],axis=1)
        return np.einsum("tij,ti,tj->t",B[:,:21].reshape(-1,7,3),W,L)+np.einsum("tij,ti,tj->t",B[:,21:].reshape(-1,2,3),M,D)
    Z=free(x,y,v,r,e,a,b,c)+free(y,x,u,r.conj(),-e,d,f,m)
    A=np.stack([t,a,b],axis=1);B=np.stack([t,d,f],axis=1)
    z=2*x/.637415-1;w=2*y/.637415-1
    H=G[None,:,:4,:4]+z[:,None,None,None]*G[None,:,4:,:4]+w[:,None,None,None]*G[None,:,:4,4:]+(z*w)[:,None,None,None]*G[None,:,4:,4:]
    def vector(v):return np.stack(v,axis=1).real
    Z-=np.sum(np.einsum('tkij,ti,tj->tk',H[:,:,:3,:3],A,B)*vector([r,j-.5,r*r]),axis=1)
    Z-=np.sum(np.einsum('tki,ti->tk',H[:,:,:3,3],A)*vector([-e*m.conj(),-2*e*(m*r).real,-2*e*r*m.conj()]),axis=1)
    Z-=np.sum(np.einsum('tki,ti->tk',H[:,:,3,:3],B)*vector([c*e,2*e*(c*r.conj()).real,2*e*c*r]),axis=1)
    Z-=np.sum(H[:,:,3,3]*vector([c*m.conj()*r.conj(),2*c*(m.conj()*r.conj()**2-m*e**2),2*c*m.conj()*(2*j-1)]),axis=1)
    R=vector([r**(n-2*q)*eval_jacobi(q,0,n-2*q,2*j-1) for n in range(3,7) for q in range(n//2+1)])
    return Z-np.einsum('kij,ti,tj,tk->t',U,A,B,R)
def audit(seed):
    R=geometry(6,seed)
    C=np.random.default_rng(seed).normal(size=(len(R),9))
    X=np.column_stack([np.array([angles(r)for r in R]),C])
    for z in [coeffs,np.random.default_rng(16+seed).normal(size=435)]:
        Q=np.array([np.einsum("kij,i,j,k",profile(row,5,6,2,1),c,c,z)for row,c in zip(R,C)])
        err=max(abs(terms(X,tensors(z))-Q))
        print("terms",seed,err)
        assert err<1.e-10
if __name__=="__main__":audit(13)
