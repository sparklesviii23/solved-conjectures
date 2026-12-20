# (c) 2026 Vlad-Andrei Pomirleanu
"""Test a conditional elastic projection on Graph A with matched local lengths."""

import sys
import time
from pathlib import Path
import numpy as np
from scipy.spatial.distance import cdist
from theta.model import prepare,forward
from theta.config import Config
from theta.priors import covariance
from inputs import dataset,read
from evaluation import score_one,class_summary
from omega.runtime import setup
from pilots import begin,record,BASE
from protect import digest


def matrices(e,b):
    f=e["feats"]
    links={tuple(sorted(map(int,a))) for a in e["chords"]}
    bridges=set(zip(*np.nonzero(np.triu((b["local"]>.6)&~b["bond"],1))))
    n=len(f)
    if n>512:
        raise ValueError("Invalid response order")
    def kernel(tension,pull,ridge):
        k=covariance(f,links,bridges,tension,ridge,pull)@np.eye(n)
        k=.5*(k+k.T)
        return k/np.trace(k)
    return kernel(2.4,.15,.02),kernel(1.,.04,.04),kernel(4.,.42,.006)


def basis(x,initial,fields):
    """Every column commutes with the orthogonal action on the right."""
    x=x.astype(float)
    x=x-x.mean(0)
    z=initial-initial.mean(0)
    def cov(y):
        q=x.T@y
        return q/(np.trace(q)+1.e-8)
    c=cov(x)
    w=[x,x@c,x@c@c]
    v=fields[0]@x
    q=cov(v)
    w.extend((v,v@c,fields[0]@v,v@q,v@q@q,x@q))
    for k in fields[1:]:
        delta=k@x-v
        w.extend((delta,delta@c,k@delta))
    t=np.log(len(x)/128.)
    s=(x*x).sum()/(z*z).sum()-1.
    w.extend((x*t,v*t,x*s,v*s,(x-v)@q))
    p=(z.T@x)/((z*z).sum(0)[:,None]+1.e-8)
    for i in range(3):
        w.append(z[:,i:i+1]*p[i])
    w.append(z@p@c)
    return np.stack(w,axis=-1)


def local_form(y,a,seed):
    """Linearized agreement about the observed estimate."""
    x=a[...,0]
    d=cdist(y,y)
    i,j=np.nonzero(np.triu(d<15.,1))
    take=seed.integers(len(i),size=min(768,len(i)))
    i,j=i[take],j[take]
    z=x[i]-x[j]
    r=np.linalg.norm(z,axis=1)
    g=np.einsum("ni,nij->nj",z/(r[:,None]+1.e-6),a[i]-a[j])
    rhs=d[i,j]-r
    mass=1./(1.+(rhs/1.65)**2)**2
    normal=(mass[:,None]*g)/len(i)
    return normal.T@g,normal.T@rhs


def fit(rows,cols,ridge,rho):
    t=np.zeros(cols)
    if not cols:
        return t
    for _ in range(8):
        lhs=np.zeros((cols,cols))
        rhs=np.zeros(cols)
        for e,a,(l,b) in rows:
            x=a[...,0]
            m=a[...,:cols]
            y=e["X"].astype(float)
            y-=y.mean(0)
            q=x+m@t
            u,_,v=np.linalg.svd(y.T@q)
            diff=y@u@v-x
            r=np.linalg.norm(diff-m@t)/np.sqrt(len(x))
            weights=m.reshape(-1,cols)
            lhs+=weights.T@weights/(len(x)*r)+rho*l[:cols,:cols]
            rhs+=weights.T@diff.ravel()/(len(x)*r)+rho*b[:cols]
        t=np.linalg.solve(lhs+ridge*len(rows)*np.eye(cols),rhs)
    return t


def collect(o,names,folder=Path(".cache"),training_only=False,cfg=None):
    if cfg is None:
        cfg=Config()
    data=dataset("A")
    prior=read("protocol/prior.json")["by_task"]["A"]["logit"]
    states={}
    for name in names:
        path=folder/(name+".npz")
        previous=read(BASE/(name+".json"))
        if digest(path)!=previous["state"] or previous["task"]!="A":
            raise ValueError("Invalid state")
        states[name]=o.convert(dict(np.load(path,allow_pickle=False)))
    rows=[]
    hold={k:[] for k in names}
    seed=np.random.default_rng(3581)
    for split in (("train",) if training_only else ("train","val")):
        for i,e in enumerate(data[split]):
            b=prepare(e,"A",cfg)
            ob=o.convert(b)
            terms=matrices(e,b)
            for name,w in states.items():
                out=forward(o,w,ob,prior,cfg=cfg)
                x=o.numpy(out["X"])
                a=basis(x,b["initial"].astype(float),terms)
                if split=="train":
                    rows.append((e,a,local_form(e["X"],a,seed)))
                else:
                    hold[name].append((e,a))
            if i%50==0:
                print(split,i,flush=True)
    return rows,hold


def score(rows,theta):
    summary=[]
    for e,a in rows:
        x=a[...,0]+a[...,:len(theta)]@theta
        summary.append(dict(scores=score_one("A",x,e)))
    stats=class_summary(summary)
    return {k:stats[k] for k in ("rmsd","agreement")}


def run(key,names):
    t=time.perf_counter()
    o=setup("metal")
    rows,hold=collect(o,names)
    trials=[]
    for cols in (0,3,9,15,20,24):
        for ridge in ((.002,.03) if cols else (0.,)):
            for rho in ((0.,.20,1.,4.) if cols else (0.,)):
                w=fit(rows,cols,ridge,rho)
                vals={name:score(r,w) for name,r in hold.items()}
                x=np.mean([[q["rmsd"],q["agreement"]] for q in vals.values()],axis=0)
                trials.append(dict(width=cols,ridge=ridge,local=rho,coefficients=w.tolist(),
                              validation=vals,mean=x.tolist(),merit=float(x[1]-.034*x[0])))
                print(cols,ridge,rho,*x,flush=True)
    record(key,dict(elastic_projection=dict(controls=names,rows=len(rows),cases=len(hold[names[0]]),
                                           scores=trials,seconds=time.perf_counter()-t)))


if __name__=="__main__":
    begin()
    run(sys.argv[1],sys.argv[2:])

