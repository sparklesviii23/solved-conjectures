# (c) 2026 Vlad-Andrei Pomirleanu
"""Paired terminal bond projections at fixed, independently stored training states."""

from dataclasses import replace
from calibrate_graph import evaluate,merit
from inputs import dataset,read
from theta.model import prepare
from theta.config import Config
from omega.runtime import setup
from pilots import begin,record
from protect import digest
from pathlib import Path
import numpy as np
import sys


def run(key,names):
    o = setup("metal")
    bias = read("protocol/prior.json")["by_task"]["R2"]["logit"]
    val = dataset("R2")["val"]
    blocks = [o.convert(prepare(e,"R2")) for e in val]
    table = {}
    for name in names:
        path = Path(".cache")/(name+".npz")
        if digest(path)!=read(Path("results/development")/(name+".json"))["state"]:
            raise ValueError("Invalid state")
        w = o.convert(dict(np.load(path)))
        rows = []
        for t in (0.,.25,.5,.75,1.):
            for steps in (12,24,32):
                cfg = replace(Config(),bond_steps=steps,bond_blend=t)
                m = evaluate(o,cfg,val,blocks,w,bias,"R2")
                rows.append(dict(blend=t,steps=steps,metrics=m,merit=merit("R2",m)))
                print(name,t,steps,round(m["rmsd"],7),round(m["bond"],7),flush=True)
        table[name] = rows
    record(key,dict(bond_grid=table))


if __name__=="__main__":
    begin()
    run(sys.argv[1],sys.argv[2:])

