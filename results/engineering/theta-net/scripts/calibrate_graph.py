# (c) 2026 Vlad-Andrei Pomirleanu
"""Synchronized development clocks with paired fixed-weight geometric interventions."""

from dataclasses import replace,asdict
from pathlib import Path
import numpy as np
import sys,time
from pilots import begin,record
from inputs import dataset
from omega.runtime import setup,info,memory
from theta.model import prepare,forward
from theta.config import Config
from theta.loss import calibration
from theta.training import Solver
from evaluation import score_one,class_summary
from seal import save_weights
from protect import digest


def evaluate(o,cfg,examples,blocks,w,bias,task):
    values = []
    for ex,b in zip(examples,blocks,strict=True):
        out = forward(o,w,b,bias,cfg=cfg)
        row = score_one(task,o.numpy(out["X"]),ex)
        values.append(dict(scores=row))
    return class_summary(values)


def merit(task,r):
    if task == "A":
        return r["agreement"]-.034*r["rmsd"]
    if task == "R2":
        return -r["rmsd"]-4*r["bond"]
    return -r["dist"]


def run(name,task,seconds,seed,decay,tether,alpha,horizon=None,relax=0.,tail=.015,peak=None):
    o = setup("metal")
    cfg = replace(Config(),decay=decay,tether=tether,alpha=alpha)
    data = dataset(task)
    examples, val = data["train"], data["val"]
    bias = calibration(examples)["logit"]
    solver = Solver(o,bias,seed,cfg)
    blocks = [prepare(ex,task,cfg) for ex in examples]
    validation = [o.convert(prepare(ex,task,cfg)) for ex in val]
    rng = np.random.default_rng(seed)
    trace,grid,times = [],[],[]
    best = None
    clock = time.perf_counter_ns
    budget = int(seconds*1.e9)
    total = last = 0
    duration = budget if horizon is None else round(horizon*1.e9)
    from local_trial import rate
    optimization = dict(warmup_steps=100,peak_rate=.001,final_fraction=.05,
                        relax_A=relax,tail_A=tail)
    if task=="D":
        optimization.update(peak_D=.0002 if peak is None else peak,relax_D=relax,tail_D=tail)
    while total<budget:
        i = int(rng.integers(len(examples)))
        lr = rate(len(times)+1,total,duration,optimization,task)
        t = clock()
        loss = solver.update(o.convert(blocks[i]),o.array(examples[i]["X"]),lr)
        o.sync(loss)
        dt = clock()-t
        total += dt
        times.append(dt)
        if total-last >= min((12 if task=="A" else 45)*10**9,budget//4) or total>=budget:
            last = total
            w = solver.unravel(solver.ema)
            row = evaluate(o,cfg,val,validation,w,bias,task)
            value = merit(task,row)
            trace.append(dict(step=len(times),ns=total,metrics=row,selection=value))
            print(name,len(times),round(total/1.e9,2),round(total/len(times)/1.e6,3),
                  {k:round(v,7) for k,v in row.items() if k in ("rmsd","agreement","bond","dist")}, flush=True)
            if best is None or value > high:
                best,at,high = w,len(times),value
    path = Path(".cache")/(name+".npz")
    save_weights(path,{k:o.numpy(v) for k,v in best.items()})
    if task == "A":
        variants = [dict(tether=t,alpha=a) for t in (.16,.20,.24) for a in (0.,.015,.03,.075,.12)]
    elif task == "R2":
        variants = [dict(bond_steps=t) for t in (6,8,10,12,16,24,32)]
    else:
        variants = [{}]
    for v in variants:
        alt = replace(cfg,**v)
        metrics = evaluate(o,alt,val,validation,best,bias,task)
        grid.append(dict(control=v,metrics=metrics,selection=merit(task,metrics)))
    print("Selected",at,max(grid,key=lambda item:item["selection"]),flush=True)
    record(name,dict(task=task,device=info(o),config=asdict(cfg),optimizer=optimization,seed=seed,trace=trace,
                     grid=grid,ns=total,steps=len(times),per_step_ms=total/len(times)*1.e-6,
                     quantiles_ms=(np.percentile(times,[10,50,90])*1.e-6).tolist(),budget_ns=budget,horizon_ns=duration,
                     selected=at,peak=int(memory(o)),state=digest(path)))


if __name__=="__main__":
    begin()
    run(sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),*map(float,sys.argv[5:12]))

