from triples import *
from scipy.special import eval_jacobi
def adj(A):return A.swapaxes(-1,-2).conj()
def sym(A):return (A+adj(A))/2
def col(a):return a[...,None,None]
E=np.eye(2)
def scalar(a):return col(a)*E
def dot(a,b):return np.sum(a.conj()*b,axis=-1)
def outer(a,b):return a[...,None]*b.conj()[...,None,:]
def anti(A):return scalar(np.trace(A,axis1=-2,axis2=-1))-A
def variables(R):
    return inputs(*build(R),R)
def inputs(X,Q,R,C=None):
    if C is None:
        C=np.zeros((len(R),3))
        C[:,0]=(R[:,4]>0)
        C[:,1:]=(R[:,4]>1)[:,None]
    Y=np.roll(X,1,axis=1)
    Z=np.roll(X,2,axis=1)
    P0=np.einsum("ntia,nti->nta",Q.conj(),Y)
    Q0=np.einsum("ntia,nti->nta",Q.conj(),Z)
    def datum(v,d,J):
        x=np.minimum(abs(d)**2,1.);w=v*d.conj()[...,None]
        B=outer(v,v)-scalar((1-x)*.5)
        U=w/np.sqrt(np.maximum(1.e-22,x*(1-x)))[...,None]
        U[(x<1.e-11)|(x>1-1.e-11)]=0
        return x,w,B,U,J
    return datum(P0,dot(X,Y),np.roll(C,2,axis=1)),datum(Q0,dot(X,Z),np.roll(C,1,axis=1)),C
def freepair(P0,Q0,n):
    x,w,B,U,J=P0
    y,v,A,W,K=Q0
    r=dot(w,v).real
    l=np.trace(B@A,axis1=-2,axis2=-1).real
    F=[scalar(y-1/3),2*col(y-1/3)*B,scalar(r),2*col(r)*B,2*scalar(l),4*col(l)*B,sym(outer(w,v)),A]
    for k in range(n):
        for f in F:
            yield col(np.polynomial.chebyshev.chebval(2*x-1,[0]*k+[1]))*f
    for f in (F[0],F[-1]):yield col(J)*f
def singles(f,m):
    yield from f
    if m:
        for i in range(len(f)):
            for j in range(i):
                yield f[i]+f[j]
                yield f[i]-f[j]
def pairs(f,g,m):return zip(singles(f,m),singles(g,m))
def angular(P0,Q0,C,N,hn,lev,cards):
    x,w,B,U,J=P0
    y,v,A,W,K=Q0
    one=np.ones_like(x)
    yield scalar(1/N-C)
    yield scalar(J*K-(J+K)/6)
    for a,b in pairs([J,1-J,(2*x-1)*(1-J),(2*x-1)**2*(1-J)],[K,1-K,(2*y-1)*(1-K),(2*y-1)**2*(1-K)],lev):
        yield -scalar(a*b)
    f=[1-J,(2*x-1)*(1-J),(2*x-1)**2*(1-J)]
    g=[1-K,(2*y-1)*(1-K),(2*y-1)**2*(1-K)]
    for a,b in pairs(f,g,lev):
        yield scalar(a*b*(1/(N-1)-C))
    # Additional cardinality bound from the full set of rows, including the anchor.
    for a,b in pairs([J-1/N,(x-1/3),(x-.25)**2],[K-1/N,(y-1/3),(y-.25)**2],lev):
        yield scalar(a*b*(1/N-C))
    c=dot(U,W)
    mask=(np.sum(abs(U)**2,axis=-1)>.9)&(np.sum(abs(W)**2,axis=-1)>.9)
    for k in range(1,hn+1):
        for j in range(k//2+1):
            m=k-2*j
            z=(c**m)*eval_jacobi(j,0,m,2*abs(c)**2-1)*mask
            if m:z*=np.sqrt(x*y)
            z*=np.sqrt((1-x)*(1-y))
            for a,b in pairs(f[:2],g[:2],lev):
                H=scalar(a*b*z.real)
                yield -H
                if cards:yield col(1/(N-1)-C)*H
            if k<=3:
                for t in (z,z.conj()) if m else (z,):
                    T=sym(outer(U,W)*col(t))
                    for H in (T,anti(T)):
                        for a,b in pairs(f[:2],g[:2],lev):
                            yield -col(a*b)*H
                            if cards>1:yield col((1/(N-1)-C)*a*b)*H
            if k<=3 and lev:
                for h in (1.,-1.,2.,-2.):
                    H=sym(col(z)*(E+h*B)@(E+h*A))
                    yield -H
                    yield -anti(H)
    for H in (sym(outer(w,v)),anti(sym(outer(w,v))),sym(B@A)):
        for a,b in pairs(f,g,lev):
            yield -col(a*b)*H
            if cards:yield col((1/(N-1)-C)*a*b)*H
def features(R,N=6,n=5,hn=4,lev=1,cards=1):
    P0,Q0,C=R if isinstance(R,tuple) else variables(R)
    U=[(a+b)/2 for a,b in zip(freepair(P0,Q0,n),freepair(Q0,P0,n))]
    Y=list(angular(P0,Q0,C,N,hn,lev,cards))
    H=np.array(U+Y)
    F=np.stack([H[...,0,0].real,H[...,1,1].real,2*H[...,0,1].real,2*H[...,0,1].imag],axis=-1)
    return F.reshape((len(F),len(C),12)).transpose(1,0,2).copy(),len(U)
def frame(i):
    Z=np.random.default_rng(i).normal(size=(2,6,3))
    u,_,v=np.linalg.svd(Z[0]+1j*Z[1],full_matrices=False)
    A=u@v
    p=np.sum(abs(A)**2,axis=1)
    return A/np.sqrt(p[:,None]),p/3
