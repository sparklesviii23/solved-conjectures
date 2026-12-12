"""Small cutting-plane fit with conditional zonal kernels."""
from moment import *
from scipy.special import comb as binom
import cvxpy as cp
def harmonic(P,n=3,lmax=4):
    X=P[:,:3];D=P[:,3];K=P[:,4]
    Y=np.roll(X,1,1);Z=np.roll(X,2,1)
    I=(X==1.)*(K[:,None]>0);I[K==1/3]=[False,False,True];J=np.roll(I,1,1);L=np.roll(I,2,1)
    R=((D+X.sum(axis=1)-1)/2)[:,None]
    F=(1-Y)*(1-Z)
    H=F-D[:,None]
    T=R-Y*Z
    # normalized phase power (sqrt(yz) L)^l and zonal factor
    powers=[np.ones_like(T),T]
    for j in range(2,lmax+1):powers.append(2*T*powers[-1]-Y*Z*H*powers[-2])
    for m in range(lmax+1):
        for k in range(min(m,lmax-m)+1):
            if str(m)+str(k) in os.getenv("OMIT","").split(","):continue
            d=m-k
            U=powers[d]*sum(binom(k,p)*binom(k+d,p)*H**(k-p)*(-D[:,None])**p for p in range(k+1))
            if m==0:
                def phi(y,i):
                    return [i-1/9]+[(y-.25)**(j+1)*(y-1) for j in range(n)]
            elif (m,k) in [(1,0),(1,1)]:
                def phi(y,i):return [(y-.25)**(j+1) for j in range(n)]
            else:
                vanish=d%2==1 or (m,k) in [(2,0),(2,2)]
                def phi(y,i):return [(y-.25)**j for j in range(0 if vanish else 1,n+1)]
            a,b=phi(Y,J),phi(Z,L)
            out=np.column_stack([sigma(U*f*g) for f in a for g in b])
            p=len(a)
            out=out.reshape(-1,p,p)
            yield (m,k),(out+out.transpose(0,2,1))*.5
def enrich(P):
    x=np.array([0.,.03,.05,.1,.15,.2,.24,.25,.3,.31,.4,.43,cut,.5,.75,.9,1.])
    X=np.stack(np.meshgrid(x,x,x),axis=-1).reshape(-1,3)
    X=X[(X[:,0]<=X[:,1])&(X[:,1]<=X[:,2])]
    S=X.sum(axis=1);b=2*np.sqrt(X.prod(axis=1))
    lo=np.maximum(0,1-S-b);hi=1-S+b
    ok=(X.max(axis=1)>=cut-1e-10)
    r=grid(72,q)
    def good(D):
        return (np.column_stack((np.ones(len(X)),np.sqrt(np.maximum(0,D)),X))@r).max(axis=1)>0
    z=good(hi);mask=good(lo)
    A=lo.copy();B=hi.copy()
    for _ in range(20):
        M=(A+B)*.5
        a=good(M);A[a]=M[a];B[~a]=M[~a]
    lt=[P]
    for DD,flag in [(lo,mask),(hi,z|ok),(A,mask)]:
        msk=(hi>=lo)&flag
        lt.append(np.column_stack((X[msk],DD[msk],np.zeros(msk.sum()))))
    return np.vstack(lt)
def eqrows():
    h=1.e-5
    C=np.array([[.25,.25,.25,.375,0],[.25,.25,.25,0,0],[.25,.25,1,0,1/3],[1,1,1,0,1.]])
    return np.vstack([C,C[0]+[0,0,0,h,0],C[0]-[0,0,0,h,0],C[0]+[h,0,0,0,0],C[0]-[h,0,0,0,0],C[2]+[h,h,0,0,0],C[2]-[h,h,0,0,0]])
def fit2(P,d=3,n=2,lmax=4,mine=.0,maxe=1/6,limit=25,cap=1000,whole=True):
    points=np.vstack((eqrows(),P))
    B,f=basis(points[:,:3],points[:,3],points[:,4],mine,maxe,d,1)
    h=1e-5
    BB=[B];var=[];C=[];pr=[];cur=B.shape[1];sh=[]
    z=cp.Variable(cur)
    var.append(z);C+=[cp.abs(z)<=cap,z[f+1:]>=0];pr.append(cp.norm1(z))
    for mk,H in harmonic(points,n,lmax):
        p=H.shape[1]
        A=cp.Variable((p,p),symmetric=True);var.append(cp.vec(A,order='C'))
        BB.append(H.reshape(-1,p*p))
        C+=[A>>0,cp.trace(A)<=cap]
        pr.append(cp.trace(A));sh.append((*mk,p))
    if not whole:
        z1=cp.Variable(2,nonneg=True)
        var.append(z1);BB.append(np.column_stack((B[:,f]-mine,maxe-B[:,f])))
        C+=[z1<=cap]
    M=np.column_stack(BB);u=cp.hstack(var)
    A=M[:10];J=M[10:]
    if whole:
        dx=(A[6]-A[7])/(2*h)
        dD=(A[4]-A[5])/(2*h)
        dr=(A[8]-A[9])/(2*h)
        # equality at independent, singular, double and triple
        C+=[A[:4]@u==0,dD@u==1,dx@u==-t/(2*T),dr@u==0]
    else:
        C+=[A@u<=0]
    if os.getenv("MARGIN"):
        # force a strict quadratic slack for nonspecial configurations
        e=((P[:,:3]-.25)**2).sum(axis=1)
        e[P[:,4]==1/3]=(P[P[:,4]==1/3,0]-.25)**2;e[P[:,4]==1]=0
        mu=cp.Variable()
        C+=[z[f]>=float(os.getenv('MINNU',0.001))]
        goal=cp.Maximize(mu-1e-7*sum(pr))
    else:
        goal=cp.Maximize(z[f]-1e-7*sum(pr))
    rng=np.random.default_rng(42)
    sel=np.r_[rng.choice(len(P),120,replace=False),np.arange(len(P)-200,len(P))]
    for it in range(limit):
        v=cp.Problem(goal,C+[J[sel]@u+(mu*e[sel] if os.getenv('MARGIN') else 0)<=0])
        v.solve(solver='CLARABEL',tol_gap_abs=1e-8,tol_feas=1e-9,tol_gap_rel=1.e-8)
        x=u.value
        if x is None:print(v.status);break
        violation=J@x+(mu.value*e if os.getenv('MARGIN') else 0)
        ii=np.argsort(violation)[::-1]
        print(it,len(sel),round(v.value,7),round(violation.max(),8),np.round(P[ii[0]],6),flush=True)
        if violation.max()<1e-7:break
        choices=ii[violation[ii]>1e-8]
        if len(choices)>100:
            choices=np.r_[choices[:50],rng.choice(choices,80,replace=False)]
        sel=np.unique(np.r_[sel,choices])
    print('coefficients',np.round(z.value,6),flush=True)
    name=os.getenv('SAVE','zone')
    np.savez(name,sel=sel,P=P[sel],z=z.value,x=u.value,sh=sh,d=d,n=n,lmax=lmax,mine=mine,maxe=maxe,whole=whole)
    return z.value
if __name__=='__main__':
    import sys
    P=enrich(sample(420));print(P.shape,flush=True)
    fit2(P,*map(int,sys.argv[1:4]),*map(float,sys.argv[4:6]),whole=bool(int(os.getenv('WHOLE',1))))
