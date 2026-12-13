from features import *
from psd import vector,standard,conv,fit,cuts,shrink
from learn import oracle as search,game_init,shapecloud
def signed(Pi,A,J,t,degree):
    s=tr(A);Q=I-Pi;B=2*A-col(s)*Q
    def side(h):
        Y=shift(Pi,h);T=shift(B,h);sj=shift(s,h)
        Dk=shift(Pi,-h)-I/3;R=shift(J,-h)
        x=ct(Pi,Y)
        f=ct(Pi,Dk);g=ct(Y,Dk);w=ct(Pi@Y,Dk)
        b=ct(B,Y)
        H=[t*u*k for u in [t,s,b]for k in [f,g,w]]
        H.extend(t*ct(U,Dk)for U in [B,B@Y,B@Y@Pi])
        H.extend((shift(s,-h)-t)*k for k in [s,b,t])
        for j in range(degree):
            v=np.polynomial.chebyshev.chebval(2*x-1,[0.]*j+[1])
            for z in H:yield (v*z).mean(axis=1)
        for z in H:yield (R*z).mean(axis=1)
    return np.stack([(f+g)/2 for f,g in zip(side(1),side(-1))],axis=1)
def blocks(Pi,A,J,t,N,extra):
    Q=I-Pi;s=tr(A);B=2*A-col(s)*Q
    def side(h):
        Y=shift(Pi,h);T=shift(B,h);sj=shift(s,h)
        R=shift(J,-h);x=ct(Pi,Y)
        v=Q@Y@Pi;W=Q@T@Pi
        D=Q@Y@Q-col((1-x)*.5)*Q
        U=Q@T@Q+col(ct(Pi,T)*.5)*Q
        a=[s,sj,t,ct(B,Y),ct(T,Pi)]
        S=a+[(2*x-1)*q for q in a[:3]]
        if extra:S+=[(2*x-1)**2*q for q in a[:3]]
        S=[col(q)for q in S]
        V=[col(q)*v for q in a]+[B@v,W,col((2*x-1)*t)*v]
        H=[col(q)*D for q in a]+[B,U,col((2*x-1)*t)*D]
        Y=[R*0+t,R*0+s]
        return R,[S,V,H],[[col(z)for z in Y],[],[B]]
    h,U,W=side(1);k,V,G=side(-1)
    def gram(L,M,w):
        r=np.stack(L,axis=2);v=np.stack(M,axis=2)
        H=np.einsum("ti,tijab,tikab->tjk",w,r.conj(),v).real
        return (H+H.transpose(0,2,1))/6
    f=1-J*0
    for X,Y,Z,T in zip(U,V,W,G):
        yield gram([col(h)*a for a in Z]+[col(1-h)*a for a in X],[col(k)*a for a in T]+[col(1-k)*a for a in Y],-f)
        yield gram(X,Y,(1-h)*(1-k)*(1/(N-1)-J))
    h0=(.168 if N==6 else 1/N)
    yield gram([col(s),col(t)],[col(s),col(t)],h0-J)
    yield gram([B],[B],h0-J)
    if N==6:
        yield (((J-.55/3)*shift(s,1)*t).mean(1))[:,None,None]
    if extra:
        # Distinct pair nuisance screens lifted by the identity of the third draw.
        # Linear eigenvalue and overlap bounds hold after averaging over k.
        x=ct(Pi,shift(Pi,1))
        T=[col(q)for q in [s,shift(s,1),t,ct(B,shift(Pi,1)),ct(shift(B,1),Pi)]]
        for x0 in [f,x,1-x]:
            yield gram(T,T,(1-h)*(k+J-(2/3)/(1+np.sqrt(np.maximum(0,x))))*x0)
            if N==6:
                yield gram(T,T,(1-h)*(.1295/3-k)*x0)
                yield gram(T,T,(1-h)*(.3868/3-J-k)*x0)
def measure(Pi,A,J,t,N=6,d=4,h=4,fam=0,allterms=0):
    F,Z=covariants(Pi,A,J,N,d,h,fam,allterms)
    # Omit the old scalar and matrix cardinality terms that are implied
    # by the larger list. Keep the higher angular kernels.
    t=np.broadcast_to(t[:,None],J.shape)
    Y=list(blocks(Pi,A,J,t,N,allterms))
    return np.c_[F,signed(Pi,A,J,t,d)],Z[7:-2]+Y+Z[3:7]
def packed(R,C,opts,k=256):
    chunks=[]
    for i in range(0,len(R),k):
        F,Z=measure(*expand(R[i:i+k],C[i:i+k,:12]),C[i:i+k,12],*opts)
        chunks.append(np.concatenate([F]+vector(Z),axis=1))
    return np.vstack(chunks),F.shape[1],[A.shape[1] for A in Z]
class MeanOracle:
    def __init__(self,Q,eq,v=.79313,N=6):
        M,b,cones=program(Q,eq,v)
        h=0.1295/3 if N==6 else 0
        alpha=(1-v)/3
        ts=np.pad(traces,((0,0),(0,1)));unit=np.eye(23)[-1]
        ids=[0,1,2]if not eq else [0,1]if eq==1 else [0]
        A=linear_plane(Q)
        R=I-Q@adj(Q)
        NN=[]
        for i in ids:
            lo=(2*v/3)*ts[i]-alpha*unit
            for j in ids:
                lo-=h*((1-2*alpha)*ts[i]-alpha*ts[j]-np.r_[ct(A[i],R[j]),0.])
            NN.append(lo)
            NN.append((1-2*alpha)*(unit-h*ts[ids].sum(0))-alpha*(1-h*len(ids))*ts[i])
        M=sp.vstack([sp.hstack([M,np.zeros((M.shape[0],1))]),-sp.csc_matrix(np.stack(NN))],format='csc')
        cones.append(cl.NonnegativeConeT(len(NN)))
        self.s=cl.DefaultSolver(sp.csc_matrix((23,23)),np.zeros(23),M,np.r_[b,np.zeros(len(NN))],cones,settings())
    def extreme(self,y):
        self.s.update(q=np.r_[y[:12],np.zeros(10),y[12]])
        t=self.s.solve()
        if 'Solved' not in str(t.status)or max(t.r_dual,t.r_prim)>1.e-5:return None
        return np.r_[t.x[:12],t.x[-1]]
def audit():
    for n in [6,7,9]:
        for seed in range(341,500):
            X,p,A=frame(n,n+seed)
            if n!=6 or (p.min()>.1295/3 and sum(sorted(p)[:2])>.3868/3 and p@p>.168 and (p*p)@tr(A)<.55*(p@tr(A))/3):break
        else:raise ValueError
        V=X[:,:,None]*X[:,None,:].conj()
        idx=np.array(list(product(range(n),repeat=3)))
        J=(shift(idx,1)==shift(idx,-1)).astype(float)
        free,Z=measure(V[idx],A[idx],J,np.full(len(idx),tr(A)@p),n,5,5,1,1)
        w=p[idx].prod(axis=1)
        err=abs(w@free).max();err2=max(np.linalg.eigvalsh(np.einsum("t,tij->ij",w,M))[-1]for M in Z)
        print(n,"free",free.shape[-1],"blocks",len(Z),"columns",sum(M.shape[1]**2 for M in Z),"mean",err,"largest",err2,"min",p.min())
        assert err<1.e-9 and err2<1.e-9
if __name__=="__main__":audit()
