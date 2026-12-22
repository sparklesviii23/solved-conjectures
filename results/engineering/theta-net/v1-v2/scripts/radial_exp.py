# (c) 2026 Vlad-Andrei Pomirleanu
"""Validation of a finite geometric response at fixed graph states."""

from pathlib import Path
from dataclasses import replace
from collections import defaultdict
import numpy as np
from theta.model import prepare,forward
from theta.config import Config
from theta.contour_a import filter_axes
from inputs import dataset,read
from evaluation import score_one,class_summary
from omega.runtime import setup
from pilots import begin,record,BASE
from protect import digest
import sys


def tune(key,names):
    o = setup("metal")
    bias = read("protocol/prior.json")["by_task"]["A"]["logit"]
    data = dataset("A")["val"]
    states = {}
    for name in names:
        path = Path(".cache")/(name+".npz")
        if digest(path)!=read(BASE/(name+".json"))["state"]:
            raise ValueError("Invalid state")
        states[name] = o.convert(dict(np.load(path)))
    cfg = replace(Config(),axis_steps=0,radial_strength=0.)
    table = defaultdict(list)
    choices = [(s,r,a,v) for s in (4,8) for r in (4.,6.,10.) for a in (.6,1.)
               for v in (0.,.015,.035,.060)]
    for e in data:
        b = o.convert(prepare(e,"A",cfg))
        for name,w in states.items():
            x = forward(o,w,b,bias,cfg=cfg)["X"]
            table[(0,0.,0.,0.)].append(dict(scores=score_one("A",o.numpy(x),e)))
            for setting in choices:
                s,r,a,t = setting
                c = replace(cfg,axis_steps=s,axis_length=r,axis_strength=a,axis_expansion=t)
                z = filter_axes(o,b,x,c)
                table[setting].append(dict(scores=score_one("A",o.numpy(z),e)))
    grid = []
    for name,rows in table.items():
        stats = class_summary(rows)
        grid.append(dict(values=list(name),summary=stats,merit=stats["agreement"]-.034*stats["rmsd"]))
    for z in sorted(grid,key=lambda r:-r["merit"])[:6]:
        print(z["values"],z["summary"]["rmsd"],z["summary"]["agreement"],flush=True)
    record(key,dict(grid=grid,states=names,coefficients=cfg.axis_rule))


if __name__=="__main__":
    begin()
    tune(sys.argv[1],sys.argv[2:])

