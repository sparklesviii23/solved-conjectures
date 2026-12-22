# (c) 2026 Vlad-Andrei Pomirleanu
"""Synchronized fixed-state validation of relaxed strain projection."""

from pathlib import Path
import numpy as np
from scipy.spatial.distance import cdist
from pilots import begin,record,BASE
from inputs import dataset,read
from theta.model import prepare,forward
from omega.runtime import setup
from protect import digest
import sys


def run(key,name):
    o = setup("metal")
    bias = read("protocol/prior.json")["by_task"]["D"]["logit"]
    path = Path(".cache")/(name+".npz")
    if digest(path)!=read(BASE/(name+".json"))["state"]:
        raise ValueError("Invalid training state")
    w = o.convert(dict(np.load(path)))
    inputs = []
    for e in dataset("D")["val"]:
        b = prepare(e,"D")
        d = o.numpy(forward(o,w,o.convert(b),bias)["d0"]).copy()
        inputs.append((b["starts"],b["prior"],d,cdist(e["X"],e["X"])))
    series = {}
    for rate in (1.,1.35,1.65):
        for mix in (0.,.5,1.):
            for x,raw,d,ref in inputs:
                target = raw+mix*(d-raw)
                for k in range(1,65):
                    diff = x[:,:,None]-x[:,None]
                    t = target/np.sqrt((diff*diff).sum(-1)+1.e-6)
                    x = x+rate*((t[...,None]*diff).mean(2)-x)
                    if k not in (8,12,16,24,32,48,64):
                        continue
                    length = np.linalg.norm(x[:,:,None]-x[:,None],axis=-1)
                    scale = (length*raw).sum((1,2))/(length*length).sum((1,2))
                    out = scale[:,None,None]*length
                    chosen = np.argmin(((out-raw)**2).mean((1,2)))
                    metric = float(np.linalg.norm(out[chosen]-ref)/np.linalg.norm(ref))
                    series.setdefault((k,rate,mix),[]).append(metric)
    table = [dict(steps=k,rate=r,mix=m,mean=float(np.mean(a)),values=a) for (k,r,m),a in series.items()]
    for m in (0.,.5,1.):
        print(m,[(z["steps"],z["rate"],round(z["mean"],7)) for z in sorted(table,key=lambda z:z["mean"])
                 if z["mix"]==m][:5],flush=True)
    record(key,dict(distance_grid=table,training_state=name))


if __name__=="__main__":
    begin()
    run(sys.argv[1],sys.argv[2])
