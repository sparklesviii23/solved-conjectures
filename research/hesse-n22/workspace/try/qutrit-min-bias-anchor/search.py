from marked import *
from hunt import pack,polar,minimize
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import time,sys
def param(x,a):
    U,bw=polar(x);d=np.array([1.,1.,np.sqrt(1-a)])
    W=U*d
    u=norm(W)**2
    r=np.vstack([I[2],W/np.sqrt(u[:,None])])
    def grad(g):return pack(bw((g[1:]/np.sqrt(u[:,None]))*d))
    return r,np.r_[a,u],grad
def value(x,a,d):
    r,u,b=param(x,a)
    v,g,*_=game(r,[0],d,grad=True)
    return -100*v,-100*b(g)
def job(params):
    n,a,d,seed,it=params
    rng=np.random.default_rng(seed)
    z=rng.normal(size=6*(n-1))
    if seed%3==0:z[3*(n-1):]=0.
    ans=minimize(value,z,args=(a,d),method='L-BFGS-B',jac=True,options={'maxiter':it,'maxls':9,'ftol':3.e-9,'gtol':3.e-5})
    r,u,_=param(ans.x,a)
    v,g,A,Y=game(r,[0],d,grad=True)
    full=game(r,range(n),d,grad=True)[0] if v>1.e-6 else np.nan
    er=np.linalg.norm(r.T@(u[:,None]*r.conj())-I)
    tr=A.trace(axis1=-1,axis2=-2).real
    delta=np.linalg.eigvalsh(A)[:,1]/tr
    return (n,a,d,seed,int(ans.nit),int(ans.status),v,full,er,float(delta.min())),dict(r=r,u=u,A=A,delta=delta,v=v,full=full,seed=seed)
def run(jobs,cores,dst):
    root=Path(dst);root.mkdir(exist_ok=True)
    start=time.perf_counter()
    with ProcessPoolExecutor(cores)as ex,(root/'report.csv').open('w',buffering=1)as fp:
        fp.write('n,a,d,seed,nit,status,value,full,res,floor\n')
        fut=[(j,ex.submit(job,j))for j in jobs]
        for j,q in fut:
            try:row,X=q.result()
            except Exception as e:
                print(j,repr(e),flush=True);continue
            print(*[round(float(z),9)if isinstance(z,(np.floating,float))else z for z in row],round(time.perf_counter()-start,1),flush=True)
            fp.write(','.join(map(str,row))+'\n')
            np.savez_compressed(root/(str(row[3])+'.npz'),**X)
def check():
    rng=np.random.default_rng(313)
    for n,a,d in [(6,.15,.1),(7,.5,.3),(5,.6,.35)]:
        z=rng.normal(size=6*(n-1));x=rng.normal(size=len(z));x/=np.linalg.norm(x)
        f,g=value(z,a,d)
        v=g@x
        h=1.e-3
        fd=(value(z+h*x,a,d)[0]-value(z-h*x,a,d)[0])/(2*h)
        print(n,a,d,f,v,fd,abs(v-fd))
        assert abs(v-fd)<.005
if __name__=="__main__":
    if len(sys.argv)==1:check()
    else:
        t=[(n,a,d)for n,a in [(6,.001),(7,.42),(5,.6),(9,.33),(6,.5),(8,.18),(4,.6),(9,.05)]for d in [.05,.10,.15,.20,.25,.30,.35]]
        run([(*x,5200+i,int(sys.argv[2]))for i,x in enumerate(t)],int(sys.argv[1]),'global')
