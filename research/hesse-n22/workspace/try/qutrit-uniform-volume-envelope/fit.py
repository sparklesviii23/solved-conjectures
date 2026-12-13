from cloud import *
from scipy.optimize import linprog
def profiles(n,level):
    yield from np.eye(n)
    if level:
        for i in range(n):
            for j in range(i):
                for v in [-1,1]:
                    for w in ([1] if level==1 else [1,.25,4]):
                        yield np.eye(n)[i]+w*v*np.eye(n)[j]
def kernels(G,J,n,level):
    X=G[:,:3];D=G[:,3,None];h=X.sum(axis=1,keepdims=True)
    Y=np.roll(X,1,axis=1);Z=np.roll(X,2,axis=1)
    t=(D+h-1)/2-Y*Z
    u=(1-Y)*(1-Z)-D;N=Y*Z
    K=[np.ones_like(t),t,u-D,2*t*t-N*u,t*(u-2*D),u*u-4*u*D+D*D]
    for k,H in enumerate(K):
        L=[]
        if k==0:L.append(J-1/9)
        elif k>=3:L.append(X*0+1)
        for j in range(1,n+1):L.append(((X-.25)*2)**j*((1-J) if k==0 else 1))
        M=np.array(list(profiles(len(L),level)))
        U=np.einsum('nk,kta->nta',M,L)
        yield np.mean(H[None]*np.roll(U,1,axis=2)*np.roll(U,2,axis=2),axis=2).T
def features(G,J,h=3,n=2,level=1):
    X=G[:,:3];D=G[:,3];S=X.sum(axis=1);chi=J.mean(axis=1)
    R=X-.25
    F=[S-1,D-2/9]
    for j in range(1,h+1):
        F.extend([np.sum((2*R)**j*(D[:,None]-(1-X)/3),axis=1),np.sum((2*R)**j*(S[:,None]-X-2/3),axis=1)])
    F.append(chi*(S-5/3))
    F.append((J*(D[:,None]-(1-X)/3)).sum(axis=1))
    # Last expression vanishes identically.
    F.pop()
    free=len(F)
    F.extend([np.mean(X*X,axis=1)-1/6,chi-1/9,D*(D-.375)])
    F.extend([np.mean((1-J)*R*R,axis=1)])
    return np.column_stack([np.column_stack(F),*list(kernels(G,J,n,level))]),free
def equalities(args):
    def f(row,flags,delta=None):
        x=np.array(row,complex)
        if delta is not None:x+=1.e-15j*np.array(delta)
        k=features(x[None],np.array(flags)[None],*args)[0][0]
        if delta is None:return k.real
        return k.imag*1.e15
    J=(0,0,0);H=(.25,.25,.25,.375);A=(.25,.25,1.,0.);B=(0,0,1)
    return np.vstack([f(H,J),f(H,J,[0,0,0,1]),f(H,J,[1,0,0,0]),f([.25,.25,.25,0],J),f(A,B),f(A,B,[1,1,0,0]),f([1,1,1,0],[1,1,1])]),np.array([0,D0*a,-D0*m,0,0,0,0])
def dataset(src,args):
    d=np.load(src+'.npz');G=d['G'];V=d['val']
    x=np.linspace(0,1,121)
    J=np.zeros_like(G[:,:3])
    G=np.vstack([G,np.column_stack([x,x,np.ones_like(x),np.zeros_like(x)])])
    J=np.vstack([J,np.tile([0,0,1],(len(x),1))])
    V=np.r_[V,np.zeros(len(x))]
    L,free=features(G,J,*args)
    B,y=equalities(args)
    return G,J,L,V,B,y,free
def fit(src,dst,h,n,level,margin=0,cap=100):
    args=(h,n,level)
    G,J,L,V,B,y,free=dataset(src,args)
    q=L.shape[1];t=time.perf_counter()
    c=np.zeros(q);c[free]=1;c[free+3]=1
    E=((G[:,:3]-.25)**2*(1-J)).sum(axis=1)
    V=V-margin*E
    sol=linprog(-c,A_ub=L,b_ub=V,A_eq=B,b_eq=y,bounds=[(-cap,cap)]*free+[(0,cap)]*(q-free),method='highs-ipm',options={'primal_feasibility_tolerance':1.e-9,'dual_feasibility_tolerance':1.e-10})
    print(src,dst,G.shape,q,sol.success,sol.message,'time',time.perf_counter()-t,flush=True)
    if not sol.success:return
    print('gain',-sol.fun,'coeff',np.round(sol.x[:free+4],6),'max',abs(sol.x).max())
    w=-sol.ineqlin.marginals
    for j in np.argsort(w)[::-1][:6]:print(j,round(w[j],6),G[j].round(6),J[j],V[j])
    np.savez(dst+'.npz',coef=sol.x,G=G,J=J,w=w,args=args,free=free)
if __name__=="__main__":fit(*sys.argv[1:3],*map(int,sys.argv[3:6]),*map(float,sys.argv[6:]))
