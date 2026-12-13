from uniform import *
from hunt import minimize,polar,pack
def calc(y,n,e=2,gain=0,low=.1295,pen=1.):
    X,back=polar(y[:6*n]);u=norm(X)**2
    r=X/np.sqrt(u[:,None]);J=triples(n)
    p=probs(r,u,e)
    t=y[6*n:].reshape(-1,3)
    h=(t*t).sum(axis=1)
    w=t*t/h[:,None]
    V=r[J]
    L,d,R=np.linalg.svd(w[:,:,None]*V)
    m=d.sum(axis=1)
    Z=L@R
    g=np.einsum('tij,tij->ti',Z.conj(),V).real
    grad=(6*p*m/h)[:,None]*t*(g-m[:,None])
    v=1-1.5*(1-p@(m*m))
    P=1.5*p*(m*m-p@(m*m))
    use=p>1.e-14
    G=3*(p*m)[:,None,None]*w[:,:,None]*Z
    G[use]+=2*e*P[use,None,None]*star(np.linalg.inv(V[use]))
    Y=np.zeros_like(X);np.add.at(Y,J.ravel(),G.reshape(-1,3))
    H=np.bincount(J.ravel(),weights=P.repeat(3),minlength=n)
    if gain:
        B=r@r.conj().T
        p0=u/3;K=abs(B)**4
        nu=p0@K@p0-1/6
        v-=gain*nu
        H-=gain*(2*p0*(K@p0))
        Y-=8*gain*((abs(B)**2*B*np.outer(p0,p0))@r)
    Y+=r*(2*H-np.einsum('ij,ij->i',r.conj(),Y).real)[:,None]
    Y/=np.sqrt(u[:,None])
    gap=np.minimum(u-low,0)
    Y+=4*pen*gap[:,None]*X
    return v+pen*gap@gap,np.r_[pack(back(Y)),grad.ravel()]
def check():
    rng=np.random.default_rng(216)
    n=6
    y=rng.normal(size=6*n+3*len(triples(n)))
    for e in [1.5,2,3]:
        v,g=calc(y,n,e,.5)
        for t in range(3):
            h=rng.normal(size=len(y))
            eps=1.e-6
            b=(calc(y+eps*h,n,e,.5)[0]-calc(y-eps*h,n,e,.5)[0])/(2*eps)
            print(e,g@h,b)
            assert abs(g@h-b)<1.e-6
def run(tag,n,e,gain,count,seed,it=300):
    start=time.perf_counter();best=100.;rng=np.random.default_rng(seed)
    for k in range(count):
        r=rng.normal(size=(2,n,3))
        if k%4==1:r[1]=0.
        y=np.r_[r.ravel(),rng.uniform(.8,1.2,3*len(triples(n)))]
        res=minimize(calc,y,args=(n,e,gain),jac=True,method='L-BFGS-B',options=dict(ftol=5.e-13,gtol=1.e-8,maxiter=it,maxls=15))
        X,back=polar(res.x[:6*n]);u=norm(X)**2;r=X/np.sqrt(u[:,None])
        nu=u@(abs(r@r.conj().T)**4)@u/9-1/6
        v=calc(res.x,n,e,0,0)[0]
        if res.fun<best:
            best=res.fun
            va,a=assess(r,u,e)
            print('record',k,'direct',va,'gap',va-(1+4*np.cos(np.pi/9))/6-gain*nu,flush=True)
            np.savez(tag+'.npz',r=r,u=u,nu=nu,a=a,v=va,y=res.x,e=e,gain=gain)
        print(k,res.nit,round(res.fun,9),round(v,9),round(nu,8),u.round(4),round(time.perf_counter()-start,2),flush=True)
    print("best",tag,best,flush=True)
if __name__=="__main__":
    if len(sys.argv)==1:check()
    else:run(sys.argv[1],int(sys.argv[2]),*map(float,sys.argv[3:5]),*map(int,sys.argv[5:]))
