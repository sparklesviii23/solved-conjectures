# (c) 2026 Vlad-Andrei Pomirleanu
"""Control the trade between a learned graph-scale response and screened local strain."""

from collections import defaultdict
from dataclasses import replace
from pathlib import Path
import numpy as np
from theta.config import Config
from theta.model import prepare,forward
from omega.runtime import setup
from evaluation import score_one,class_summary
from pilots import begin,record,BASE
from inputs import dataset,read
from protect import digest
from strain_graph import features
import sys


def validation(o,names):
    cfg=replace(Config(),axis_steps=0)
    bias=read("protocol/prior.json")["by_task"]["A"]["logit"]
    states={}
    for name in names:
        path=Path(".cache")/(name+".npz")
        previous=read(BASE/(name+".json"))
        if digest(path)!=previous["state"] or previous["task"]!="A":
            raise ValueError("Invalid training state")
        states[name]=(o.convert(dict(np.load(path))),replace(cfg,tether=previous["config"]["tether"],
                      alpha=previous["config"]["alpha"]))
    for e in dataset("A")["val"]:
        b=prepare(e,"A",cfg)
        ob=o.convert(b)
        for name,(w,c) in states.items():
            out=forward(o,w,ob,bias,cfg=c)
            case=features(o.numpy(out["X"]),b,{k:o.numpy(out[k]) for k in (
                          "d0","confidence","elastic","P")},c)
            yield case,e,name


def sweep(key,base,fit,arms=None):
    ref=read(BASE/(base+".json"))
    c=np.array(ref["radial_fits"][fit]["coefficients"],"f")
    cases=validation(setup("metal"),ref["states"])
    stats=defaultdict(list)
    if arms is None:
        arms=[(u,v) for u in (0.,.35,.70,1.) for v in (1.,1.35,1.70,2.05)]
    for i,(case,e,name) in enumerate(cases):
        r=case["r"]
        z=case["h"][...,:len(c)]@c
        w=case["w"]
        for scale,gain in arms:
            target=case["target"]+np.clip(scale*z,-.33*r,.40*r)
            x=case["x"]+gain*case["delta"]
            for k in range(1,11):
                radius=np.einsum('ij,ij->i',x,x)
                d=np.sqrt(np.maximum(.64+radius[:,None]+radius[None,:]-2.*(x@x.T),.64))
                a=w*(target/d-1.)
                x=x+a.sum(1)[:,None]*x-a@x
                if k in (3,5,8,10):
                    row=score_one("A",x,e)
                    stats[(scale,gain,k)].append(dict(scores=row,state=name,n=len(x)))
        if i%45==0:print("Scored",i,flush=True)
    table=[]
    for (scale,gain,k),rows in stats.items():
        by_size={n:class_summary([r for r in rows if r["n"]==n]) for n in (64,128,256)}
        by_state={s:class_summary([r for r in rows if r["state"]==s]) for s in ref["states"]}
        total=class_summary(rows)
        table.append(dict(scale=scale,gain=gain,steps=k,by_size=by_size,by_state=by_state,mean=total))
    a=sorted(table,key=lambda q:q["mean"]["rmsd"])
    best=0.
    for q in a:
        if q["mean"]["agreement"]>best:
            best=q["mean"]["agreement"]
            print(q["scale"],q["gain"],q["steps"],round(q["mean"]["rmsd"],5),round(best,5),flush=True)
    record(key,dict(balance=table,states=ref["states"],prior_fit=base,radial=fit))


if __name__=="__main__":
    begin()
    sweep(*sys.argv[1:4])

