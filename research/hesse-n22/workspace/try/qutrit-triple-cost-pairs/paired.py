"""Quadratic pair channels for six contact triples. Float evaluations only."""
from fresh import *
from triples import traces,linear_plane
def tr(A):return np.trace(A,axis1=-2,axis2=-1).real
def ct(X,Y):return np.einsum("...ij,...ji->...",X,Y).real
def Aplanes(Q):
    A=np.zeros(Q.shape[:2]+(12,3,3),complex)
    for i in range(3):A[:,i,4*i:4*i+4]=Q[:,i,None]@P@adj(Q[:,i,None])
    return A
def mult(a,b):
    return a[...,None]*b[...,None,:]
E12=traces[:,:12]
def channel(a,V,Q,n=2,wt=1,full=0):
    """Output unsymmetrized quadratic forms. Sum over the three choices of
    the first slot and average the two orientations of the other slots."""
    p=outer(V,V)
    l=a;m=np.roll(a,1,1);u=np.roll(a,2,1)
    H=col(a)*p
    A=Aplanes(Q)
    B=2*A-col(E12)[None]*(I-p[:,:,None])
    c=E12[None]
    N=2*np.einsum('tilxy,timyx->tilm',A,A).real-mult(c,c)
    def fwd(s):
        Y=np.roll(p,s,1);X=p
        T=np.roll(B,s,1)
        w=np.roll(a,s,1)
        d=np.roll(c,s,1)
        x=ct(X,Y)
        delta=np.roll(H,3-s,1)-(I-H-np.roll(H,s,1))*.25
        e=tr(delta);f=ct(X,delta);g=ct(Y,delta);h=ct(X@Y,delta)
        di=ct(B,Y[:,:,None]);dj=ct(T,X[:,:,None])
        b=ct(B,delta[:,:,None]);r=ct(B,(Y@delta)[:,:,None]);z=ct(B,(Y@X@delta)[:,:,None])
        v=np.einsum('tilxy,timyx->tilm',B,T).real
        def bil(U,W):
            return np.einsum('tilxy,timyx->tilm',U,W).real
        # Elementwise matrices have size 12 by 12, the covariant masses are t by 3.
        symprod=[mult(c,d),mult(di,dj),v]
        asymprod=[N,mult(di,d),mult(di,di)]
        if full:
            symprod.append(bil(B@Y[:,:,None],T@X[:,:,None]))
        vary=[mult(F,C)for F in (b,r,z)for C in (d,di,dj)]
        if full:vary.extend([bil(B,T@delta[:,:,None]),bil(B@(Y@X)[:,:,None],T@delta[:,:,None])])
        for h0 in range(n):
            x0=np.polynomial.chebyshev.chebval(2*x-1,[0]*h0+[1])
            coef=[x0]
            if wt>=1:coef.extend([x0*(a+w-1),x0*(a-w)])
            if wt>=2:coef.extend([x0*(2*a-1)*(2*w-1)])
            if wt>=3:coef.extend([x0*((2*a-1)**2+(2*w-1)**2),x0*((2*a-1)**2-(2*w-1)**2)])
            for k,q in enumerate(coef):
                for H0 in symprod:
                    for L in ((f-g,) if k in [2,5] else (e,f+g,h)):
                        yield (H0*col(L*q)).sum(axis=1)
                for H0 in asymprod:
                    for L in (e,f,g,h):yield (H0*col(L*q)).sum(axis=1)
                for H0 in vary:yield (H0*col(q)).sum(axis=1)
    return np.stack([(f+g)/2 for f,g in zip(fwd(1),fwd(2))],axis=1)
def augment(R,args,data=None):
    n,wt,hn,k,g,full=args
    if data is None:V,Q=build(R);F=R
    else:
        V,Q=data
        F=(*inputs(V,Q,np.zeros_like(R),np.zeros((len(R),3))),R[:,5:8])
    X=channel(R[:,5:8],V,Q,k,g,full)
    H,free=features(F,6,n,hn,1,wt)
    U=H.reshape(len(R),-1,3,4)
    Y=np.zeros(H.shape+(12,))
    for i in range(3):
        Y[:,:,4*i:4*i+4,4*i:4*i+2]=U[:,:,i,:,None]
    G=np.concatenate([X,Y],axis=1)
    return (G+G.swapaxes(-1,-2))*.5,free+X.shape[1]
def audit(seed=6):
    q,p=frame(seed)
    basis=np.array([np.linalg.svd(a.conj()[None,:])[2].conj().T[:,1:] for a in q])
    T=np.array(list(permutations(range(6),3)))
    fake=np.column_stack([np.zeros((len(T),5)),p[T]*3])
    F,nf=augment(fake,(3,2,2,2,1,1),(q[T],basis[T]))
    A=np.zeros((nf,24,24))
    for f,row in zip(F[:,:nf],T):
        idx=(row[:,None]*4+np.arange(4)[None,:]).ravel()
        A[:,idx[:,None],idx[None,:]]+=f/120
    err=abs(A).max()
    print("seed",seed,"free",nf,"total",F.shape[1],"error",err,flush=True)
    assert err<1.e-8
if __name__=="__main__":
    for j in range(5):audit(j+5)
