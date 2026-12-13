"""Invariant quadratic conditional features and Gram kernels for a pure anchor."""
from pair import *
from scipy.optimize import linprog
D9=np.eye(9)
def bil(a,b):
    return (np.outer(a,b)+np.outer(b,a)).real*.5
def intra(row,n):
    _,_,e,w=frame(*row)
    F=[]
    for i in range(2):
        j=1-i;x,y=row[i],row[j]
        r=np.vdot(w[i],w[j]);f=np.vdot(e[i],w[j])
        p=1+4*i
        c=D9[p+2]+1j*D9[p+3]
        a=np.sqrt(y*(1-y));m=(1-y)*(abs(r)**2-.5)
        t,aa,bb=D9[0],D9[p],D9[p+1]
        Q=np.array([bil(t,t),bil(t,aa),bil(t,bb),bil(aa,aa),bil(aa,bb),bil(bb,bb),bil(c,c.conj())])
        T=(Q[:,None]*np.array([y-1/3,a*r.real,m])[None,:,None,None]).reshape(-1,9,9)
        U=np.stack([bil(c*f*a,h) for h in [t,aa,bb]]+[bil(c*f*(1-y)*r.conjugate(),h) for h in [t,aa,bb]])
        F.append(np.einsum('a,bjk->abjk',basis(x,n),np.vstack([T,U])).reshape(-1,9,9))
    return sum(F)
def profiles(n,L):
    yield from np.eye(n)
    if L>0:
        for i in range(n):
            for j in range(i):
                for a in [-1,1]:yield np.eye(n)[i]+a*np.eye(n)[j]
def kernels(row,hn=4,degree=2,mixed=0):
    _,_,e,w=frame(*row)
    x,y,r,b=row
    scores=[]
    def mat(i):
        p=1+4*i
        k=np.stack([D9[0],D9[p],D9[p+1]])
        c=D9[p+2]-1j*D9[p+3]
        W=w[i,1:];E=e[i,1:]
        angle=c[:,None]*E
        pt=np.outer(W,W.conj())-.5*np.eye(2)
        b=np.einsum('ab,c->abc',angle,W.conj())
        V=np.concatenate([np.einsum('ia,j->iaj',k,W),angle[None]],axis=0)
        B=np.concatenate([np.einsum('ia,jk->iajk',k,pt),(b+b.conj().transpose(0,2,1))[None]],axis=0)
        S=np.concatenate([np.einsum('ia,j,k->iajk',k,W,W),(np.einsum('ab,c->abc',angle,W)+np.einsum('ac,b->abc',angle,W))[None]],axis=0)
        return k,V,B.reshape(4,9,4),S.reshape(4,9,4)
    A,B=mat(0),mat(1)
    f,g=basis(x,degree),basis(y,degree)
    def mix(U,V,lev):
        P=np.array(list(profiles(len(U),lev)))
        U=np.einsum('ti,iac->tac',P,U);V=np.einsum('ti,iac->tac',P,V)
        T=np.einsum('tac,tbc->tab',U.conj(),V).real
        return (T+T.transpose(0,2,1))/2
    for i in [1,2,3]:
        H=np.einsum('t,iac->tiac',f,A[i]).reshape(-1,9,A[i].shape[-1])
        K=np.einsum('t,iac->tiac',g,B[i]).reshape(-1,9,B[i].shape[-1])
        scores.extend(mix(H,K,1))
    G=mix(A[0][:,:,None],B[0][:,:,None],mixed)
    for k in range(3,hn+1):
        for j in range(k//2+1):
            t=poly(r+1j*b,k-j,j)
            scores.extend(G*t)
    return -np.array(scores)
def profile(row,n=3,hn=5,deg=1,mixed=0):
    out=intra(row,n)
    P=kernels(row,hn,deg,mixed)
    return np.concatenate([out,P])
def fit(G,free):
    p=G.shape[1]
    result=linprog(np.r_[np.zeros(p),-1.],A_ub=np.c_[-G,np.ones(len(G))],b_ub=np.zeros(len(G)),bounds=[(-1.,1.)]*free+[(0.,1.)]*(p-free)+[(None,None)],method='highs-ipm',options={'primal_feasibility_tolerance':1.e-9,'dual_feasibility_tolerance':1.e-9})
    if not result.success:raise ArithmeticError(result.message)
    return result.x[:-1],-result.fun,-result.ineqlin.marginals
def data(G,costs):
    return np.einsum('iab,ta,tb->ti',G,costs,costs)
def step(x,y,M):
    a=x@M@x
    b=x@M@y-a
    c=y@M@y
    if b<0 and c>a+b:
        t=-b/(c-a-2*b)
        return t*y+(1-t)*x
    return y if c<a else x
def oracle(S,X,M,stop,steps=6):
    vals=np.einsum("ij,ti,tj->t",M,X,X)
    x=X[vals.argmin()]
    a=x@M@x
    for it in range(steps):
        g=M@x
        t=np.linalg.norm(g)
        if t<1.e-10:break
        y=S.extreme(g/t)
        if y is None:break
        z=step(x,y,M)
        b=z@M@z
        if b<a-2.e-8:x,a=z,b
        else:break
        if b<stop:break
    return x,a
if __name__=="__main__":
    row=(.357,.312,-.12,.33)
    print(profile(row).shape)
