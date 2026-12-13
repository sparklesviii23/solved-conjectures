"""Tests of S^beta times the trace-normalized three-label loss."""
from adversary import *
def val(z,mode,power,delta,lock=0,even=False,tol=1.e-8,ret=False):
    r,u,A,s,back=parameters(z,delta)
    if even:s=np.ones_like(s)
    f,T=values(r,u,A,s,mode,power,tol,True)
    J,D,raw,V,W,R,S,p=T
    beta=float(mode)
    p=raw*S**beta
    p=p/p.sum()
    f=p@V-ah
    T=(*T[:-1],p)
    if ret:return f,r,u,A,s,T
    G=np.zeros_like(A)
    np.add.at(G,J.ravel(),(R*(p[:,None]*W)[:,:,None,None]).reshape(-1,3,3))
    h=p*(V-p@V)
    du=np.bincount(J.ravel(),weights=h.repeat(3),minlength=len(u))
    dr=np.zeros_like(r)
    np.add.at(dr,J.ravel(),(2*power*h[:,None,None]*star(np.linalg.inv(r[J]))).reshape(-1,3))
    ds=np.zeros_like(s)
    if mode!='M' and not even:
        gain=inn(R,A[J])
        gain=gain-V[:,None]+beta*(V-p@V)[:,None]
        np.add.at(ds,J.ravel(),(p[:,None]*W*gain).ravel())
    d=back(G,dr,du,ds)
    if lock:d[:6*len(u)]=0.
    return -100*f,-100*d
def run(job):
    n,name,cost,eps,mode,power,delta,lock,even,rd,it=job
    rng=np.random.default_rng(rd)
    z=seed(n,name,rng,cost,eps)
    args=(mode,power,delta,lock,even)
    f0=val(z,*args)[0]
    res=minimize(val,z,args=args,method='L-BFGS-B',jac=True,bounds=[(None,None)]*(24*n)+[(-6,6)]*n,
                 options=dict(ftol=1.e-10,gtol=3.e-6,maxiter=it,maxls=12,maxcor=18))
    f,r,u,A,s,T=val(res.x,*args,tol=3.e-10,ret=True)
    summ=summary(A,T)
    return (rd,n,name,cost,eps,mode,power,delta,lock,even,-f0/100,f,summ[2],summ[-1],res.nit,res.nfev,res.status),dict(r=r,u=u,A=A,s=s,z=res.x,f=f,init=-f0/100,power=power,delta=delta,mode=mode,even=even)
def batch(tag,jobs,cores):
    start=time.perf_counter()
    dst=Path(tag);dst.mkdir(exist_ok=True)
    with (dst/'report.csv').open('w',buffering=1)as fp,ProcessPoolExecutor(cores)as ex:
        fp.write('id,n,seed,cost,eps,mode,power,delta,lock,even,init,final,second,relax_max,nit,nfev,status\n')
        proc={ex.submit(run,j):j for j in jobs}
        for z in as_completed(proc):
            try:row,d=z.result()
            except Exception as e:
                print('error',proc[z],repr(e),flush=True)
                continue
            fp.write(','.join(map(str,row))+'\n')
            print(*[round(float(x),9)if isinstance(x,(float,np.floating))else x for x in row],round(time.perf_counter()-start,1),flush=True)
            np.savez_compressed(dst/(str(row[0])+'.npz'),**d)
def choices(full):
    four=[(5,'tetra','stress',.0),(6,'offplane','offplane',0),(6,'tt','stress',.005),(9,'hesse','tilt',.003),(9,'phase0.34907','polar',.01)]
    for beta in full:
        for k in [2.,1.5,2.5]:
            for n,name,cost,eps in four+[(n,'rand','polar',0.)for n in range(4,10)]:
                yield n,name,cost,eps,beta,k,0.,0,False
def checkgrad():
    rng=np.random.default_rng(1160)
    z=seed(6,'rand',rng,'polar')
    for b in [0.,1.,2.,3.]:
        u=rng.normal(size=len(z));u/=np.linalg.norm(u)
        f,g=val(z,b,2.,0.,tol=1.e-10)
        h=3.e-4
        fd=(val(z+h*u,b,2.,0.,tol=1.e-10)[0]-val(z-h*u,b,2.,0.,tol=1.e-10)[0])/(2*h)
        print('beta',b,'analytic',g@u,'difference',fd,'residual',abs(g@u-fd))
        assert abs(g@u-fd)<.002
if __name__=="__main__":
    if len(sys.argv)==1:checkgrad()
    else:
        tag=sys.argv[1]
        jobs=[(*q,j+int(sys.argv[4]),int(sys.argv[3]))for j,q in enumerate(choices(map(float,sys.argv[5:])))]
        batch(tag,jobs,int(sys.argv[2]))
