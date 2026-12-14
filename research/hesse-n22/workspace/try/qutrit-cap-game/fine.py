"""Numerical obstruction search for one triple controlling three normalized costs."""
from adversary import *
from scipy.special import logsumexp
def value(z,tau=1.e-3,tol=2.e-8,ret=False):
    r,u,A,s,back=parameters(z,0.)
    J=triples(len(u))
    vals=[];grad=[];op=instance(True,tol)
    for T in J:
        a,w,R=op.eval(A[T])
        vals.append(a);grad.append(w[:,None,None]*R)
    vals=np.asarray(vals)
    if ret:return vals.min(),(r,u,A,J,vals)
    lt=logsumexp(-vals/tau)
    p=np.exp(-vals/tau-lt)
    G=np.zeros_like(A)
    np.add.at(G,J.ravel(),(np.array(grad)*p[:,None,None,None]).reshape(-1,3,3))
    g=back(G,np.zeros_like(r),np.zeros_like(u),np.zeros_like(u))
    return 100*(tau*lt+ah),-100*g
def run(job):
    n,name,cost,ep,rd=job
    rng=np.random.default_rng(rd)
    z=seed(n,name,rng,cost,ep)
    best=-1.;hist=[]
    for temp,it in [(4.e-3,35),(.0007,40),(.0001,45),(.00001,50),(.00003,120),(6.e-6,120),(1.e-6,150),(2.e-7,200)]:
        sol=minimize(lambda x:value(x,temp),z,method='L-BFGS-B',jac=True,options={'maxiter':it,'ftol':1.e-10,'gtol':1.e-7,'maxcor':25})
        z=sol.x
        a,other=value(z,ret=True,tol=1.e-9)
        hist.append(round(a-ah,8))
        if a>best:best=a;data=other
        if temp<=.0007 and a-ah<-.008:break
    r,u,A,J,vals=data
    if True:
        np.savez('candidate%d.npz'%rd,r=r,u=u,A=A,J=J,vals=vals)
    return (rd,n,name,cost,ep,round(best-ah,8),hist,np.round(u,4).tolist(),np.round(np.linalg.eigvalsh(A)[:,1],4).tolist())
def scan():
    op=instance(True,1.e-9);D=[]
    for folder in ('floors','first','random'):
        for f in sorted(Path('../qutrit-d2-biased-master',folder).glob('*.npz')):
            T=np.load(f);A=T['A']
            T0=triples(len(A))
            ans=np.asarray([op.eval(A[j])[0] for j in T0])
            D.append((ans.min()-ah,folder,f.stem))
    print(len(D),'trials',sum(s[0]>1.e-7 for s in D),'positive minima, top 5',sorted(D,reverse=True)[:5])
if __name__=='__main__':
    if len(sys.argv)==1:scan();sys.exit()
    jobs=[]
    for n,name in [(5,'tetra'),(5,'rand'),(6,'tt'),(6,'rand'),(7,'tt'),(7,'rand'),(8,'tt'),(8,'rand'),(9,'hesse'),(9,'rand')]:
        for cost in ['normal','polar','tilt','iso']:
            jobs.append((n,name,cost,.03 if name!='rand' else 0.,7100+len(jobs)))
    jobs=[j for j in jobs if j[4] in [7122,7129,7130,7131,7132,7133,7134,7135,7136,7137,7138,7139,7107,7118]]
    np.set_printoptions(legacy="1.25")
    with ProcessPoolExecutor(max_workers=int(sys.argv[1])) as pool:
        for out in pool.map(run,jobs):print(*out,flush=True)
