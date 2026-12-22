# (c) 2026 Vlad-Andrei Pomirleanu
"""Paired bond and covariance response on validation structures."""

from pathlib import Path
from dataclasses import replace
from collections import defaultdict
import sys
import numpy as np
from inputs import dataset,read
from protect import digest
from omega.runtime import setup
from theta.model import prepare,forward
from theta.config import Config
from pilots import begin,record,BASE


def settings(mode):
    base = dict(a=0.,b=0.,h=0.,angle=0.,scale=1.,steps=12,blend=.35)
    result = [base]
    if mode=="isotropic":
        for a in (-.08,.04,.08,.12,.16,.22,.28):
            for b in (0.,.10,.20,.30,.40):
                result.append(dict(base,a=a,b=b,steps=16))
    elif mode=="balanced":
        for a,b in ((0.,0.),(.08,.2),(.04,.18),(.12,.28),(-.045,.0)):
            for steps in (6,9,12,16,24):
                for blend in (.35,.60,.85,1.):
                    result.append(dict(base,a=a,b=b,steps=steps,blend=blend))
    elif mode=="angular":
        for a,b in ((0.,0.),(.12,.20),(.16,.20),(.20,.30)):
            for h in (.0,.2,.4):
                for weight in (.0,.04,.10,.25,.5):
                    result.append(dict(base,a=a,b=b,h=h,angle=weight,steps=20))
    elif mode=="length":
        for a,b in ((0.,0.),(.12,.20),(.16,.20),(.20,.30)):
            for steps in (8,12,16,24):
                for blend in (.35,.60,.85,1.):
                    result.append(dict(base,a=a,b=b,steps=steps,blend=blend))
    else:
        raise ValueError(mode)
    return result


def responses(batch,setting):
    x,d0,chemical,bond,heavy,ideal,angle,y = map(np.stack,zip(*batch,strict=True))
    a,b,h,rate,scale,steps,blend = (setting[k] for k in ("a","b","h","angle","scale","steps","blend"))
    x = x-x.mean(1,keepdims=True)
    cov = x.swapaxes(1,2)@x/((x*x).sum((1,2),keepdims=True)+1.e-6)
    x = (1.-a)*x + b*(x@cov)
    if h:
        x = x*(1.-h*(1.-heavy[:,:,None]))
    target = d0 + blend*(chemical-d0)
    degree = bond.sum(2,keepdims=True)
    for it in range(steps):
        val = rate if it<steps//2 else 0.
        weight = bond + val*angle
        inv = .82/np.maximum(weight.sum(2,keepdims=True),1.)
        delta = x[:,:,None]-x[:,None]
        length = np.sqrt((delta*delta).sum(-1)+1.e-6)
        drive = (bond*target + val*angle*(scale*ideal))/length - weight
        x = x+inv*(drive[...,None]*delta).sum(2)
    x = x-x.mean(1,keepdims=True)
    y = y-y.mean(1,keepdims=True)
    u,_,v = np.linalg.svd(x.swapaxes(1,2)@y)
    u[:,:,2] *= np.linalg.det(u@v)[:,None]
    error = x@(u@v)-y
    rmsd = np.sqrt((error*error).sum(2).mean(1))
    diff = np.abs(np.linalg.norm(x[:,:,None]-x[:,None],axis=-1)-np.linalg.norm(y[:,:,None]-y[:,None],axis=-1))
    bond_mae = (bond*diff).sum((1,2))/degree.sum((1,2))
    return np.stack((rmsd,bond_mae),1)


def run(key,mode,names):
    o = setup("metal")
    task = "R2"
    cases = dataset(task)["val"]
    bias = read("protocol/prior.json")["by_task"][task]["logit"]
    batches = defaultdict(list)
    cfg = replace(Config(),bond_rule=(),bond_steps=0,bond_shrink=0.,bond_response=0.)
    for name in names:
        path = Path(".cache")/(name+".npz")
        if digest(path)!=read(BASE/(name+".json"))["state"]:
            raise ValueError("Invalid training state")
        w = o.convert(dict(np.load(path)))
        for e in cases:
            b = prepare(e,task,cfg)
            q = forward(o,w,o.convert(b),bias,cfg=cfg)
            bond = b["bond"].astype("f")
            angular = ((bond@bond>0) & (~b["bond"]) & (~np.eye(len(bond),dtype=bool)))
            batches[(name,len(bond))].append((
                o.numpy(q["X"]),o.numpy(q["d0"]),b["covalent"],bond,
                (1.-e["feats"][:,0]).astype("f"),b["prior"],angular.astype("f"),e["X"].astype("f")
            ))
    results = []
    for p in settings(mode):
        values = {k:np.concatenate([responses(batch,p) for (ref,n),batch in batches.items() if ref==k])
                  for k in names}
        overall = np.concatenate(list(values.values())).astype(float)
        rmsd,bond = overall.mean(0)
        if not results:
            reference = overall.copy()
        results.append(dict(settings=p,rmsd=rmsd,bond=bond,
                            by_state={k:x.astype(float).mean(0).tolist() for k,x in values.items()},
                            standard_error=((overall-reference).std(0,ddof=1)/np.sqrt(len(overall))).tolist()))
    for r in [results[0]]+sorted(results,key=lambda z:z["rmsd"]+1.5*z["bond"])[:6]:
        print(r["settings"],r["rmsd"],r["bond"],flush=True)
    record(key,dict(grid=results,mode=mode,states=names,count=len(cases),task=task))


if __name__=="__main__":
    begin()
    run(sys.argv[1],sys.argv[2],sys.argv[3:])
