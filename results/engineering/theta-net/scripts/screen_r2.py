# (c) 2026 Vlad-Andrei Pomirleanu
"""Control the size of the covalent response and measure nonbond collisions."""

from collections import defaultdict
from pathlib import Path
from dataclasses import replace
import numpy as np
from theta.model import prepare,forward
from theta.config import Config
from inputs import dataset,read
from omega.runtime import setup
from pilots import begin,record,BASE
from protect import digest
from response_r2 import features
import sys


def batch(packed,coef,rate,cap,repel,steps):
    x,m,ell,y,f=packed
    shift=rate*(f[...,:len(coef)]@coef)
    if cap:
        shift=shift/np.sqrt(1.+((shift*shift).sum(-1,keepdims=True)/cap**2))
    z=x+shift
    weight=.82/np.maximum(m.sum(2,keepdims=True),1.)
    nonbond=(m==0)&(~np.eye(m.shape[1],dtype=bool))
    table=[]
    for it in range(max(steps)):
        delta=z[:,:,None]-z[:,None]
        length=np.sqrt((delta*delta).sum(-1)+1.e-6)
        drive=m*(ell/length-1.)
        if repel:
            repulsion=np.maximum(repel/length-1.,0.)*nonbond
            drive+=.38*repulsion/np.maximum(repulsion.sum(2,keepdims=True),1.)
        z=z+weight*(drive[...,None]*delta).sum(2)
        if it+1 in steps:
            centered=z-z.mean(1,keepdims=True)
            u,_,v=np.linalg.svd(centered.swapaxes(1,2)@y)
            det=np.linalg.det(u@v)
            u[:,:,2]*=det[:,None]
            error=centered@(u@v)-y
            rmsd=np.sqrt((error*error).sum(2).mean(1))
            r=np.linalg.norm(centered[:,:,None]-centered[:,None],axis=-1)
            true=np.linalg.norm(y[:,:,None]-y[:,None],axis=-1)
            bond=(m*abs(r-true)).sum((1,2))/m.sum((1,2))
            clashes=(nonbond&(r<1.)).sum((1,2))/nonbond.sum((1,2))
            too_close=(nonbond&(r<1.38)).sum((1,2))/nonbond.sum((1,2))
            mae=abs(r-true).sum((1,2))/(m.shape[1]*(m.shape[1]-1))
            table.append(np.stack((rmsd,bond,clashes,det<0,mae,too_close),1))
    return np.stack(table)


def run(key,training):
    o=setup("metal")
    cfg=replace(Config(),bond_rule=())
    task="R2"
    cases=dataset(task)["val"]
    bias=read("protocol/prior.json")["by_task"][task]["logit"]
    data=defaultdict(list)
    ref=read(BASE/(training+".json"))
    names=ref["states"]
    for name in names:
        path=Path(".cache")/(name+".npz")
        if digest(path)!=read(BASE/(name+".json"))["state"]:
            raise ValueError("Invalid training state")
        w=o.convert(dict(np.load(path)))
        for e in cases:
            b=prepare(e,task,cfg)
            q=forward(o,w,o.convert(b),bias,cfg=cfg)
            x,d0=o.numpy(q["X"]).copy(),o.numpy(q["d0"]).copy()
            ell=d0+cfg.bond_blend*(b["covalent"]-d0)
            m=b["bond"].astype("f")
            f=features(x,m,e["feats"][:,0:1].astype("f"),d0)
            y=e["X"].astype("f")
            y=y-y.mean(0)
            data[(name,len(x))].append((x,m,ell,y,f))
    data={k:tuple(map(np.stack,zip(*v,strict=True))) for k,v in data.items()}
    fits=[]
    steps=(6,10,14,20)
    for row in ref["fits"]:
        coef=np.asarray(row["coefficients"],"f")
        if (len(coef),row["penalty"]) not in ((3,.002),(10,.002),(10,.02),(10,.1),
                                                (16,.02),(16,.1),(32,.02)):
            continue
        grid=[]
        for rate in ((1.,1.5,2.) if len(coef)==3 else (.12,.22,.35,.50,.70)):
            for cap in (0.,.42):
                for repel in (0.,1.18,1.36):
                    scores={k:batch(p,coef,rate,cap,repel,steps) for k,p in data.items()}
                    means={n:np.concatenate([v for k,v in scores.items() if k[0]==n],1).mean(1) for n in names}
                    pooled=np.mean(list(means.values()),0)
                    for i,t in enumerate(steps):
                        grid.append(dict(rate=rate,steps=t,cap=cap,repel=repel,
                                         mean=pooled[i].tolist(),by_state={n:v[i].tolist() for n,v in means.items()}))
        fits.append(dict(cols=len(coef),penalty=row["penalty"],grid=grid))
        live=[q for q in grid if q["mean"][1]<.014 and q["mean"][2]<.0001]
        if live:
            best=min(live,key=lambda q:q["mean"][0])
            print(len(coef),row["penalty"],best["steps"],best["rate"],best["cap"],best["repel"],
                  [round(t,6) for t in best["mean"]],flush=True)
    record(key,dict(states=names,base=training,task=task,control="limited_response",fits=fits))


if __name__=="__main__":
    begin()
    run(sys.argv[1],sys.argv[2])

