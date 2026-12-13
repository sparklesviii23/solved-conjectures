from channels import *
def centered(P0,Q0,wi,wj,wk,N):
    x,w,B,U,J=P0
    y,v,A,W,K=Q0
    delta=wk-(3-wi-wj)/(N-2)
    b=wk*y-(1-wi-wj*x)/(N-2)
    L=v*wk[...,None]+w*wj[...,None]/(N-2)
    M=A*col(wk)+B*col(wj)/(N-2)
    r=dot(w,L).real
    l=np.trace(B@M,axis1=-2,axis2=-1).real
    return [scalar(b),2*col(b)*B,scalar(r),2*col(r)*B,2*scalar(l),4*col(l)*B,sym(outer(w,L)),M,scalar(delta),2*col(delta)*B]
def signed(P0,Q0,ul,ur,N,hn,lev,wt):
    x,w,B,U,J=P0
    y,v,A,W,K=Q0
    c=dot(U,W)
    maskU=(np.sum(abs(U)**2,axis=-1)>.9)
    maskW=(np.sum(abs(W)**2,axis=-1)>.9)
    def ext(T,L,R,f,g):
        d=1/(2*(N-2))
        return -col(f*g)*T-d*(col(f*f)*L+col(g*g)*R)
    def seq(x,u):
        L=[np.ones_like(x),2*x-1,2*(2*x-1)**2-1]
        if wt==0:return L
        if wt==1:return [u*t for t in L]
        return [u*t for t in L]+[L[0]]
    L=seq(x,ul);R=seq(y,ur)
    for a,b in pairs(L,R,lev):
        yield ext(scalar(np.ones_like(a)),E,E,a,b)
        yield ext(sym(outer(w,v)),outer(w,w),outer(v,v),a,b)
        yield ext(anti(sym(outer(w,v))),anti(outer(w,w)),anti(outer(v,v)),a,b)
        yield ext(sym(B@A),B@B,A@A,a,b)
    for k in range(1,hn+1):
        for j in range(k//2+1):
            m=k-2*j
            z=(c**m)*eval_jacobi(j,0,m,2*abs(c)**2-1)
            p=maskU*np.sqrt((1-x)*(x if m else 1))
            q=maskW*np.sqrt((1-y)*(y if m else 1))
            for a,b in pairs(L[:2],R[:2],lev):
                yield ext(scalar(z.real),E,E,a*p,b*q)
            if k<=3:
                for t in ([z,z.conj()] if m else [z]):
                    T=sym(outer(U,W)*col(t));J0=outer(U,U);K0=outer(W,W)
                    for H in ((T,J0,K0),(anti(T),anti(J0),anti(K0))):
                        for a,b in pairs(L[:2],R[:2],lev):
                            yield ext(*H,a*p,b*q)
                if lev:
                    for s in (1.,-1.,2.,-2.):
                        aa=E+s*B;bb=E+s*A
                        yield ext(sym(col(z)*(aa@bb)),aa@aa,bb@bb,L[0]*p,R[0]*q)
def features(R,N=6,n=4,hn=4,lev=1,wt=0):
    if isinstance(R,tuple):
        P0,Q0,C,WN=R
    else:
        P0,Q0,C=variables(R)
        WN=R[:,5:8]
    l=WN;m=np.roll(l,1,1);u=np.roll(l,2,1)
    x=P0[0];y=Q0[0]
    F=centered(P0,Q0,l,m,u,N);G=centered(Q0,P0,l,u,m,N)
    def factors(r,a,b):
        for j in range(n):
            t=np.polynomial.chebyshev.chebval(2*r-1,[0]*j+[1])
            if not wt:
                yield t
            elif wt==1:
                yield t*b
                yield t*a*b
            elif wt==2:
                yield t
                yield t*b
                yield t*a
                yield t*a*b
            elif wt==3:
                for k in range(3):
                    for z in range(3):
                        yield t*(2*a-1)**k*(2*b-1)**z
    U=[]
    for a,b in zip(factors(x,l,m),factors(y,l,u)):
        for f,g in zip(F[:10 if wt else 8],G):
            U.append((col(a)*f+col(b)*g)/2)
    Y=list(signed(P0,Q0,m,u,N,hn,lev,wt))
    H=np.array(U+Y)
    L=np.stack([H[...,0,0].real,H[...,1,1].real,2*H[...,0,1].real,2*H[...,0,1].imag],axis=-1)
    return L.reshape((len(L),len(C),12)).transpose(1,0,2).copy(),len(U)
def check(N=6,n=4,hn=4,lev=1,wt=2):
    for i in range(3):
        q,p=frame(5+i)
        basis=np.array([np.linalg.svd(a.conj()[None,:])[2].conj().T[:,1:] for a in q])
        T=np.array(list(permutations(range(6),3)))
        C=np.zeros_like(T,dtype=float)
        F,free=features((*inputs(q[T],basis[T],T,C),p[T]*3),N,n,hn,lev,wt)
        G=F.reshape(len(T),-1,3,4)
        A=np.zeros((len(q),G.shape[1],4))
        for t,g in zip(T,G):
            for j,u in enumerate(t):A[u]+=g[:,j]/120
        x=np.max(abs(A[:,:free]))
        L,R,U,V=np.moveaxis(A[:,free:],2,0)
        e=.5*(L+R+np.sqrt((L-R)**2+U*U+V*V))
        print(i,x,e.max())
        assert x<1.e-7 and e.max()<1.e-7
if __name__=="__main__":check()
