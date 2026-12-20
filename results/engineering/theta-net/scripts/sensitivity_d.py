# (c) 2026 Vlad-Andrei Pomirleanu
"""Measure sensitivity to high-amplitude D projections across three engines."""
import sys
import numpy as np
from pathlib import Path
from dataclasses import replace
from inspect_state import ENGINES,capture,setup,compare,read,begin,BASE,digest,dataset,calibration,record
from theta.model import preprocess
from theta.config import Config


def condition(name,base):
    sample=read(BASE/(base+".json"))
    task=sample["task"]
    path=Path(".cache")/(base+".npz")
    if digest(path)!=sample["state"]:raise ValueError("Invalid training state")
    w=dict(np.load(path,allow_pickle=False))
    train=dataset(task)["train"]
    e=train[sample["training_failure"]["index"]]
    prior=calibration(train)["logit"]
    trials=[]
    for coeff in ((),Config().spectral_rule):
        for gain,radius in ((1.,0.),(.85,0.),(.5,0.),(.25,0.),(.125,0.),(1.,4.),(1.,2.),(1.,1.),(1.,.5),(.5,1.)):
            c=replace(Config(),spectral_rule=coeff,stress_gain=gain,stress_radius=radius)
            arrays={}
            for eng in ENGINES:
                o=setup(eng)
                b=preprocess(o,e,task,c)
                y=o.array(e["X"])
                arrays[eng]=capture(o,b,w,y,prior,cfg=c)
            stats=[]
            for a in ENGINES:
                for b in ENGINES:
                    if a==b:continue
                    table=compare(arrays[a],arrays[b])
                    x=table["outputs"]
                    y=table["gradients"]
                    stats.append(dict(pair=[a,b],outputs=x,gradients=y,passed=table["pass_strict"]))
            h=max((v,k) for s in stats for k,v in s["gradients"].items())
            j=max((v,k) for s in stats for k,v in s["outputs"].items())
            print(len(coeff),gain,radius,h,j,flush=True)
            trials.append(dict(case="D",coefficients=len(coeff),gain=gain,radius=radius,metrics=stats))
    record(name,dict(training_failure_control=base,task=task,trials=trials,state=sample["state"]))


if __name__=="__main__":
    begin()
    condition(*sys.argv[1:3])

