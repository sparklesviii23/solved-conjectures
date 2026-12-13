from star import *
from hunt import pack,polar,minimize
from family import shape
from concurrent.futures import ProcessPoolExecutor
import time,os
def store(a,U):return np.r_[np.arcsin(np.sqrt(a)),pack(U)]
def value(y,M=0,lo=None,cap=None,view=False,pen=0.,heavy=False):
    a=np.sin(y[0])**2;d=np.cos(y[0])
    U,bw=polar(y[1:])
    W=U*np.array([d,1.,1.])
    weights=np.linalg.norm(W,axis=1)**2
    if weights.min()<1.e-12:raise ArithmeticError()
    r=np.vstack([I[0],W/np.sqrt(weights[:,None])])
    cfg=dict(Max=M,lo=lo,cap=cap)
    if view:return r,np.r_[a,weights],game(r,**cfg,output=True)
    val,g,A,Y=game(r,grad=True,**cfg)
    b=g[1:]/np.sqrt(weights[:,None]);da=0.
    if pen:
        low=np.minimum(weights-.1296,0)
        high=np.maximum(weights-(a if heavy else .9951),0)
        h=min(0.,a-.1296)
        k=max(0.,a-.9951)
        val-=pen*(low@low+high@high+h*h+k*k)
        b-=4*pen*W*(low+high)[:,None]
        da-=2*pen*(h+k-(high.sum()if heavy else 0))
    dd=np.vdot(b[:,0],U[:,0]).real
    return -val,-np.r_[np.sin(y[0])*(2*d*da-dd),pack(bw(b*np.array([d,1.,1.])))]
def start(n,m,seed):
    rng=np.random.default_rng(seed)
    if m in [0,1,2]:
        a,u=[(.613,.4612),(.45,.525),(.24,.573)][m]
        V,p=shape(a,u,n-3)
        B=V[1:]*np.sqrt(p[1:])[:,None]
        B[:,0]/=np.sqrt(1-a)
        if seed%2:B=B[:,[0,2,1]]
        return store(a,B)+rng.normal(size=6*n-5)*.003
    return store(rng.uniform(.15,.96),rng.normal(size=(n-1,3))+1j*rng.normal(size=(n-1,3)))
def one(task):
    n,r,seed,tag,M,lo,cap,pen,heavy,steps=task
    y=start(n,r,seed)
    t0=time.perf_counter()
    kw=dict(M=M,lo=lo,cap=cap,pen=pen,heavy=heavy)
    def f(z):return value(z,**kw)
    R=minimize(f,y,jac=True,method="L-BFGS-B",options={"maxiter":steps,"ftol":2.e-10,"maxls":12,"gtol":5.e-7})
    V,p,t=value(R.x,view=True,**kw)
    z=np.array(t.x)
    np.savez("data/%s_%d_%03d.npz"%(tag,n,r),V=V,p=p,z=z,x=R.x)
    return tag,n,r,R.nit,round(float(z[-1]),9),round(-R.fun,9),round(float(p[0]),6),round(float(p.min()),6),round(float(z[0]),6),round(float(z[3]),6),round(max(t.r_prim,t.r_dual),10),str(t.status),round(time.perf_counter()-t0,3)
def audit():
    g=np.random.default_rng(42)
    for M,cap,lo in [(0,None,None),(1,None,None),(None,.6,.6)]:
        kw=dict(M=M,cap=cap,lo=lo,pen=2.)
        z=start(6,5,129)
        f,h=value(z,**kw)
        for i in range(2):
            v=g.normal(size=z.shape);v/=np.linalg.norm(v)
            a=h@v
            vals=[(value(z+v*e,**kw)[0]-value(z-v*e,**kw)[0])/(2*e)for e in [.001,.0004,.0002]]
            print("gradient",M,cap,a,vals,flush=True)
def main():
    os.makedirs("data",exist_ok=True)
    audit()
    jobs=[]
    for r in range(10):
        for tag,M,lo,cap in [('trace',0,None,None),('eig',1.,None,None),('bias',None,.50,.50),('bias8',None,.8,.8)]:
            jobs.append((6,r,r+882,tag,M,lo,cap,2.,False,60))
    with ProcessPoolExecutor(max_workers=3)as ex:
        for x in ex.map(one,jobs):print(*x,flush=True)
if __name__=="__main__":main()
