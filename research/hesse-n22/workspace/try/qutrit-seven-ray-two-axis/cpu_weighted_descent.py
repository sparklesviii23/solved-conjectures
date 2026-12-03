"""Nonlinear adversarial search over rotation starts, costs and the conditioning witness's volume weights."""
from cpu_weighted import *
from cpu_multistart import pick,TemporaryDirectory,ProcessPoolExecutor
from cpu_descent import Joint
from scipy.optimize import minimize
from concurrent.futures import as_completed
from time import monotonic

class WeightedJoint(Joint):
    def load(self,x):
        r,f,b=self.geometry(x[:28])
        y=x[28:56].reshape(7,4);w=x[56:63];t=x[63:]
        return r,f,b,y,w,t
    def objective(self,x):
        r,_,_,_,w,t=self.load(x);m=np.prod(w[T],axis=1)*abs(np.linalg.det(r[T]))**2
        return float(m@t/m.sum())
    def rayscores(self,f,y):
        g=(f@y.ravel()).reshape(35,4,3,4)
        den=np.stack([2*(y[T[:,(k+1)%3],0]+y[T[:,(k+2)%3],0]) for k in range(3)],axis=1)
        den=np.maximum(den,1e-8)
        return g[...,0]+abs(g[...,3])+(g[...,1]**2+g[...,2]**2)/den[:,None,:]
    def cons(self,x):
        r,f,b,y,w,t=self.load(x)
        quad=self.rayscores(f,y)
        Y=np.einsum('ip,ipab->iab',y,b);i,j=IJ.T
        rep=np.linalg.eigvalsh(Y[i]-Y[j])[:,-1]-5*y[i,0]/3+y[j,0]/6
        e=np.linalg.eigvalsh(np.einsum('i,ij,ik->jk',w,r,r.conj()))
        return np.r_[(t[:,None,None]-quad).ravel(),-rep-1e-7,y[:,0]-np.linalg.norm(y[:,1:],axis=-1),2*e[0]-e[-1]]

def one(job):
    idx,case,iters=job
    try:
        start=monotonic();j=WeightedJoint(case);rec=weighted(case,True);r,f,b=j.geometry(np.zeros(28))
        y=np.array(rec['cost'])
        x0=np.r_[np.zeros(28),y.ravel(),j.w0,j.rayscores(f,y).max(axis=(1,2))]
        E=np.zeros((2,98));E[0,28:56:4]=2;E[1,56:63]=1
        bounds=[(-.8,.8)]*28+[(-.5,.5)]*28+[(0,1)]*7+[(-.08,.1)]*35
        best=[j.objective(x0),x0];num=0
        def cb(x):
            nonlocal num,best
            num+=1
            if j.objective(x)<best[0]-1e-6 and np.min(j.cons(x))>-1e-5:
                best=[j.objective(x),x.copy()]
        res=minimize(j.objective,x0,bounds=bounds,constraints=[dict(type='eq',fun=lambda x:E@x-1,jac=lambda x:E),
                    dict(type='ineq',fun=j.cons)],method='SLSQP',callback=cb,options=dict(ftol=5e-10,maxiter=iters,disp=False))
        r,f,b,y,w,t=j.load(best[1]);w=np.maximum(w,0);w=w/w.sum()
        S=np.einsum('i,ij,ik->jk',w,r,r.conj()); e,u=np.linalg.eigh(S);a=(u*np.sqrt(np.maximum(e,e[-1]/(2-1e-10))/e))@u.conj().T
        r=r@a.T;n=np.linalg.norm(r,axis=1);r/=n[:,None];w=w*(n*n);w/=w.sum()
        c=dict(name=f'weighted-adversary-{idx}',r=[r.real.tolist(),r.imag.tolist()],weights=w.tolist())
        ret=dict(start=case['name'],geometry=c,initial=rec['absolute'],weighted=weighted(c,True),weighted_exact=weighted(c,False),
                 status=res.message,iterations=num,seconds=monotonic()-start)
        print(idx,ret['start'],ret['initial'],ret['weighted']['absolute'],ret['weighted_exact']['absolute'], flush=True)
        return ret
    except Exception as e:
        print(idx,str(e),flush=True);return dict(start=case['name'],error=repr(e))

if __name__=='__main__':
    old=pick()
    wprev=json.loads((OLD/'quadratic-test.json').read_text())
    cases=[wprev[k]['geometry'] for k in ('weighted','max')]
    generated=[]
    for f in ('cpu_multistart.json','cpu_family.json'):
        generated.extend((r for r in json.loads((HERE/f).read_text()) if 'geometry' in r))
    allw=json.loads((HERE/'cpu_weighted.json').read_text())
    for k in (0,2,5,8,13,16,20,25,30,35,42,50):
        src=sorted([u for u in allw if u['objective']=='quadratic'],key=lambda r:r['absolute'])[k]['name'].split(':',1)[1]
        cases.append(next(r['geometry'] for r in generated if r['start']==src))
    cases.extend(old[i] for i in [3,15,17,19,21,23,25,27,30])
    with ProcessPoolExecutor(max_workers=3) as pool:
        out=[];jobs=[pool.submit(one,(i,c,200)) for i,c in enumerate(cases)]
        for fut in as_completed(jobs):
            out.append(fut.result());(HERE/'cpu_weighted_descent.json').write_text(json.dumps(out))
