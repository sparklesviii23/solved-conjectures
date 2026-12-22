# (c) 2026 Vlad-Andrei Pomirleanu
"""Compare training with and without internal fragments at fixed update count."""

import sys,gc,time,json
from pathlib import Path
from dataclasses import asdict,replace
import numpy as np
from omega.runtime import setup,memory
from theta.config import Config
from theta.model import prepare
from theta.training import Solver
from theta.loss import calibration
from pilots import begin,record
from grouping import grouped,split_rows
from inputs import signature
from seal import save_weights
from protect import digest
from segments import intervals,part,choice
from gauge_study import windows
from calibrate_chains import feedback,view,subset
from ribbon_control import learn


def train_state(o,task,train,fold,steps,cfg,folder,fit,lengths,kind,period,seed):
    rows=[(r["key"],e) for r in train for e in r["entries"]]
    data=[e for q,e in rows]
    plan=intervals(task,data,lengths,kind) if period else {k:[] for k,e in rows}
    bias=calibration(data)["logit"]
    solver=Solver(o,bias,seed,cfg)
    rng=np.random.default_rng(seed)
    cache={}
    hist={str(k):0 for k in (0,*lengths)}
    for i in range(steps):
        index=int(rng.integers(len(rows)))
        key,e=rows[index]
        span=choice(index,i,plan,key,period)
        hist[str(span[1] if span else 0)]+=1
        if span:
            e=part(e,span)
        if (key,span) not in cache:
            cache[key,span]=prepare(e,task,cfg,fit)
        lr=.001*min(1.,(i+1)/100)*(.05+.95*(.5+.5*np.cos(np.pi*i/steps)))
        solver.update(o.convert(cache[key,span]),o.array(e["X"]),lr)
    path=folder/(task+str(fold)+".npz")
    w=solver.unravel(solver.ema)
    save_weights(path,{k:o.numpy(v) for k,v in w.items()})
    return w,bias,digest(path),plan,hist


def evaluate(key,task,steps,kind,period,lengths,options=None):
    options=dict(options or {})
    seed=options.pop("seed",0)
    cfg=replace(Config(),**options)
    if type(seed) is not int or seed not in (0,1,2):
        raise ValueError("Training seed")
    o=setup("metal")
    folder=Path(".cache")/key
    folder.mkdir()
    parents=grouped(task)
    probes=windows(task,parents)
    all_rows=parents+grouped(task,"val")
    receipts,items,views=[],[],[]
    for fold in (0,1,2,3,4,-1):
        train,validation=split_rows(all_rows,fold)
        fit=learn(task,train,cfg)
        clock=time.perf_counter()
        w,bias,state,plan,hist=train_state(o,task,train,fold,steps,cfg,folder,fit,lengths,kind,period,seed)
        seconds=time.perf_counter()-clock
        generated={signature(part(r["entries"][0],span),task) for r in train for span in plan[r["key"]]}
        sample=[r for r in probes if r["fold"]==fold]
        if generated&{r["key"] for r in validation+sample}:
            raise ValueError("Repeated interval in held fold")
        receipts.append(dict(task=task,fold=fold,train=[r["key"] for r in train],check=[r["key"] for r in validation],
                        state=state,steps=steps,prior=bias,seconds=seconds,intensity_groups=fit["groups"],
                        intervals=plan,histogram=hist))
        for r in validation+sample:
            b=prepare(r["entries"][0],task,cfg,fit)
            result=feedback(o,task,r,b,cfg,w,bias)
            if r.get("origin")=="window":
                views.append(dict(parent=r["parent"],start=r["start"],result=result))
            else:
                items.append(result)
        print(task,fold,round(seconds,2),hist,len(views),flush=True)
        gc.collect()
        o.xp.clear_cache()
    summary={k:subset([q for q in items if k==("val" if q["fold"]==-1
             else "short" if q["n"]<=85 else "medium")]) for k in ("short","medium","val")}
    test={k:subset([q["result"] for q in views if k==("few" if q["result"]["rigid"]<3 else "many")])
          for k in ("few","many")}
    view(task,"full",dict(summary,**test))
    record(key,dict(grid=kind,steps=steps,base=None,controls=dict(full=asdict(cfg)),
                    tasks={task:dict(full=dict(rows=items,summary=summary))},receipts=receipts,
                    training_intervals=dict(task=task,seed=seed,lengths=lengths,period=period,windows=views,summary=test),
                    peak=int(memory(o))))


if __name__=="__main__":
    begin()
    args=sys.argv[6:]
    options=json.loads(args.pop()) if args and args[-1].startswith("{") else {}
    evaluate(sys.argv[1],sys.argv[2],int(sys.argv[3]),sys.argv[4],int(sys.argv[5]),tuple(map(int,args)),options)

