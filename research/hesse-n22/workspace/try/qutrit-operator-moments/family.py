"""Matrix-valued conditional harmonic kernels, in the coordinates of the marked plane."""
from oracle import *
import os
def geom(n,seed=10):
    r=np.random.default_rng(seed)
    P=[]
    for i in range(n):
        X=r.random((3,3))+1j*r.random((3,3))
        X-=.5+.5j
        if i%7==1:X=X.real+0j
        if i%7==2:X=hesse+r.uniform(.02,.2)*X
        if i%7==3:X[:,2]=0
        if i%7==4:X[1]=X[0]
        if i%7==5:X=line+r.uniform(.02,.1)*X
        P.append(X/norm(X,axis=1)[:,None])
    return P
def equal(n):
    P=[]
    for x in np.linspace(0,1,n):
        for phi in [0,np.pi/3,np.pi*.7,np.pi]:
            try:P.append(vectors(x,x,x,phi))
            except ValueError:pass
        P+=[vectors(x,x,1.,0),vectors(x,0.,0.,0)]
    return P
anchor=[hesse,line,double,triple]
def harmonics(K):
    for m in range(K+1):
        for n in range(K+1-m):
            yield m,n
def raw(VV,deg=3,level=4,n=2):
    V=np.array(VV).reshape((-1,3,3))
    v=V.reshape((-1,3))
    U=np.array([ortho(u) for u in v])
    a,b=[np.roll(V,-j,axis=1).reshape((-1,3)) for j in [1,2]]
    def dot(u,w):return np.sum(u.conj()*w,axis=-1)
    def outer(u,w):return u[:,:,None]*w[:,None,:].conj()
    def comp(u):return np.einsum('iab,ia->ib',U.conj(),u)
    j=comp(a);k=comp(b)
    r=dot(v,a);s=dot(v,b)
    x=abs(r)**2;y=abs(s)**2
    g=dot(j,k);h=r*s.conj()
    c=dot(a,b);z=abs(c)**2
    R=(h*c).real;B=(1-x)*(1-y);H=abs(g)**2;D=B-H
    X=projector(j);Y=projector(k);I=np.broadcast_to(np.eye(2),X.shape)
    M=outer(j,k);C=herm(c[:,None,None]*M);L=herm(h.conj()[:,None,None]*M)
    def packm(F):
        return vec(herm(F)).reshape(-1,12)
    def mats(U,W,f,t):return packm(U*f[:,None,None]+W*t[:,None,None])*.5
    def zero():
        yield packm(I*((x+y)[:,None,None]*.5-1/3))
        yield packm((X+Y)*.5-I/3)
        for t in range(deg+1):
            f=(2*x-1)**t;l=(2*y-1)**t
            for A,B in [(I,I),(X,Y)]:
                for u,w in [(y-1/3,x-1/3),(z-1/3,z-1/3),(R-x/3,R-y/3)]:
                    yield mats(A,B,u*f,w*l)
            for A,B in [(Y-I/3,X-I/3),(C-X/3,C-Y/3),(L,L)]:
                yield mats(A,B,f,l)
    yield None, np.stack(list(zero()),axis=-1)
    rf=[(2*x-1)**d for d in range(n+1)]
    sf=[(2*y-1)**d for d in range(n+1)]
    def f(v,q):return v**q if q>=0 else v.conj()**(-q)
    from math import comb
    for m,d in harmonics(level):
        l=m-d;u=min(m,d)
        K=f(g,l)*sum(comb(u,r)*comb(u+abs(l),r)*H**(u-r)*(-D)**r for r in range(u+1))
        if m>=d:
            S=(K*f(h,l))[:,None,None]
            A=[P*r[:,None,None] for P in [I,X] for r in rf]
            B=[P*r[:,None,None] for P in [I,Y] for r in sf]
            out=np.empty((len(V),12,len(A),len(A)))
            for i in range(len(A)):
                for t in range(i+1):
                    out[:,:,i,t]=out[:,:,t,i]=packm(S*(A[i]@B[t]+A[t]@B[i])*.5)
            yield ('H',m,d),out
        F=herm((K*f(h,l-1))[:,None,None]*M)
        for name,T in [('v',F),('w',I*np.trace(F,axis1=-2,axis2=-1)[:,None,None]-F)]:
            out=np.empty((len(V),12,n+1,n+1))
            for i in range(n+1):
                for t in range(i+1):
                    out[:,:,i,t]=out[:,:,t,i]=packm(T*((rf[i]*sf[t]+rf[t]*sf[i])*.5)[:,None,None])
            yield (name,m,d),out
def rowkernels(deg,level,n,sharp=True):
    for key,W in raw(anchor,deg,level,n):
        if key is None:continue
        gram=np.einsum('i,ijab->ab',np.array([48,8,24,1])/81,W[:,::4])/3
        v,g=np.linalg.eigh(gram)
        assert v.min()>-1.e-10,(key,v)
        L=g[:,v<1.e-11] if sharp else np.eye(len(v))
        yield key,L
def compute(points,deg,level,n,sharp=True):
    p=np.array(points)
    kernels=dict(rowkernels(deg,level,n,sharp))
    out=[];layout=[]
    for key,W in raw(p,deg,level,n):
        if key is None:
            out.append(W);layout.append((key,W.shape[-1]))
        else:
            L=kernels[key]
            if not L.shape[1]:continue
            H=adj(L)@W@L
            a,b=np.tril_indices(L.shape[1])
            out.append(H[:,:,a,b]*np.where(a==b,1,np.sqrt(2)))
            layout.append((key,L.shape[1]))
    return np.concatenate(out,axis=-1),layout
def target():
    v,U=task(hesse)
    a,s,b=np.linalg.svd(v.T)
    e=(a@b).T
    return vec((1-th)/3*np.eye(2)-compress(U,projector(e))).ravel()
if __name__=='__main__':
    P=geom(24)
    B,l=compute(anchor+P,3,4,2)
    print(B.shape,len(l),target().round(6))
    print('Hesse mean',abs(np.einsum('i,ijk->k',np.array([48,8,24,1])/81,B[:4,::4])).max())
    r=np.linalg.lstsq(B[:4].reshape(48,-1),np.r_[target(),np.zeros(36)],rcond=1e-8)
    print('linear equality',r[2],norm(B[:4]@r[0]-np.r_[target(),np.zeros(36)].reshape(4,-1)))
