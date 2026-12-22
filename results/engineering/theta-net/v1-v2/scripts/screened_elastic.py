# (c) 2026 Vlad-Andrei Pomirleanu
"""Measure chord preservation after an auxiliary conditional change of shape."""

import sys
import time
from pathlib import Path
from collections import defaultdict
import numpy as np
from scipy.spatial.distance import cdist
from pilots import begin,record,BASE
from inputs import dataset,read
from theta.model import prepare,forward
from omega.runtime import setup
from evaluation import score_one,class_summary
from elastic_response import basis,matrices
from protect import digest


def radius(x):
    return np.sqrt(cdist(x,x,"sqeuclidean")+.64)


def recovery(x,bond,columns):
    ref=radius(x)
    for kernel in (4.,7.):
        weights=np.exp(-(ref/kernel)**2)+4.*bond
        mass=weights.sum(1)
        w=.90*weights/(np.maximum(mass[:,None],mass[None,:])+1.e-6)
        for rate in (0.,.04,.08):
            target=ref*(1.+rate*(1.-bond))
            start=x+columns
            for step in range(1,13):
                a=w*(target/radius(start)-1.)
                start=start+a.sum(1)[:,None]*start-a@start
                if step in (3,6,12):
                    yield (kernel,rate,step),start


def run(key,prior):
    s=time.perf_counter()
    o=setup("metal")
    ref=read(BASE/(prior+".json"))["elastic_projection"]
    options={d["width"]:np.array(d["coefficients"]) for d in ref["scores"]
             if d["width"] in (3,9,15,24) and d["ridge"]==.002 and d["local"]==0.}
    bias=read("protocol/prior.json")["by_task"]["A"]["logit"]
    states={}
    for name in ref["controls"]:
        p=Path(".cache")/(name+".npz")
        if digest(p)!=read(BASE/(name+".json"))["state"]:
            raise ValueError("Invalid training state")
        states[name]=o.convert(dict(np.load(p,allow_pickle=False)))
    trials=defaultdict(list)
    for i,e in enumerate(dataset("A")["val"]):
        b=prepare(e,"A")
        ob=o.convert(b)
        fields=matrices(e,b)
        for name,w in states.items():
            x=o.numpy(forward(o,w,ob,bias)["X"])
            m=basis(x,b["initial"].astype(float),fields)
            x=m[...,0]
            current=score_one("A",x,e)
            trials[(0,0.,0.,0)].append(dict(scores=current,state=name,n=len(x)))
            for width,theta in options.items():
                for test,v in recovery(x,b["bond"],m[...,:width]@theta):
                    z=score_one("A",v,e)
                    trials[(width,*test)].append(dict(scores=z,state=name,n=len(x)))
        if i%10==0:
            print("Validation",i,flush=True)
    records=[]
    for trial,values in trials.items():
        stats=class_summary(values)
        means={k:class_summary([z for z in values if z["state"]==k]) for k in states}
        by_n={n:class_summary([z for z in values if z["n"]==n]) for n in (64,128,256)}
        records.append(dict(fields=trial,mean=stats,states=means,order=by_n,
                            merit=stats["agreement"]-.034*stats["rmsd"]))
    for z in sorted(records,key=lambda q:-q["merit"])[:4]:
        print(z["fields"],z["mean"]["rmsd"],z["mean"]["agreement"],flush=True)
    record(key,dict(screened_elastic=dict(fit=prior,records=records,seconds=time.perf_counter()-s)))


if __name__=="__main__":
    begin()
    run(sys.argv[1],sys.argv[2])

