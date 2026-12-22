# (c) 2026 Vlad-Andrei Pomirleanu
"""Orthogonally equivariant response of graph coordinates to axis corrections."""

from pathlib import Path
from dataclasses import replace
import numpy as np
from theta.model import prepare,forward
from theta.config import Config
from inputs import dataset,read
from evaluation import score_one,class_summary
from omega.runtime import setup
from pilots import begin,record,BASE
from protect import digest
import sys


def basis(x,b):
    x = x.astype(float)-x.astype(float).mean(0)
    z = b["initial"].astype(float)
    z -= z.mean(0)
    g = x.T@x
    c = g/np.trace(g)
    axis = [z[:,j:j+1]@((z[:,j:j+1].T@x)/(z[:,j]@z[:,j])) for j in range(3)]
    p = sum(axis)
    ratio = np.log(len(x)/128.)
    radius = np.sqrt((x*x).sum()/(z*z).sum())-1.
    local = np.diff(x,axis=0)
    flow = np.pad(local,((0,1),(0,0)))-np.pad(local,((1,0),(0,0)))
    return np.stack((x,x@c,x@c@c,p,*axis[:2],x*ratio,x*radius,flow,flow*ratio,p*radius),-1)


def fit(rows,cols,penalty,rounds=8):
    theta = np.zeros(cols)
    for _ in range(rounds):
        lhs = np.zeros((cols,cols))
        rhs = np.zeros(cols)
        for e,z in rows:
            x = z[...,0]
            m = z[...,:cols]
            y = e["X"].astype(float)
            y -= y.mean(0)
            q = x + m@theta
            u,_,v = np.linalg.svd(y.T@q)
            diff = y@u@v-x
            r = np.linalg.norm(diff-m@theta)/np.sqrt(len(x))
            weights = m.reshape(-1,cols)
            lhs += weights.T@weights/(len(x)*r)
            rhs += weights.T@diff.ravel()/(len(x)*r)
        theta = np.linalg.solve(lhs+penalty*len(rows)*np.eye(cols),rhs)
    return theta


def score(rows,theta):
    summary = []
    strata = {j:[] for j in (64,128,256)}
    for e,z in rows:
        x = z[...,0]+z[...,:len(theta)]@theta
        result = dict(scores=score_one("A",x,e))
        summary.append(result)
        strata[len(x)].append(result)
    return dict(pooled=class_summary(summary),strata={k:class_summary(v) for k,v in strata.items()})


def run(key,names):
    o = setup("metal")
    bias = read("protocol/prior.json")["by_task"]["A"]["logit"]
    data = dataset("A")
    cfg = replace(Config(),alpha=.015,tether=.22)
    samples = {}
    for name in names:
        path = Path(".cache")/(name+".npz")
        if digest(path)!=read(BASE/(name+".json"))["state"]:
            raise ValueError("Invalid state")
        samples[name] = dict(weights=o.convert(dict(np.load(path))),train=[],val=[])
    for split,rows in data.items():
        for e in rows:
            b = prepare(e,"A",cfg)
            ob = o.convert(b)
            for k,case in samples.items():
                x = o.numpy(forward(o,case["weights"],ob,bias,cfg=cfg)["X"])
                case[split].append((e,basis(x,b)))
    trials = []
    for cols in (0,1,3,6,8,11):
        for penalty in ((.1,1.,10.) if cols else (0.,)):
            train = [row for obj in samples.values() for row in obj["train"]]
            coeff = fit(train,cols,penalty) if cols else np.zeros(0)
            item = dict(dimension=cols,penalty=penalty,coefficients=coeff.tolist(),
                        validation={k:score(obj["val"],coeff) for k,obj in samples.items()})
            print(cols,penalty,[(k,round(v["pooled"]["rmsd"],5),round(v["pooled"]["agreement"],5))
                 for k,v in item["validation"].items()],flush=True)
            trials.append(item)
    record(key,dict(states=names,axis_analysis=trials,alpha=cfg.alpha,tether=cfg.tether))


if __name__=="__main__":
    begin()
    run(sys.argv[1],sys.argv[2:])

