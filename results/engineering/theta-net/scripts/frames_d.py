# (c) 2026 Vlad-Andrei Pomirleanu
"""Out-of-fold conditional spectra and held validation. Study of angular frame diversity."""
import sys,time
import numpy as np
from collections import defaultdict
from scipy.spatial.distance import cdist
from pilots import begin,record
from inputs import dataset
from theta.priors import polarity
from shrink_d import POWERS,spectrum,response,prepare
from stress_spectrum import solve


def assess(cache,split,idx,coeff,powers,count,cycles):
    (q,s,b),truth=cache
    n=len(q)
    d,starts=prepare(q,s,b,coeff,powers)
    if coeff is None:
        h=n/(n+208.)
        v=(1.-h)*(s-.09)+h*n/10
    else:
        v=(1.+b[:,:len(coeff)]@coeff)*n/10
    y=2.5*np.sqrt(10)*q*np.sqrt(np.maximum(v,1.e-5))
    y-=y.mean(0)
    rng=np.random.default_rng(349)
    extra=[]
    radius=np.linalg.norm(y,axis=1,keepdims=True)
    for i in range(count):
        raw=rng.standard_normal((10,3))
        if i%2==0:
            # Give the leading observed axes twice the leverage of the low axes.
            raw*=np.linspace(.65,1.3,10)[:,None]
        frame,_=np.linalg.qr(raw)
        z=polarity(y@frame)
        z*=radius/np.maximum(np.linalg.norm(z,axis=1,keepdims=True),1.e-10)
        extra.append(z-z.mean(0))
    x=np.concatenate((starts,np.asarray(extra,"f")))
    rows=[]
    for k,out in solve(d,x,.85,1.,cycles):
        stress=np.linalg.norm(out-d,axis=(1,2))/np.linalg.norm(d)
        err=np.linalg.norm(out-truth,axis=(1,2))/np.linalg.norm(truth)
        selected=[int(np.argmin(stress[:m])) for m in (4,12,24,len(x))]
        rows.append(dict(n=n,index=idx,split=split,step=k,observed=float(np.linalg.norm(d-truth)/np.linalg.norm(truth)),
                        error=err.tolist(),residual=stress.tolist(),selected=selected))
    return rows


def study(name):
    t=time.perf_counter()
    data=dataset("D")
    xyz=[]
    train=[]
    for i,e in enumerate(data["train"]):
        q,s,b=spectrum(e)
        y=e["X"].astype(float)
        rhs=((q.T@y)**2).sum(1)/(6.25*len(y))-1.
        xyz.append((b,rhs))
        train.append(((q,s,b),cdist(y,y)))
    validate=[(spectrum(e),cdist(e["X"],e["X"])) for e in data["val"]]
    result={}
    for cols,ridge in ((0,0.),(22,.01),(12,.0001)):
        settings={}
        rows=[]
        for fold in (-1,0,1,2,3,4):
            keep=[v for i,v in enumerate(xyz) if i%5!=fold]
            coeff=response(np.concatenate([v[0] for v in keep]),np.concatenate([v[1] for v in keep]),
                           cols,ridge) if cols else None
            settings[fold]=[] if coeff is None else coeff.tolist()
            for i,cache in enumerate(validate if fold==-1 else train):
                if fold!=-1 and i%5!=fold:
                    continue
                rows.extend(assess(cache,fold,i,coeff,POWERS,24,(96,192,320)))
            print(cols,fold,len(rows),round(time.perf_counter()-t,2),flush=True)
        stats=[]
        for split in ("val","fold"):
            for k in (96,192,320):
                sub=[r for r in rows if (r["split"]==-1)==(split=="val") and r["step"]==k]
                means=np.mean([[r["error"][i] for i in r["selected"]] for r in sub],0)
                stress=np.mean([[r["residual"][i] for i in r["selected"]] for r in sub],0)
                stats.append(dict(split=split,step=k,errors=means.tolist(),residual=stress.tolist()))
                print(split,k,means.round(7),flush=True)
        result[str(cols)]=dict(rows=rows,settings=settings,summary=stats,ridge=ridge)
    record(name,dict(task="D",spectral_frames=result,elapsed=time.perf_counter()-t,
                     counts=[4,12,24,36],powers=POWERS))


if __name__=="__main__":
    begin()
    study(sys.argv[1])

