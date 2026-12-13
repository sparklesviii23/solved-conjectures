from resplit import *
pair=np.array([(i,j)for i in range(3)for j in range(i+1)])
def trace(M):return np.trace(M,axis1=-2,axis2=-1)
def polar(G):
    u,s,v=np.linalg.svd(G)
    return u@v
def params(A):
    i,j=pair.T
    g=np.where(i==j,g4,g5)
    L=A[:,i]-col(tr(A[:,i])*g[None])*I
    K=A[:,j]-col(tr(A[:,j])*g[None])*I
    price=tr(A).max(axis=-1,keepdims=True)/cap
    return L,K,price,g
def evaluate(T,R,L,K,price,g,gradient=True):
    # T is a whole batch of local maps I+sqrt(g)E, with ||E||<=1.
    TR=T@R
    M=TR@adj(T)
    lam,U=np.linalg.eigh(M)
    w=1./lam[...,-1]
    d=np.maximum(0.,1.-lam* w[...,None])
    d[...,-1]=0.
    W=(U*np.sqrt(d)[...,None,:])@adj(U)
    S=I-col(w)*M
    eig,V=np.linalg.eigh(W@(L-K)@W)
    F=W@(V*(eig<0)[...,None,:])@adj(V)@W
    G=S-F
    B=L@F+K@G
    pc=trace(TR)/tr(R)
    r=(1-g)*tr(M)-abs(pc)**2*tr(R)
    score=tr(B)+price*w*r
    if not gradient:return score,F,G,w,r
    # Envelope derivative on the support of the rank-two remainder.
    inv=np.where(d>1.e-9,1./np.maximum(d,1.e-9),0.)
    A=B@((U*inv[...,None,:])@adj(U))
    P=outer(U[...,-1],U[...,-1])
    Y=A+adj(A)@P
    Y=(Y+adj(Y))*.5
    C=col(price*(1-g))*I-Y+col(w*(ct(M,Y)-price*r))*P
    H=col(2*w)*(C@TR-col(price*pc)*R)
    return score,F,G,w,r,H
def descend(A,R,k=8):
    args=params(A)
    g=args[-1]
    R=R[:,None]
    T=np.tile(I,(len(A),len(g),1,1)).astype(complex)
    best,F,G,w,r,H=evaluate(T,R,*args)
    B=[X.copy()for X in [T,F,G,w,r]]
    I0=col(np.sqrt(g))
    for j in range(k):
        V=I-I0*polar(H)
        step=1. if j==0 else max(.08,2/(j+2))
        T=T+(V-T)*step
        z,F,G,w,r,H=evaluate(T,R,*args)
        h=z<best;best[h]=z[h]
        for Z,X in zip(B,[T,F,G,w,r]):Z[h]=X[h]
    return best,*B
def find(Rows,C):
    V,Q=build(Rows);A=Aplanes(Q)
    E=np.einsum("ti,tjikl->tjkl",C,A)
    R=I-(col(Rows[:,5:8])*outer(V,V)).sum(axis=1)
    return E,R
def audit():
    d=np.load("../qutrit-adaptive-filter-triples/rows.npz")
    A,R=find(d["rows"][:16],d["cost"][:16])
    args=params(A)
    rng=np.random.default_rng(411)
    T=I+.4*col(np.sqrt(args[-1]))*polar(rng.normal(size=(len(A),6,3,3))+1j*rng.normal(size=(len(A),6,3,3)))
    D=rng.normal(size=T.shape)+1j*rng.normal(size=T.shape)
    *_,H=evaluate(T,R[:,None],*args)
    eps=2.e-6
    v=[evaluate(T+k*eps*D,R[:,None],*args,False)[0]for k in [-1,1]]
    err=abs((v[1]-v[0])/(2*eps)-ct(H,adj(D)))
    print("gradient maximum error",err.max(),"median",np.median(err))
    for k in (0,1,2,4,8,16,32):
        t0=time.perf_counter()
        z,*_=descend(A,R,k)
        print(k,np.sum(z.min(axis=1)<-1.e-8),z.min(axis=1).round(7),time.perf_counter()-t0)
if __name__=="__main__":audit()
