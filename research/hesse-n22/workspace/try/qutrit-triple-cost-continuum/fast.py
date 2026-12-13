"""Independent scalar implementation of the higher-degree quadratic fit."""
from train import *
from pathlib import Path
src=Path(__file__).resolve().parent.parent/'qutrit-triple-cost-pairs'
def loadfit(file='richer'):
    d=np.load(src/(file+'.npz'))
    z=d["z"];assert (d['args']==[3,3,3,3,1,0]).all()
    assert np.array_equal(np.flatnonzero(z[522:]>1.e-9),[79])
    return np.ascontiguousarray(z[:252].reshape(3,84)),np.ascontiguousarray(z[252:522].reshape(3,9,10)),z[601]
def angles(r):
    x,y,f,g=r[:4]
    return np.r_[np.arcsin(np.sqrt(x)),np.arcsin(np.sqrt(y)),np.arccos(min(np.hypot(f,g),1.)),max(0.,np.arctan2(g,f)),r[5:8]]
def rays(q):
    r=np.cos(q[2])*np.exp(1j*q[3])
    return np.r_[np.sin(q[:2])**2,r.real,r.imag,0.,q[4:7]]
def forms(x):
    p=x[:,:4]
    V=np.zeros((len(x),3,3),complex)
    V[:,0,0]=1.
    V[:,1,0]=np.sin(p[:,0]);V[:,1,1]=np.cos(p[:,0])
    V[:,2,0]=np.sin(p[:,1]);V[:,2,1]=np.cos(p[:,1])*np.cos(p[:,2])*np.exp(1j*p[:,3])
    V[:,2,2]=np.cos(p[:,1])*np.sin(p[:,2])
    Q=np.broadcast_to(I[:,1:],V.shape+(2,)).copy().astype(complex)
    Q[...,0,:]=-V[...,1:].conj()
    Q[...,1:,:]-=V[...,1:,None]*V[...,None,1:].conj()/(1+V[...,0,None,None])
    return V,Q
def cheb(x):return np.stack([np.ones_like(x),2*x-1,2*(2*x-1)**2-1],axis=1)
def score(X,fit):
    C,Z,sig=fit
    V,Q=forms(X)
    a=X[:,4:7]
    P0=outer(V,V)
    T=X[:,7:19].reshape(-1,3,4)
    A=Q@np.einsum("tak,kij->taij",T,P)@adj(Q)
    s=T[:,:,:2].sum(axis=2)
    B=2*A-col(s)*(I-P0)
    N=2*ct(A,A)-s*s
    w=np.roll(a,1,1);u=np.roll(a,2,1)
    Y=np.roll(P0,1,1);K=np.roll(P0,2,1)
    # Stack cyclic directions and the other orientation in the first axis.
    def repeat(v):return np.concatenate([v,v],axis=0)
    w=np.concatenate([w,u],axis=0)
    Y=np.concatenate([Y,K],axis=0)
    F=col(a)*P0;other=I-F.sum(axis=1)
    X0=repeat(P0)
    x=ct(X0,Y)
    delta=repeat(I-other[:,None])-col(w)*Y-repeat(F)
    delta-=.25*(I-col(w)*Y-repeat(F))
    e=tr(delta);f=ct(X0,delta);g=ct(Y,delta);h=ct(X0@Y,delta)
    a0=repeat(a);s0=repeat(s);b0=repeat(B)
    b1=np.concatenate([np.roll(B,1,1),np.roll(B,2,1)])
    s1=np.concatenate([np.roll(s,1,1),np.roll(s,2,1)])
    di=ct(b0,Y);dj=ct(b1,X0)
    b=ct(b0,delta);r=ct(b0,Y@delta);z=ct(b0,Y@X0@delta)
    v=ct(b0,b1)
    T1=np.stack([s0*s1,di*dj,v],axis=-1)
    T2=np.stack([repeat(N),di*s1,di*di],axis=-1)
    T3=mult(np.stack([b,r,z],axis=-1),np.stack([s1,di,dj],axis=-1))
    L1=mult(T1,np.stack([e,f+g,h],axis=-1))
    L2=mult(T2,np.stack([e,f,g,h],axis=-1))
    l=len(x)
    H=np.concatenate([L2.reshape(l,3,-1),T3.reshape(l,3,-1)],axis=-1)
    J=np.concatenate([L1.reshape(l,3,-1),H],axis=-1)
    G=np.concatenate([T1*(f-g)[...,None],H],axis=-1)
    B0=np.concatenate([J,J*(a0+w-1)[...,None],G*(a0-w)[...,None]],axis=-1)
    rx=cheb(x)
    val=np.einsum('tni,tij,nj->ti',rx,B0,C)
    r0=h-x*f
    l0=g-2*h+x*f-(1-x)*(e-f)/2
    z0=ct(repeat(A),Y@X0@delta)
    L=np.stack([s0*f,di*f,s0*r0,di*r0,2*s0*l0,2*di*l0,z0,b/2,e*s0,e*di],axis=-1)
    W0=mult(np.moveaxis(np.stack([np.ones_like(a0),2*a0-1,(2*a0-1)**2]),0,-1),
            np.moveaxis(np.stack([np.ones_like(w),2*w-1,(2*w-1)**2]),0,-1)).reshape(l,3,9)
    val+=np.einsum('tni,tij,tik,njk->ti',rx,W0,L,Z,optimize=True)*s0
    val=.5*val.reshape(2,-1,3).sum(axis=0)
    w=np.roll(a,1,1)
    x,y=x[:len(a)],x[len(a):]
    D=X0[:len(a)]
    def marks(r,j):
        Y=np.roll(P0,j,1)
        u=((I-D)@Y@V[...,None])[...,0]
        U=u/np.sqrt(np.maximum(r*(1-r),1.e-22))[...,None]
        U[(r<1.e-11)|(r>1-1.e-11)]=0.
        p=np.sqrt(np.maximum(r*(1-r),0))*(2*r-2)*np.roll(a,j,1)
        return U,p
    U,p=marks(x,1);W,q=marks(y,2)
    g=dot(U,W)
    cov=-col(p*q)*sym(outer(U,W)*col(g.conj()))-(col(p*p)*outer(U,U)+col(q*q)*outer(W,W))/8
    val+=sig*s*ct(A,cov)
    return val.sum(axis=1)
def check():
    d=np.load(src/'richer.npz')
    R=d['rows'][:300]
    C=d['cost'][:300]
    X=np.column_stack([np.array([angles(r)for r in R]),C])
    F=loadfit()
    err=abs(score(X,F)-rowscore(R,C,d['args'])@d['z'])
    print("first",err.max(),err.mean())
    rng=np.random.default_rng(42)
    X[:,:4]=rng.uniform(0.,np.pi/2,size=(len(R),4))
    X[:,3]*=2.
    X[:,7:]=rng.normal(size=(len(R),12))
    R=np.array([rays(x)for x in X])
    err=abs(score(X,F)-rowscore(R,X[:,7:],d['args'])@d['z'])
    print("random",err.max(),err.mean())
    assert err.max()<1.e-7
if __name__=="__main__":check()
