"""Joint geometry/cost constrained nonlinear search, followed by independent conic replay."""
from cpu_conic import *
from scipy.optimize import minimize
import argparse

class Joint:
    def __init__(self, case):
        self.r0=unpack(case['r'])
        self.V0=planes(self.r0)
        self.w0=np.array(case['weights'])
        self.frozen=None;self.cache=None

    def geometry(self,x):
        if self.frozen is not None and np.array_equal(self.frozen,x):return self.cache
        z=x[:14].reshape(7,2)+1j*x[14:28].reshape(7,2)
        r=self.r0+np.einsum('iab,ib->ia',self.V0,z)
        r/=np.linalg.norm(r,axis=1,keepdims=True)
        a=self.V0-r[:,:,None]*(r.conj()[:,None,:]@self.V0)
        l,_,h=np.linalg.svd(a,full_matrices=False)
        V=l@h
        f,b,_=features(r,V)
        self.frozen=np.copy(x);self.cache=(r,f,b)
        return self.cache

    def all(self,x):
        r,f,b=self.geometry(x[:28])
        y=x[28:56].reshape(7,4);w=x[56:63];t=x[-1]
        a=f@y.ravel()
        g=a[:,0]+np.linalg.norm(a[:,1:],axis=-1)
        Y=np.einsum('ip,ipab->iab',y,b);i,j=IJ.T
        ev=np.linalg.eigvalsh(Y[i]-Y[j])[:,-1]; rep=ev-5*y[i,0]/3+y[j,0]/6
        e=np.linalg.eigvalsh(np.einsum('i,ij,ik->jk',w,r,r.conj()))
        return np.r_[t-g,-rep-1e-7,y[:,0]-np.linalg.norm(y[:,1:],axis=1),2*e[0]-e[-1]]

def descend(case,iters,idx,output):
    from time import monotonic
    start=monotonic();j=Joint(case)
    q=solve(j.r0)[0];x0=np.r_[np.zeros(28),np.array(q['cost']).ravel(),j.w0,q['rotation']]
    eq=np.zeros((2,64));eq[0,28:56:4]=2;eq[1,56:63]=1
    obj=np.zeros(64);obj[-1]=1
    bounds=[(-.9,.9)]*28+[(-.5,.5)]*28+[(0,1)]*7+[(-.02,.08)]
    # Gradients of the geometry, cost, and witness constraints share a cached array
    # of 420 Hermitian plane scores for each new geometry.
    cons=[dict(type='eq',fun=lambda x:eq@x-1,jac=lambda x:eq),
          dict(type='ineq',fun=j.all)]
    best=None; num=0
    def save(x):
        nonlocal best,num
        num+=1
        if not (x[-1]<q['rotation']+1e-6 and np.min(j.all(x))>=-3e-5):return
        if best is not None and x[-1]>=best[0]-1e-6:return
        best=x[-1],np.copy(x)
        candidate=corrected(x)
        rec=check(candidate)
        out=dict(start=case['name'],initial=q['rotation'],iteration=num,seconds=monotonic()-start,
                 geometry=candidate,check=rec)
        output.write_text(json.dumps(out))
    def corrected(x):
        r,F,B=j.geometry(x[:28]);w=np.maximum(x[56:63],0);w=w/w.sum()
        S=np.einsum('i,ij,ik->jk',w,r,r.conj()); e,u=np.linalg.eigh(S)
        # Work just inside the inclusive conditioning cutoff despite roundoff.
        clipped=np.maximum(e,e[-1]/(2-1e-10));A=(u*np.sqrt(clipped/e))@u.conj().T
        a=r@A.T;length=np.linalg.norm(a,axis=1);r=a/length[:,None];w=w*length**2;w/=w.sum()
        return dict(name=f'joint-descent-{idx}',r=[r.real.tolist(),r.imag.tolist()],weights=w.tolist())
    result=minimize(lambda x:x[-1],x0,jac=lambda x:obj,bounds=bounds,constraints=cons,method='SLSQP',
                    callback=save,options=dict(ftol=5e-10,maxiter=iters,disp=False))
    if best is None: save(x0)
    if best is None:raise RuntimeError('No feasible checkpoint')
    out=json.loads(output.read_text());out.update(status=result.message,iterations=result.nit,seconds=monotonic()-start)
    out['check']=check(out['geometry'],True)
    output.write_text(json.dumps(out))
    print(idx,case['name'],q['rotation'],out['check']['rotation'],out['check']['repeat'],out['status'],out['seconds'],flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('input',type=Path);p.add_argument('index',type=int);p.add_argument('output',type=Path)
    p.add_argument('--iters',type=int,default=200)
    a=p.parse_args();d=json.loads(a.input.read_text());descend(d[a.index],a.iters,a.index,a.output)
