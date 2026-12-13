"""Joint attacks with perturbed isometries, PSD factors and variable log-prices."""
from oracle import *
from concurrent.futures import ProcessPoolExecutor,as_completed
def unpack(z):return z[:len(z)//2]+1j*z[len(z)//2:]
def tr(A):return A.trace(axis1=-2,axis2=-1).real
def inn(A,B):return np.einsum("...ij,...ji->...",A,B).real
def mv(A,x):return np.einsum('...ij,...j->...i',A,x)
def parameters(z,delta):
    n=len(z)//25
    X,bw=isometry(z[:6*n])
    u=norm(X)**2
    r=X/np.sqrt(u[:,None]);Q=I-P(r)
    L=unpack(z[6*n:24*n]).reshape(n,3,3)
    T=L@star(L);B=Q@T@Q
    t=tr(B)[:,None,None]
    c=1-2*delta
    F=B/t;A=delta*Q+c*F
    s=np.exp(z[24*n:])
    def grad(G,dr,du,dtheta):
        K=G-inn(G,F)[:,None,None]*I
        H=delta*G+c/t*(T@Q@K+K@Q@T)
        g=dr-2*mv(H,r)
        g-=r*np.einsum("ni,ni->n",g,r.conj()).real[:,None]
        g=(g+2*du[:,None]*r)/np.sqrt(u[:,None])
        dL=2*c/t*(Q@K@Q@L)
        return np.r_[pack(bw(g)),pack(dL),dtheta]
    return r,u,A,s,grad
def val(z,mode,power,delta,lock=0,even=False,tol=1.e-8,ret=False):
    r,u,A,s,back=parameters(z,delta)
    if even:s=np.ones_like(s)
    f,T=values(r,u,A,s,mode,power,tol,True)
    J,D,raw,V,W,R,S,p=T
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
        if mode=='E':gain-=p@V
        else:gain-=V[:,None]
        np.add.at(ds,J.ravel(),(p[:,None]*W*gain).ravel())
    d=back(G,dr,du,ds)
    if lock:d[:6*len(u)]=0.
    return -100*f,-100*d
def randc(rng,shape):
    return rng.normal(size=shape)+1j*rng.normal(size=shape)
def seed(n,name,rng,cost='normal',eps=.0):
    if name=='rand' or name=='real':
        Z=randc(rng,(n,3))
        if name=='real':Z=Z.real
        Z=isometry(pack(Z))[0]
        u=norm(Z)**2;r=Z/np.sqrt(u[:,None])
    else:
        _,r,u=next(t for t in frames()if t[0]==name)
        while len(r)<n:
            r=np.vstack([r,r[-1]])
            u=np.r_[u[:-1],u[-1]/2,u[-1]/2]
        assert len(r)==n
    Z=isometry(pack(r*np.sqrt(u[:,None])+eps*randc(rng,r.shape)))[0]
    u=norm(Z)**2;r=Z/np.sqrt(u[:,None])
    Q=I-P(r)
    s=np.zeros(n)
    if cost=='iso':L=Q
    elif cost=='tilt':
        L=Q+.025*randc(rng,Q.shape)
        s=.025*rng.normal(size=n)
    elif cost=='polar':
        L=Q+.15*randc(rng,Q.shape)
        s=.3*rng.normal(size=n)
    elif cost=='stress' or cost=='offplane':
        if cost=='stress':_,A,_,_=stress(r,u,probs(r,u,2))
        else:A=offplane()[2]
        s=np.log(np.maximum(1.e-7,tr(A)));s-=s.mean()
        w,U=np.linalg.eigh(A)
        L=U*np.sqrt(np.maximum(0.,w))[:,None,:]+.0001*randc(rng,Q.shape)
    else:
        L=randc(rng,Q.shape)
        if cost=='pure':L[:,:,1:]*=.0005
        s=rng.normal(size=n)
    L/=np.sqrt(tr(L@star(L)))[:,None,None]/np.sqrt(2.)
    return np.r_[pack(Z),pack(L),s]
def check():
    rng=np.random.default_rng(413)
    for mode in ['M','N','E']:
        for name,c in [('tt','polar'),('rand','normal')]:
            z=seed(6,name,rng,c,.02)
            f,g=val(z,mode,1.9,.13,tol=1.e-10)
            for i in range(3):
                u=np.zeros_like(z);u[[slice(0,36),slice(36,144),slice(144,None)][i]]=1
                u*=rng.normal(size=len(u));u/=np.linalg.norm(u)
                a=g@u
                def diff(h):return (val(z+h*u,mode,1.9,.13,tol=1.e-10)[0]-val(z-h*u,mode,1.9,.13,tol=1.e-10)[0])/(2*h)
                b=diff(2.e-4);d=diff(7.e-5)
                print(mode,name,i,'analytic',round(a,8),'central',round(b,8),round(d,8),'diff',round(min(abs(a-b),abs(a-d)),8),flush=True)
                assert min(abs(a-b),abs(a-d))<2.e-3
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
def suite(preset):
    if preset=='first':
        shapes=[(5,'tetra','stress',.0),(6,'offplane','offplane',0),(6,'tt','stress',.005),(9,'hesse','tilt',.003),(9,'phase0.34907','polar',.01)]
        shapes+=[(n,'rand','polar',0.)for n in range(4,10)]
        for m in ['M','N','E']:
            for n,name,cost,eps in shapes:
                yield (n,name,cost,eps,m,2.,0.,0,False)
    if preset=='floors':
        for d in [0.,.05,.10,.15,.2,.25,.30,.35]:
            for p in (1.5,2.,2.5):
                for n,name,cost,eps in [(5,'tetra','polar',.025),(6,'tt','normal',.005),(9,'hesse','tilt',.012),(6,'offplane','offplane',.002)]:
                    yield (n,name,cost,eps,'M',p,d,0,False)
    if preset=='random':
        for n in range(4,10):
            for m in ['M','N','E']:
                for p in (1.5,2.,2.5):
                    for j,name in enumerate(['rand','real']):
                        yield (n,name,['pure','normal'][j],0.,m,p,0.,0,m=='E' and j==1)
if __name__=="__main__":
    if len(sys.argv)==1:check()
    else:
        tag=sys.argv[1]
        jobs=[(*q,j+int(sys.argv[4]),int(sys.argv[3]))for j,q in enumerate(suite(tag))]
        batch(tag,jobs,int(sys.argv[2]))
