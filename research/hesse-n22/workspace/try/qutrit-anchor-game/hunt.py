from game import *
from scipy.optimize import minimize
def pack(y):return np.stack([y.real,y.imag]).reshape(-1)
def polar(z):
    x,y=z.reshape(2,-1,3)
    X=x+1j*y
    L,d,R=np.linalg.svd(X,full_matrices=False)
    U=L@R
    def backward(g):
        T=star(U)@g
        Z=R@(T-star(T))@star(R)/(d[:,None]+d[None,:])
        return (g-U@T)@((star(R)/d)@R)+U@star(R)@Z@R
    return U,backward
def value(z,a,pen=0,allslots=False,extra=True,view=False):
    U,bw=polar(z)
    D=np.array([(1-a)**.5,1,1])
    W=U*D
    weights=np.linalg.norm(W,axis=1)**2
    r=np.vstack([I[0],W/np.sqrt(weights[:,None])])
    n=len(r)
    if view:return r,np.r_[a,weights]
    val,g,A,Y=game(r,list(range(n)) if allslots else [0],extra=extra,grad=True)
    b=g[1:]/np.sqrt(weights[:,None])
    gap=np.maximum(weights-a,0)
    val-=pen*(gap@gap)
    b-=4*pen*W*gap[:,None]
    return -val,-pack(bw(b*D))
def audit():
    gen=np.random.default_rng(16)
    z=gen.normal(size=30)
    for a in [.50,.68]:
        f,g=value(z,a,1)
        for H in gen.normal(size=(4,30)):
            def diff(e):return (value(z+e*H,a,1)[0]-value(z-e*H,a,1)[0])/(2*e)
            vals=np.array([diff(e) for e in [1.e-3,3.e-4,1.e-4,3.e-5,1.e-5]])
            print('gradient',a,H@g,'absolute errors',abs(vals-H@g))
            assert abs(np.median(vals)-H@g)<1.e-3
def hunt(a,n,seed,count,its,pen,allslots=False,extra=True,tag='sol'):
    gen=np.random.default_rng(seed)
    top=-999
    for j in range(count):
        z=gen.normal(size=(2,n-1,3))
        if j%5==1:z[1]=0
        opt=minimize(value,z.ravel(),jac=True,method="L-BFGS-B",args=(a,pen,allslots,extra),
                 options=dict(maxiter=its,maxls=15,ftol=1.e-10,gtol=2.e-6))
        r,u=value(opt.x,a,view=True)
        s,J,p,d=game(r,list(range(n)) if allslots else [0],extra=extra)
        print(j,round(-opt.fun,7),round(s[-1],7),opt.nit,opt.nfev,'range',u.round(6),flush=True)
        if -opt.fun>top:
            top=-opt.fun
            np.savez(tag+'.npz',s=s,J=J,r=r,u=u,x=opt.x)
if __name__=="__main__":
    if len(sys.argv)==1:audit()
    else:
        a,n,seed,count,its,pen,K,ex,tag=sys.argv[1:]
        hunt(float(a),int(n),int(seed),int(count),int(its),float(pen),int(K),int(ex),tag)
