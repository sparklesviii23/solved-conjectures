# (c) 2026 Vlad-Andrei Pomirleanu
"""Attribute discrepancies to the graph objective with fixed local weight states."""

import sys,gc
from pathlib import Path
from dataclasses import replace
from itertools import combinations
import numpy as np
from compare import cases,ENGINES,signature
from theta.model import forward,initialize,preprocess
from theta.config import Config,LENGTH
from theta.loss import distances,rigid,weighted,volume
from omega.runtime import setup
from pilots import begin,record
from inputs import read

NAMES=("metric","discrepancy","rigid","bond","agreement","binary","chirality")
WEIGHT=np.array([.25,.13,.67,.30,1.25,.24,.08],"f")


def vector(o,b,f,y):
    xp=o.xp
    length=LENGTH["A"]
    n=len(y)
    d=distances(o,y)
    pred=distances(o,f["X"])
    live=1.-o.eye(n)
    def robust(z):
        return xp.sqrt((z/length)**2+.04)-.2
    metric=weighted(robust(f["d0"]-d),live)
    discrepancy=weighted(robust(pred-d),live)
    rmsd=rigid(o,f["X"],y,False)/length
    bond=weighted(robust(pred-d),o.float(b["bond"]))
    acc=weighted(1.-1./(1.+((pred-d)/1.65)**2),live*o.float(d<15.))
    idx=o.ids(n)
    hit=o.float(d<8.)
    prob=f["P"]
    far=o.float(idx[None,:]-idx[:,None]>=12)
    binary=-weighted(hit*xp.log(prob)+(1.-hit)*xp.log1p(-prob),far)
    volume_true=xp.tanh(volume(o,y/length,b["stars"]))
    orient=weighted((volume_true-f["chi"])**2,o.float(b["star_valid"]))
    return o.stack((metric,discrepancy,rmsd,bond,acc,binary,orient),0)


def derivatives(o,b,weights,prior,y,cfg):
    w=o.convert(weights)
    def objective(w):
        return vector(o,b,forward(o,w,b,prior,True,cfg),y)
    mask=list(w)
    values={k:[] for k in mask}
    for seed in np.eye(7,dtype="f"):
        if o.is_torch:
            for v in w.values():
                v.requires_grad_(True)
            f=objective(w)
            g=o.xp.autograd.grad(f,list(w.values()),o.array(seed))
        else:
            def packed(*a):
                return objective(dict(zip(mask,a,strict=True)))
            f,g=o.xp.vjp(packed,list(w.values()),[o.array(seed)])
        o.finite(f,g)
        for k,r in zip(mask,g,strict=True):
            values[k].append(o.numpy(r).copy())
    return {k:np.stack(s,0).reshape(7,-1) for k,s in values.items()}


def summaries(d,k="metric_out"):
    results={}
    for left,right in combinations(ENGINES,2):
        a,b=d[left][k],d[right][k]
        diff=np.abs(a-b).max(1)
        scale=np.maximum(abs(a),abs(b)).max(1)
        results[left+"_"+right]=dict(difference=diff.tolist(),magnitude=scale.tolist())
    return results


def predict(d,weight):
    values={key:{k:weight@a for k,a in v.items()} for key,v in d.items()}
    keys=values["metal"].keys()
    def score(k):
        a,b,c=(values[s][k] for s in ENGINES)
        scale=min(np.abs(t).max() for t in (a,b,c))
        return float(max(np.abs(t-p).max() for t,p in ((a,b),(b,c),(a,c)))/max(1.e-30,scale))
    items=[(score(k),k) for k in keys]
    high,k=max(items)
    return dict(maximum=high,key=k,readout=score("metric_out"))


def estimate(key,labels,states):
    cfg=Config()
    records=[]
    for label,task,seed,example,bias in cases():
        if label not in labels or task!="A":
            continue
        for state in states:
            if state=="initial":
                w=initialize(seed)
            else:
                folder=Path(".cache")/state
                w=dict(np.load(folder/"fitted.npz"))
                if signature(w)!=read(folder/"fit.json")["weights"]:
                    raise ValueError("Invalid training state")
            grads={}
            for engine in ENGINES:
                o=setup(engine)
                if not o.is_torch:
                    o.xp.set_cache_limit(250000000)
                b=preprocess(o,example,"A",cfg)
                grads[engine]=derivatives(o,b,w,bias,o.array(example["X"]),cfg)
            estimates={}
            for i,k in enumerate(NAMES):
                rates=(.13,.25,.5,.75,1.,1.5,2.) if i==0 else (0.,.5,2.)
                for t in rates:
                    choice=WEIGHT.copy()
                    choice[i]=(t if i==0 else choice[i]*t)
                    estimates[k+"_"+str(t)]=predict(grads,choice)
            sub=summaries(grads)
            print(label,state,[round(q["maximum"]*1.e6,2) for n,q in estimates.items() if n.startswith("metric_")],flush=True)
            records.append(dict(case=label,weights=state,sha256=signature(w),readout=sub,
                               combinations=estimates))
            del grads
            gc.collect()
    record(key,dict(objective_parts=records,initial=WEIGHT.tolist(),names=NAMES))


if __name__=="__main__":
    begin()
    estimate(sys.argv[1],sys.argv[2].split(","),sys.argv[3:])

