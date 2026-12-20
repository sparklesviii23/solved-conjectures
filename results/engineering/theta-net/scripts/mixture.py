# (c) 2026 Vlad-Andrei Pomirleanu
"""Combine a uniform input fit with a fit weighted by symbol diversity."""

from dataclasses import replace,asdict
from pathlib import Path
import numpy as np
import sys,time,gc
from pilots import begin,BASE,record
from inputs import read
from theta.model import prepare,trunk,geometry
from theta.config import Config
from calibrate_chains import feedback,subset,view
from grouping import grouped,split_rows
from response_study import sample,expand
from ribbon_control import learn
from protect import digest
from omega.runtime import setup,memory
from concentration import parameters

WIDE = ["surface","partition","triplet"]


def controls():
    options = dict(full=(1.5,0.,1.))
    for base,wide in ((.0,4.),(.375,3.),(.75,2.),(1.125,1.),(1.5,1.),
                      (1.5,2.),(.75,3.),(.0,2.),(1.5,0.)):
        for coupling in (.5,1.,1.5):
            if (base,wide,coupling)!=options["full"]:
                options[f"{base}_{wide}_{coupling}"] = base,wide,coupling
    return options


def score(o,task,row,w,bias,cfg,control,param,opts):
    b=prepare(row["entries"][0],task,cfg,control)
    ob=o.convert(b)
    s,site,raw=trunk(o,w,ob,cfg)
    v=sample(row,b,cfg)
    i,j=v["src"],v["dst"]
    label=v["hits"].astype(float)
    ref=(v["feature"]@param[("raw",None,False)])
    ref=ref-ref.mean()
    new=(expand(v,WIDE)@param[("wide",2.,True)])
    new=new-new.mean()
    table={}
    for t,(a,g,k) in opts.items():
        shift=a*ref+g*new-cfg.intensity*ref
        intensity=b["intensity"].copy()
        intensity[i,j]+=shift
        intensity[j,i]+=shift
        change=dict(intensity=intensity,neural_score=k*b["neural_score"])
        out=geometry(o,w,dict(ob,**o.convert(change)),s,site,raw,bias,False,cfg,False)
        values=feedback(o,task,row,dict(b,**change),cfg,w,bias,out)
        z=(intensity[i,j]+change["neural_score"]*o.numpy(out["log_ratio"])[i,j]).astype(float)
        for temperature in (.2,1.):
            logit=temperature*z
            h=logit-np.logaddexp.reduce(logit)+np.log(len(z))
            values[str(temperature)]=None if label.sum()==0 else float((label@h)/label.sum())
        table[t]=values
    return table



def run(key,training,tasks):
    o=setup("metal")
    ref=read(BASE/(training+".json"))
    original={k:tuple(v) if type(v)==list else v for k,v in ref["controls"]["full"].items()}
    cfg=replace(Config(),**original)
    cfg=replace(cfg,wide_correction=False,short_angle_weight=.01,local_raw_weight=.18)
    opts=controls()
    bases={"raw":[],"wide":WIDE}
    choices={"first":("raw",None,False,1.5),"second":("wide",2.,True,4.)}
    summary,receipts={},[]
    for task in tasks:
        rows=[r for k in ("train","val") for r in grouped(task,k)]
        responses={k:[] for k in opts}
        for fold in (0,1,2,3,4,-1):
            t=time.perf_counter()
            train,validation=split_rows(rows,fold)
            info,=[v for v in ref["receipts"] if v["task"]==task and v["fold"]==fold]
            path=Path(".cache")/training/(task+str(fold)+".npz")
            if info["train"]!=[r["key"] for r in train] or digest(path)!=info["state"]:
                raise ValueError("Different training states")
            w=o.convert(dict(np.load(path)))
            fit=learn(task,train,cfg)
            param={short:parameters(task,train,cfg,fit,short,choices,bases) for short in
                   (True,False) if any((q["n"]<=85)==short for q in validation)}
            receipts.append(info)
            for q in validation:
                tab=score(o,task,q,w,info["prior"],cfg,fit,param[q["n"]<=85],opts)
                for label,row in tab.items():
                    responses[label].append(row)
            gc.collect()
            print(task,fold,"scored",round(time.perf_counter()-t,2),flush=True)
        tables = {}
        for label,items in responses.items():
            pooled = {k:subset([q for q in items if k==("val" if q["fold"]==-1
                      else "short" if q["n"]<=85 else "medium")]) for k in ("short","medium","val")}
            tables[label] = dict(rows=items,summary=pooled)
            view(task,label,pooled)
        summary[task]=tables
    record(key,dict(grid="mixture",steps=ref["steps"],base=training,config=asdict(cfg),controls=opts,
                    tasks=summary,receipts=receipts,peak=int(memory(o))))


if __name__=="__main__":
    begin()
    run(sys.argv[1],sys.argv[2],sys.argv[3:] or ("R1","Scratch"))

