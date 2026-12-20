# (c) 2026 Vlad-Andrei Pomirleanu
"""Screened graph-axis updates, measured only on the validation partition."""

from pathlib import Path
from dataclasses import replace
from scipy.linalg import solve
from scipy.spatial.distance import cdist
from collections import defaultdict
import numpy as np
from theta.model import prepare,forward
from theta.config import Config
from inputs import dataset,read
from evaluation import score_one,class_summary
from omega.runtime import setup
from pilots import begin,record,BASE
from protect import digest
from axis_study import basis
import sys


def observations(key,cfg,o):
    doc = read(BASE/(key+".json"))
    bias = read("protocol/prior.json")["by_task"]["A"]["logit"]
    data = dataset("A")["val"]
    states = {}
    for name in doc["states"]:
        path = Path(".cache")/(name+".npz")
        if digest(path)!=read(BASE/(name+".json"))["state"]:
            raise ValueError("Invalid state")
        states[name] = o.convert(dict(np.load(path)))
    for e in data:
        b = prepare(e,"A",cfg)
        ob = o.convert(b)
        x = [o.numpy(forward(o,w,ob,bias,cfg=cfg)["X"]).copy() for w in states.values()]
        yield e,b,x


def smooth(dx,weight,t):
    if t==0.:
        return np.asarray(dx)
    A = np.diag(weight.sum(1)+1./t)-weight
    z = np.column_stack(dx)
    u = solve(A,z/t,assume_a="pos")
    return np.stack(np.split(u,len(dx),axis=1))


def improve(x,target,mask,steps):
    y = x.copy()
    for _ in range(steps):
        d = np.sqrt(cdist(y,y,"sqeuclidean")+.64)
        w = mask*(target/d-1.)
        y += (w.sum(1)[:,None]*y-w@y)
    return y


def tune(key,inputs,mode):
    o = setup("metal")
    cfg = replace(Config(),alpha=.015,tether=.22)
    doc = read(BASE/(inputs+".json"))
    theta = np.array(next(q["coefficients"] for q in doc["axis_analysis"] if q["dimension"]==6 and q["penalty"]==.1))
    table = defaultdict(list)
    for e,b,x in observations(inputs,cfg,o):
        x = np.stack(x).astype(float)
        dx = np.stack([basis(y,b)[...,:6]@theta for y in x])
        w,d,inv = b["span"]
        base = np.array([np.sqrt(cdist(y,y,"sqeuclidean")+.64) for y in x])
        chain = b["bond"].astype(float)
        if mode=="smooth":
            for extra in (0.,.25,1.):
                weight = chain+extra*w
                for t in (0.,1.,4.,16.,64.,256.):
                    if extra and t==0.:continue
                    delta = smooth(list(dx),weight,t)
                    for a in (.25,.5,.75,1.):
                        name = (extra,t,a)
                        for y in x+a*delta:
                            table[name].append(dict(scores=score_one("A",y,e)))
        else:
            for t in (0.,4.,64.):
                delta = smooth(list(dx),chain,t)
                for k,ref in enumerate(base):
                    for mode_ in ("near","span","long","bond"):
                        gauss = np.exp(-(ref/(6. if mode_=="near" else 10.))**2)
                        weight = gauss if mode_ in ("near","long") else chain if mode_=="bond" else w
                        weight = weight+4*chain if mode_ in ("near","long") else weight
                        den = np.maximum(weight.sum(1)[None,:],weight.sum(1)[:,None])
                        mask = .87*weight/(1.e-6+den)
                        for a in (.4,.75):
                            y = x[k]+a*delta[k]
                            for step in (2,4,8):
                                y = improve(y,ref,mask,2 if step<8 else 4)
                                table[(t,mode_,a,step)].append(dict(scores=score_one("A",y,e)))
    grid = []
    for name,rows in table.items():
        stats = class_summary(rows)
        grid.append(dict(values=list(name),summary=stats,merit=stats["agreement"]-.034*stats["rmsd"]))
    for z in sorted(grid,key=lambda r:-r["merit"])[:6]:
        print(z["values"],z["summary"]["rmsd"],z["summary"]["agreement"],flush=True)
    record(key,dict(grid=grid,mode=mode,axes=inputs,coefficients=theta.tolist()))


if __name__=="__main__":
    begin()
    tune(sys.argv[1],sys.argv[2],sys.argv[3])

