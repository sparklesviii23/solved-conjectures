"""Quadratic zero-expectation terms and decorated positive squares."""
from qsol import *
from spin import family
from math import sqrt
def cross(a,b):
    return sym(a,b)
def seq(V,deg):
    V=task(V)[0]
    P=projector(V);Q=np.eye(3)-P
    A=base(V);B=A-svec[:,:,None,None]*Q[:,None,:,:]/2
    tr=lambda y:np.trace(y,axis1=-2,axis2=-1).real
    def pairs(i,j,k):
        X,Y,Z=P[i],P[j],P[k];s,t=svec[i],svec[j]
        b,g=B[i],B[j];u=tr(b@Y);v=tr(g@X)
        x=tr(X@Y);r=2*x-1
        L=Z+(X+Y-2*np.eye(3))/4
        a1,a2,a3=tr(L@X),tr(L@Y),tr(X@Y@L)
        val=lambda E,H: flat(symm(tr(E[:,None]@H[None,:])))
        norm0=val(b,b)
        yield norm0*(x-.2)
        C=[cross(s,s),cross(s,t),norm0,cross(s,u),cross(t,u),cross(s,v),
           cross(u,u),cross(u,v),val(b,g),val(b@Y,g@X)]
        D=[f*h for f in C for h in (a1,a2,a3)]
        for R in [tr(b@L),tr(b@Y@L),tr(b@Y@X@L)]:
            for a in [s,t,u,v]:D.append(cross(a,R))
        D.extend([val(b@L,g),val(b@L,b@Y),val(b@Y,g@L),val(b@Y,g@X@L),val(b@Y@X,g@L)])
        D=np.array(D)
        for k in range(deg+1):yield from D*r**k
    return sum(np.array(list(pairs(*p))) for p in permutations(range(3))).T/2
def decorate(V,level):
    V=task(V)[0]
    P=projector(V);Q=np.eye(3)-P
    A=base(V);B=A-svec[:,:,None,None]*Q[:,None,:,:]/2
    tr=lambda y:np.trace(y,axis1=-2,axis2=-1).real
    def feature(i,j):
        X,Y=P[i],P[j]
        r=2*tr(X@Y)-1
        G=np.stack([svec[i],svec[j]-svec[i],4*tr(B[i]@Y),4*tr(B[j]@X)])
        return np.vstack([G*r**k for k in range(level+1)])
    def K(i,j,k):
        x,y,z=tr(P[i]@P[j]),tr(P[i]@P[k]),tr(P[j]@P[k])
        a=tr(P[i]@P[j]@P[k])-x*y
        H=tr(Q[i]@P[j]@Q[i]@P[k])
        N=(1-x)*(1-y)
        return np.array([1.,4*a,2*H-N,16*(2*a*a-x*y*H),4*a*(3*H-2*N),6*H*H-6*H*N+N*N])
    def bil(k,a,b,w):
        t=sym(a[:,None,:],b[None,:,:])
        return (t+t.swapaxes(0,1))[None,:,:,:]*k[:,None,None,None]*(w/2)
    def pivot(i,j,k):
        a,b=feature(i,j),feature(i,k)
        return bil(K(i,j,k),a,b,1)+bil(K(i,j,j),a,a,1/8)+bil(K(i,k,k),b,b,1/8)
    out=sum(pivot(i,(i+1)%3,(i+2)%3) for i in range(3))
    return out.transpose(0,3,1,2)
@lru_cache(None)
def kmat(n,sharp):
    mats=np.stack([decorate(P,n) for P in family.anchor])
    for_m=np.einsum('ipqab,q,i->pab',mats,flat(np.outer(x0,x0)),np.array([6,1])/7)
    res=[]
    for h in for_m:
        if not sharp:
            res.append(np.eye(len(h)))
            continue
        w,u=np.linalg.eigh(h)
        assert w[0]>-1.e-10
        res.append(u[:,w<1.e-10] if sharp else np.eye(len(w)))
    return res
def lift(f,pivot=1):
    B=np.eye(12)
    vv=svec.repeat(4,axis=0)
    if not pivot:
        B[:,1::4]*=-1;B[:,2::4]*=-1;B[:,3::4]*=-1
    return sym(vv,B).T@f
def compute(points,deg,level,n,sharp=True):
    s,F=family.compute(points,deg,level,n,sharp)
    out=[lift(s)]
    layout=list(F)
    if int(os.getenv("REV",0)):
        layout+=F;out.append(lift(s,0))
    if int(os.getenv("FREE",1)):
        z=np.stack([seq(g,deg) for g in points])
        out.append(z);layout.append((None,z.shape[2]))
    if int(os.getenv("DEC",1)):
        dc=int(os.getenv("DEC",1))
        M=np.stack([decorate(P,dc) for P in points])
        for j,L in enumerate(kmat(dc,sharp)):
            if not L.shape[1]:continue
            X=L.T@M[:,j]@L
            a,b=np.tril_indices(L.shape[1])
            out.append(X[:,:,a,b]*np.where(a==b,1,np.sqrt(2)))
            layout.append((("dec",j),len(a[a==b])))
    return np.concatenate(out,axis=-1),layout
def smoke():
    print('Hesse mean')
    B,l=compute(family.anchor,3,4,1)
    print(B.shape,len(l),abs(flat(np.outer(x0,x0))@((6*B[0]+B[1])/7)).max())
    rng=np.random.default_rng(433)
    w=np.exp(2j*np.pi/3);f=np.array([1,-.221+.3j,.33-.7j])
    S=np.array([np.roll(f*w**(np.arange(3)*i),j) for i in range(3) for j in range(3)])/norm(f)
    A=rng.normal(size=(9,4));A[:,0]=norm(A[:,1:],axis=-1)+rng.random(9)
    ids=np.array(list(combinations(range(9),3)))
    B,l=compute(S[ids],3,4,1)
    cost=np.einsum('pq,pqk->k',flat(A[ids].reshape(-1,12,1)*A[ids].reshape(-1,1,12)),B)
    offset=0;ed=0;pos=1
    for key,k in l:
        if key is None:
            ed=max(ed,np.max(abs(cost[offset:offset+k])))
            offset+=k
        else:
            a,b=np.tril_indices(k);M=np.zeros((k,k))
            M[a,b]=M[b,a]=cost[offset:offset+len(a)]/np.where(a==b,1,np.sqrt(2))
            pos=min(pos,np.linalg.eigvalsh(M)[0])
            offset+=len(a)
    print('frame weight',norm(adj(S)@S-3*np.eye(3)),'free sum',ed,'least eigenvalue',pos)
if __name__=="__main__":smoke()
