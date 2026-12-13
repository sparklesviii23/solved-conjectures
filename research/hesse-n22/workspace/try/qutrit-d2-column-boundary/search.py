from adversary import *
from family import planes
from scipy.optimize import brentq,minimize_scalar
def runjob(job):
    rd,n,name,d,k,it=job
    rng=np.random.default_rng(rd)
    if name.startswith('planes'):
        a=.25 if name=='planes'else rng.uniform(.21,.32)
        r,u,A=planes(3,3,a,a,0.,0.,.5)
        while len(r)<n:
            r=np.vstack([r,r[-1]])
            A=np.concatenate([A,A[-1:]])
            u=np.r_[u[:-1],u[-1]/2,u[-1]/2]
        eps=.01 if name=='planes'else .045
        Z=r*np.sqrt(u[:,None])+eps*randc(rng,r.shape)
        L=A+eps*randc(rng,A.shape)
        z=np.r_[pack(Z),pack(L),np.zeros(n)]
    else:
        z=seed(n,name,rng,'normal' if name=='rand'else 'tilt',.012)
    args=('M',k,d,0,False)
    res=minimize(val,z,args=args,method='L-BFGS-B',jac=True,options=dict(ftol=5.e-13,gtol=5.e-6,maxiter=it,maxls=15,maxcor=18))
    f,r,u,A,s,T=val(res.x,*args,tol=2.e-10,ret=True)
    summ=summary(A,T)
    return (rd,n,name,d,k,f,summ[2],summ[-1],res.nit,res.nfev,res.status),dict(r=r,u=u,A=A,s=s,z=res.x,f=f,power=k,delta=d)
def suite(d,k):
    for n,name in [(7,'planes'),(8,'planes2'),(9,'planes2'),(9,'hesse'),(9,'phase0.34907'),(6,'rand'),(7,'rand'),(8,'rand'),(9,'rand')]:
        yield n,name,d,k
def test(tag,ncore,rounds):
    start=time.perf_counter()
    dst=Path(tag);dst.mkdir(exist_ok=True)
    jobs=list(x for d in [.38,.4,.45]for k in [2.,1.5,2.5]for x in suite(d,k))
    with (dst/'report.csv').open('w',buffering=1)as fp,ProcessPoolExecutor(ncore)as ex:
        fp.write('id,n,seed,delta,power,final,second,relax_max,nit,nfev,status\n')
        proc={ex.submit(runjob,(10000+j,*x,rounds)):x for j,x in enumerate(jobs)}
        for z in as_completed(proc):
            try:row,d=z.result()
            except Exception as e:
                print('error',proc[z],repr(e),flush=True);continue
            fp.write(','.join(map(str,row))+'\n')
            print(*[round(float(x),9)if isinstance(x,(float,np.floating))else x for x in row],round(time.perf_counter()-start,1),flush=True)
            np.savez_compressed(dst/(str(row[0])+'.npz'),**d)
def crossing(k):
    from family import fixed
    def best(d):
        o=minimize_scalar(lambda a:-fixed(3,3,a,a,d,d,.5,k,tol=2.e-10),bounds=(.16,1/3-1.e-5),method="bounded",options={'xatol':3.e-7})
        return -o.fun,o.x
    d=brentq(lambda d:best(d)[0],.30,.45,xtol=1.e-7)
    f,x=best(d)
    print('symmetric crossing',k,d,x,f,flush=True)
    fixed(3,3,x,x,d,d,.5,k,True)
if __name__=="__main__":
    if len(sys.argv)==1:
        for p in [1.5,2.,2.5]:crossing(p)
    else:test(sys.argv[1],int(sys.argv[2]),int(sys.argv[3]))
