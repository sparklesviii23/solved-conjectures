# (c) 2026 Vlad-Andrei Pomirleanu
"""Three-engine finite-state comparison on an earlier problematic update."""
from pathlib import Path
import numpy as np
from compare import ENGINES,capture
from omega.runtime import setup
from omega.parity import compare
from inputs import dataset,read
from pilots import begin,record,BASE
from theta.model import preprocess
from theta.loss import calibration
from theta.training import Solver
from protect import digest
import sys


def measures(base,path,repeat=1):
    ref=read(BASE/(base+".json"))
    task=ref["task"]
    if digest(path)!=ref["state"]:raise ValueError("Invalid training state")
    w=dict(np.load(path,allow_pickle=False))
    train=dataset(task)["train"]
    e=train[ref["training_failure"]["index"]]
    prior=calibration(train)["logit"]
    arrays={}
    for eng in ENGINES:
        o=setup(eng)
        b=preprocess(o,e,task)
        y=o.array(e["X"])
        arrays[eng]=capture(o,b,w,y,prior)
        from compare import signature
        for _ in range(1,repeat):
            if signature(capture(o,b,w,y,prior))!=signature(arrays[eng]):
                raise ValueError("Unstable finite state")
        if eng=="metal":
            s=Solver(o,prior,0)
            from theta.training import flat
            s.w=flat(o,o.convert({k:w[k] for k in s.sizes}))
            val,g=s.compiled_step(b,y)
            o.finite(val,g)
            print("Compiled finite",float(val.item()),flush=True)
    stats=[]
    for a in ENGINES:
        for b in ENGINES:
            if a==b:continue
            table=compare(arrays[a],arrays[b])
            x=table["outputs"]
            y=table["gradients"]
            print(a,b,max(x,key=x.get),max(x.values()),max(y,key=y.get),max(y.values()),flush=True)
            stats.append(dict(engines=[a,b],outputs=x,gradients=y,passed=table["pass_strict"]))
    return dict(training_failure_control=base,task=task,derivatives=stats,state=ref["state"])


def study(name,base):
    record(name,measures(base,Path(".cache")/(base+".npz")))


if __name__=="__main__":
    begin()
    study(*sys.argv[1:3])

