# (c) 2026 Vlad-Andrei Pomirleanu
"""Control the spectral start, momentum and shrinkage on held validation inputs."""

from collections import defaultdict
import numpy as np
from scipy.linalg import eigh
from scipy.spatial.distance import cdist
from pilots import begin,record
from theta.priors import polarity
from inputs import dataset
import sys,time


def metrics(modes,h0,powers,noise=.09):
    n=len(modes)
    z=modes.reshape(n,-1).astype(float)/2
    s,q=eigh(z@z.T,subset_by_index=(n-10,n-1))
    h=n/(n+h0)
    scale=np.sqrt(np.maximum((1-h)*(s-noise)+h*n/10.,1.e-5))
    y=2.5*np.sqrt(10)*q*scale
    y-=y.mean(0)
    radius=np.linalg.norm(y,axis=1,keepdims=True)
    starts=[]
    for power in powers:
        _,v=eigh(y.T@(y/np.maximum(radius,1.e-10)**power))
        a=polarity(y@v[:,-3:][:,::-1])
        if power>0:
            a*=radius/np.maximum(np.linalg.norm(a,axis=1,keepdims=True),1.e-10)
        starts.append(a-a.mean(0))
    return cdist(y,y).astype("f"),np.stack(starts).astype("f")


def lengths(x):
    r=(x*x).sum(-1,keepdims=True)
    q=r+r.swapaxes(-1,-2)-2.*(x@x.swapaxes(-1,-2))
    return np.sqrt(np.maximum(q,1.e-6))


def solve(d,x,mu,rate,cycles):
    n=len(d)
    m=np.zeros_like(x)
    for k in range(1,max(cycles)+1):
        a=d/lengths(x)
        nxt=(a.sum(-1,keepdims=True)*x-a@x)/n
        m=mu*m+rate*(nxt-x)
        x=x+m
        if k in cycles:
            y=lengths(x)
            val=(y*d).sum((1,2))/(y*y).sum((1,2))
            out=y*val[:,None,None]
            np.einsum("nii->ni",out)[:]=0.
            yield k,out


def run(key,mode):
    examples=dataset("D")["val"]
    series=defaultdict(list)
    if mode=="momentum":
        settings=[(208.,p,r) for p,r in ((0.,1.65),(.4,1.5),(.7,1.25),(.85,1.),(.93,.65))]
        powers=(0.,2./3.,4./3.,2.)
    elif mode=="shrinkage":
        settings=[(v,.85,1.) for v in (80.,124.,160.,190.,208.,240.,300.,400.,640.,1.e8)]
        powers=(0.,2./3.,4./3.,2.)
    elif mode=="angles":
        settings=[(v,.85,1.) for v in (160.,208.,280.)]
        powers=(0.,2./3.,4./3.,2.,-2.,-1.,.34,1.,1.67,2.4,3.,4.)
    else:
        raise ValueError(mode)
    for h,mu,rate in settings:
        clock=time.perf_counter()
        for index,e in enumerate(examples):
            raw=np.asarray(e["M"])
            modes=raw.transpose(1,0,2)/np.float32(np.sqrt(len(raw)))
            d,start=metrics(modes,h,powers)
            y=e["X"].astype(float)
            truth=cdist(y,y)
            observed=np.linalg.norm(d-truth)/np.linalg.norm(truth)
            for k,out in solve(d,start,mu,rate,(24,48,64,96,128,192)):
                stress=np.linalg.norm(out-d,axis=(1,2))/np.linalg.norm(d)
                err=np.linalg.norm(out-truth,axis=(1,2))/np.linalg.norm(truth)
                size=np.sum(out*d,(1,2))/np.sum(out*out,(1,2))
                scale=np.sum(out*truth,(1,2))/np.sum(out*out,(1,2))
                series[h,mu,rate,k].append(dict(n=len(y),index=index,observed=float(observed),
                    stress=stress.tolist(),error=err.tolist(),scale=scale.tolist(),
                    raw_scale=size.tolist(),selected=int(stress.argmin())))
        print(h,mu,rate,"seconds",round(time.perf_counter()-clock,3),flush=True)
    table=[]
    for (h,mu,rate,k),values in series.items():
        score=np.mean([v["error"][v["selected"]] for v in values])
        metric=np.mean([v["observed"] for v in values])
        table.append(dict(denominator=h,momentum=mu,rate=rate,steps=k,score=float(score),
                          observed=float(metric),rows=values))
    print(mode,[(q["denominator"],q["momentum"],q["steps"],round(q["score"],7))
                for q in sorted(table,key=lambda q:q["score"])[:5]],flush=True)
    record(key,dict(task="D",spectral_grid=table,mode=mode,powers=list(powers)))


if __name__=="__main__":
    begin()
    run(sys.argv[1],sys.argv[2])

