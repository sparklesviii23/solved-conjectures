"""Linear coefficients of the anchor polynomial. u=9p, v=9q."""
from algebra import *
axes=[(0,0),(1,0),(2,0),(1,1),(2,1)]
dualaxes=axes+[(b,a) for a,b in axes if a!=b]
swap=(1,0,2)
def directs(D,p,q):
    a=F(1,3)*(p+q)
    h=[one*(a-p)-xx*q,one*(a-q)-xx*p,xx*(-2*a)]
    u=[M*z for M in (I,Y) for z in h]
    u+=[I*a-Y*q,Y*(a-q),Y*(xx*(-q))]
    r=2*xx-1;v=one
    for _ in range(D+1):
        for M in u:yield M*v
        v=v*r
    v=one
    for _ in range(D+2):
        for M in (I,Y):yield M*(v*(1-p-q))
        v=v*r
def size(D):return 9*(D+1)+2*(D+2)
def dims(D,H,wmean):
    d,h=size(D),size(H)
    return d,h,d+2*h+int(wmean)*(H+2)+3+int(wmean)
def each(a,M,D,H):
    # one direction X=i, Y=j, Z=mark
    w=1-a;N=8
    d,h,l=dims(D,H,bool(M))
    T=list(potentials(D,0))
    V=list(directs(D,0,0))
    Vp=list(directs(D,F(1,9),0));Vq=list(directs(D,0,F(1,9)))
    for n in range(d):
        yield n,1,1,0,T[n][1]*a - V[n]
        yield n,2,1,0,V[n]-Vp[n]
        yield n,1,2,0,V[n]-Vq[n]
    m=9*(H+1)
    for r in [(0,2,1),(2,0,1)]:
        xi=r[0];z=r[1]
        g=[0,0,a]
        Q=list(directs(H,g[xi],g[z]))
        g[0]=F(1,9)
        R=list(directs(H,g[xi],g[z]))
        for j,(_,L) in enumerate(potentials(H,0)):
            if j<m:
                yield d+j,1,1,xi,(L*w-Q[j]).perm(r)
                yield d+j,2,1,xi,(Q[j]-R[j]-L*F(1,9)).perm(r)
            else:
                yield d+j,1,1,xi,L.perm(r)*F(N-1,10)
                yield d+j,1,0,xi,L.perm(r)*(-9*w*F(1,10))
                yield d+j,2,0,xi,L.perm(r)*F(1,10)
        d+=h
    a0=G[0,2]*G[2,0]
    if M:
        r=2*a0-1;f=one
        for j in range(H+2):
            yield d,1,1,1,I*(f*w)
            yield d,1,1,2,I*(f*(-M))
            yield d,2,1,1,I*(f*F(-1,9))
            yield d,2,1,0,I*(f*F(1,9))
            f=f*r;d+=1
    yield d,1,0,2,I
    yield d,0,0,2,I*(F(-9,N)*w)
    yield d+1,1,0,2,I*a0
    yield d+1,0,0,2,I*(F(-9,N)*(F(1,3)-a))
    yield d+2,1,0,2,X
    yield d+2,0,0,2,I*F(-3,N)
    d+=3
    if M:
        yield d,1,0,0,I
        yield d,0,0,2,I*(F(-9,N)*M)
        d+=1
    assert d==l
    yield l,1,0,0,I

def mixed(a,M,D,H):
    d,h,l=dims(D,H,bool(M))
    out=[{b:blank() for b in axes} for _ in range(l+1)]
    for i,p,q,k,V in each(a,M,D,H):
        if p>=q:
            Y=out[i][p,q][1];Y[k]=Y[k]+V
        if p<=q:
            Y=out[i][q,p][1];Y[swap[k]]=Y[swap[k]]+V.perm(swap)
    return out
def normalcols(D,H,M,slack=False):
    d,h,l=dims(D,H,bool(M))
    U=[blank() for _ in range(l+1)]
    for (_,_,j),Y in forms((0,0,0),D,0):
        U[j][1][:]=Y
    if slack:U[-1][1][:]=[I,I,I]
    return U
if __name__=='__main__':
    import numpy as np
    import affine,cone,kernel
    def eva(P):
        return sum(float(b)*np.prod([Gs[i,(i+1)%3]**((m>>(8*i))&15)*Gs[(i+1)%3,i]**((m>>(8*i+4))&15) for i in range(3)]) for m,b in P.items())
    def evaluate(M):
        return eva(M.c)*np.eye(3)+sum(eva(a)*np.outer(r[i],r[j].conj()) for (i,j),a in M.B.items())
    rng=np.random.default_rng(42)
    a=F(17,100);m=F(233,100)
    for H in [1,2]:
        D=2;M=m
        Mixed=mixed(a,M,D,H)
        T=normalcols(D,H,M)
        for t in range(3):
            r=rng.normal(size=(3,3))+1j*rng.normal(size=(3,3));r/=np.linalg.norm(r,axis=1,keepdims=True)
            Gs=r.conj()@r.T
            _,b=cone.make(r);R=kernel.features(r,b,D,0);r0=kernel.features(r,b,H,0)
            p,q=rng.uniform(size=2)/3
            W=affine.simple_form(r,b,R,r0,0,1,2,p,q,float(a),D,H,1,float(m),'min')
            def coord(t):
                return np.einsum('iab,idba->id',np.array([evaluate(z) for z in t[1]]),b).real.ravel()
            theta=np.zeros_like(W)
            for i,z in enumerate(Mixed):
                for (u,v),o in z.items():
                    theta[i]+=(9*p)**u*(9*q)**v*coord(o)
                    if u!=v:
                        tt=blank();tt[1][:]=[o[1][k].perm(swap) for k in swap]
                        theta[i]+=(9*p)**v*(9*q)**u*coord(tt)
            diff=np.max(abs(theta-W))
            print('D,H',D,H,'diff',diff,'at',np.unravel_index(abs(theta-W).argmax(),W.shape),'ordinary',np.max(abs(R.sum(0)-np.stack([coord(o) for o in T[:size(D)]]))))
            assert diff<1.e-10
