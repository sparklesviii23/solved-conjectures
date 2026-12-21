# (c) 2026 Vlad-Andrei Pomirleanu
"""One live section per process. Report all three synchronized samples after warmup."""
from statistics import median
from time import perf_counter_ns as tick
import numpy as np
from omega import guards
from omega.runtime import reset_peak,memory
from theta3.folded import Section,SEED
from theta3.long_ribbon import fold
from theta3.training import Solver
from inputs import AUTHOR,read
from storage import array_digest,signature,save_weights
from trials import environment
from words import planted

MULTI=(32768,1048576,10485760)
COUNT=3

def average(samples,fields):
    return {f:median([a[f] for a in samples]) for f in fields}

def allocated(o,s):
    return int(memory(o))+int(s.report["device_bytes"])

def inference(o,n,ane=False,replay=False):
    tr=Solver(o,-1.,0)
    rank=64 if n<=1048576 else 16
    reset_peak(o)
    start=tick()
    samples=[]
    first=None
    with Section(n,train=False,rank=rank) as s:
        if ane:s.pointwise()
        setup=tick()-start
        for run in range(1 if replay else COUNT+1):
            o.sync()
            start=tick()
            s.prepare()
            split=tick()
            x=s.forward(tr,ane)
            o.sync()
            end=tick()
            sha=array_digest(x)
            if first is None:first=sha
            if sha!=first:raise ArithmeticError("Forward digest")
            r=dict(author=AUTHOR,rep=run,prep_ns=split-start,forward_ns=end-split,
                   gross_ns=end-start,finite=n,coordinates=sha,active_bytes=allocated(o,s),
                   telemetry=dict(author=AUTHOR,**s.report))
            guards.charge()
            if run:samples.append(r)
            else:warm=r
        record=guards.receipt()
        if replay:return first
        return dict(author=AUTHOR,n=n,tiles=s.tiles,rank=rank,ane=ane,arena_setup_ns=setup,warmup=warm,
                    samples=samples,coordinates=first,finite=n,repeat_mismatches=0,
                    active_bytes=max(a["active_bytes"] for a in [warm,*samples]),
                    memory=record,**average(samples,("prep_ns","forward_ns","gross_ns")))

def optimize(o,n):
    tr=Solver(o,-1.,0)
    reset_peak(o)
    start=tick()
    samples=[]
    with Section(n,train=True) as s:
        setup=tick()-start
        target=array_digest(s.goal)
        for run in range(COUNT+1):
            o.sync()
            start=tick()
            s.prepare()
            split=tick()
            cost=s.update(tr)
            o.sync(cost)
            update=tick()
            state=tr.readout()
            o.sync(state)
            end=tick()
            o.finite(state)
            r=dict(author=AUTHOR,rep=run,prep_ns=split-start,optimizer_ns=update-split,readout_ns=end-update,
                   step_ns=end-split,gross_ns=end-start,finite=n,loss=float(cost.item()),
                   coordinates=array_digest(s.out),active_bytes=allocated(o,s),
                   weights=array_digest(o.numpy(tr.w)),cotangent=array_digest(s.bar),
                   telemetry=dict(author=AUTHOR,**s.report))
            guards.charge()
            if run:samples.append(r)
            else:warm=r
        if len(set(q["weights"] for q in [warm,*samples]))!=COUNT+1:raise ArithmeticError("No learning")
        record=guards.receipt()
        return dict(author=AUTHOR,n=n,tiles=s.tiles,rank=64,target=target,setup_ns=setup,
                    params=tr.params,warmup=warm,samples=samples,steps=tr.step,
                    active_bytes=max(a["active_bytes"] for a in [warm,*samples]),
                    memory=record,**average(samples,("prep_ns","optimizer_ns","step_ns","readout_ns","gross_ns")))

def scale(o,n,ane):
    r=dict(author=AUTHOR,n=n,seed=SEED,platform=environment(o),forward=inference(o,n))
    if n<=1048576:r["training"]=optimize(o,n)
    if ane and n in MULTI:r["heterogeneous"]=inference(o,n,True)
    return r

def ribbon(o,n,folder=None,replay=False):
    reset_peak(o)
    letters=planted(n)["feats"].argmax(1)
    tr=Solver(o,-4.,0)
    samples=[]
    first=None
    start=tick()
    with Section(n,train=False,ribbon=True) as s:
        setup=tick()-start
        for rep in range(1 if replay else COUNT+1):
            o.sync()
            a=tick()
            y=fold(s,tr,letters)
            o.sync()
            elapsed=tick()-a
            z=signature(y)
            if first is None:first=z
            if first!=z:raise ArithmeticError("Four-sheet replay")
            r=dict(author=AUTHOR,rep=rep,fold_ns=elapsed,digest=z,active_bytes=allocated(o,s),
                   telemetry=dict(author=AUTHOR,**s.report))
            if rep:samples.append(r)
            else:warm=r
        if replay:return first
        if folder is not None:save_weights(folder/"ribbon.npz",y)
        m=y["mates"]
        left=int(np.sum(m[:18]==n-55-np.arange(18)))
        right=int(np.sum(m[-15:]==n-40-np.arange(15)))
        return dict(author=AUTHOR,n=n,seed=42,platform=environment(o),first=left,last=right,
                    recovered=(left+right)/33,coordinates=array_digest(y["X"]),letters=array_digest(letters),
                    active_bytes=max(a["active_bytes"] for a in [warm,*samples]),
                    setup_ns=setup,fold_ns=median(a["fold_ns"] for a in samples),warmup=warm,
                    samples=samples,digest=first,finite=n,energy=y["E"].tolist(),
                    chosen=int(y["E"].argmin()),memory=guards.receipt(),collisions=y["collisions"].tolist())
