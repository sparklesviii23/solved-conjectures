# (c) 2026 Vlad-Andrei Pomirleanu
"""Conditional shrinkage of the ten measured eigenvalues under isotropic noise."""

from collections import defaultdict
import sys,time
import numpy as np
from scipy.linalg import eigh
from scipy.spatial.distance import cdist
from pilots import begin,record
from inputs import dataset
from theta.priors import polarity
from stress_spectrum import solve

POWERS=(0.,2./3.,4./3.,2.,-2.,-1.,.34,1.,1.67,2.4,3.,4.)


def regressors(n,s):
    t=(s-.09)*10./n
    x=t-1.
    z=x-x.mean()
    c=np.full_like(x,x.mean())
    h=np.full_like(x,n/(n+208.))
    rank=np.linspace(-1.,1.,10,dtype=x.dtype)
    return np.stack((np.ones_like(s),x,h*x,c,h*c,h,rank,rank*h,
                     z*z,(z*z)*h,x*x,x*x*h,
                     z**3,h*z**3,rank**3,rank*x*x,rank*x,z*c,
                     np.full_like(x,np.mean(z*z)),z*np.mean(z*z),
                     np.log(np.maximum(.001,t)),h*np.log(np.maximum(.001,t))),
                    -1)


def spectrum(e):
    m=e["M"].transpose(1,0,2)/np.float32(np.sqrt(len(e["M"])))
    n=len(m)
    z=m.reshape(n,-1).astype(float)/2.
    s,q=eigh(z@z.T,subset_by_index=(n-10,n-1))
    return q,s,regressors(n,s)


def training(rows):
    x,y=[],[]
    for e in rows:
        q,s,b=spectrum(e)
        z=e["X"].astype(float)
        # Reconstruct the uncentered rank-ten signal before measuring distances.
        u=(q.T@z)**2
        y.append(u.sum(1)/(6.25*len(z))-1.)
        x.append(b)
    return np.concatenate(x),np.concatenate(y)


def response(x,y,cols,ridge):
    a=x[:,:cols]
    return np.linalg.solve(a.T@a+len(a)*ridge*np.eye(cols),a.T@y)


def prepare(q,s,b,coef,powers):
    n=len(q)
    if coef is None:
        h=n/(n+208.)
        v=(1.-h)*(s-.09)+h*n/10
    else:
        v=(1.+b[:,:len(coef)]@coef)*n/10
    y=2.5*np.sqrt(10)*q*np.sqrt(np.maximum(v,1.e-5))
    y-=y.mean(0)
    r=np.linalg.norm(y,axis=1,keepdims=True)
    starts=[]
    for p in powers:
        _,a=eigh(y.T@(y/np.maximum(r,1.e-10)**p))
        z=polarity(y@a[:,-3:][:,::-1])
        if p>0.:
            z*=r/np.maximum(np.linalg.norm(z,axis=1,keepdims=True),1.e-10)
        starts.append(z-z.mean(0))
    return cdist(y,y).astype("f"),np.stack(starts).astype("f")


def study(name):
    t=time.perf_counter()
    data=dataset("D")
    x,y=training(data["train"])
    print(x.shape,np.mean(y),np.std(y),flush=True)
    arms={"reference":None}
    for size in (3,6,8,12,16,22):
        for ridge in (.0001,.01):
            arms[f"g{size}_{ridge}"]=response(x,y,size,ridge)
    summary={}
    cache=[(spectrum(e),cdist(e["X"],e["X"])) for e in data["val"]]
    for key,coef in arms.items():
        rows=[]
        for (q,s,b),truth in cache:
            d,start=prepare(q,s,b,coef,POWERS[:4])
            def err(mat):
                return np.linalg.norm(mat-truth,axis=(-1,-2))/np.linalg.norm(truth)
            step,actual=next(solve(d,start,.85,1.,[192]))
            stress=np.linalg.norm(actual-d,axis=(-1,-2))/np.linalg.norm(d)
            selected=int(np.argmin(stress))
            rows.append(dict(n=len(q),metric=float(err(d)),score=float(err(actual[selected])),
                             sheet=selected,stress=stress.tolist(),oracle=float(err(actual).min())))
        summary[key]=dict(rows=rows,coefficients=[] if coef is None else coef.tolist(),
                          mean={k:float(np.mean([r[k] for r in rows])) for k in ("metric","score","oracle")})
        print(key,summary[key]["mean"],flush=True)
    record(name,dict(conditional_spectrum=summary,training=len(x)//10,task="D",seconds=time.perf_counter()-t))


if __name__=="__main__":
    begin()
    study(sys.argv[1])

