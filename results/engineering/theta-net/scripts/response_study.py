# (c) 2026 Vlad-Andrei Pomirleanu
"""Test additional local and ensemble contact fields with fixed grouped training states."""

from dataclasses import replace,asdict
from pathlib import Path
import numpy as np
import sys,time,gc
from pilots import begin,BASE,record
from inputs import read
from theta.model import prepare,trunk,geometry
from theta.holonomy import propose
from theta.config import Config
from theta.contact_prior import design
from theta.contact_basis import blocks
from calibrate_chains import feedback,subset,view
from grouping import grouped,split_rows,truth
from contact_control import fit
from ribbon_control import learn
from protect import digest
from omega.runtime import setup,memory


def sample(row,b,cfg):
    i,j = np.nonzero(np.triu(b["active"],12))
    v = propose(row["entries"][0]["feats"][:,:4].argmax(1),cfg)
    x,y = b["initial"],b["other"]
    raw,_ = design(v,x,y,i,j)
    fields = blocks(v,x,y,i,j)
    return dict(feature=raw,fields=fields,src=i,dst=j,hits=truth(row["entries"])[i,j].astype("f"))


def settings():
    return {"full":[],"partition":["partition"],"surface":["surface"],
            "triplet":["triplet"],"mixed":["surface","partition"],
            "combined":["surface","partition","triplet"]}


def expand(s,names):
    if not names:
        return s["feature"]
    return np.column_stack((s["feature"],*(s["fields"][t] for t in names)))


def parameters(task,train,cfg,control,short,options):
    wide=cfg.short_read_all if short else cfg.read_all
    shape=tuple(control["shape"])
    base=replace(cfg,short_shape=shape,medium_shape=shape,
                 short_read_all=wide,read_all=wide,ribbon_fit=False)
    sample_set=[]
    for r in train:
        obs=prepare(r["entries"][0],task,base)
        live=sample(r,obs,base)
        if live["hits"].sum():
            sample_set.append(live)
    key="short" if short else "medium"
    result={}
    for t,basis in options.items():
        choice = [dict(feature=expand(q,basis),hits=q["hits"]) for q in sample_set]
        cols = choice[0]["feature"].shape[-1]
        est = fit(choice,cols,control["ridge"][key])
        if not basis and not np.array_equal(est,np.asarray(control["coefficients"][key],"f")):
            raise ValueError("Reference coefficient fit")
        result[t]=est
        del choice
    return result


def score(o,task,row,w,bias,cfg,control,param,opts):
    b=prepare(row["entries"][0],task,cfg,control)
    ob=o.convert(b)
    s,site,raw=trunk(o,w,ob,cfg)
    v=sample(row,b,cfg)
    i,j=v["src"],v["dst"]
    label=v["hits"].astype(float)
    ref=(v["feature"]@param["full"])
    ref=ref-ref.mean()
    table={}
    for t,basis in opts.items():
        a=expand(v,basis)@param[t]
        a-=a.mean()
        change=cfg.intensity*(a-ref)
        intensity=b["intensity"].copy()
        intensity[i,j]+=change
        intensity[j,i]+=change
        alt=dict(b,intensity=intensity)
        out=geometry(o,w,dict(ob,intensity=o.array(intensity)),s,site,raw,bias,False,cfg,False)
        values=feedback(o,task,row,alt,cfg,w,bias,out)
        z=a.astype(float)
        score=z-np.logaddexp.reduce(z)+np.log(len(z))
        values["log_gain"]=None if label.sum()==0 else float((label@score)/label.sum())
        values["coefficients"]=len(param[t])
        table[t]=values
    return table


def run(key,training,tasks):
    o=setup("metal")
    cfg=replace(Config(),wide_correction=False,short_angle_weight=.01,local_raw_weight=.18)
    ref=read(BASE/(training+".json"))
    opts=settings()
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
            param={short:parameters(task,train,cfg,fit,short,opts) for short in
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
    record(key,dict(grid="basis",steps=ref["steps"],base=training,config=asdict(cfg),controls=opts,
                    tasks=summary,receipts=receipts,peak=int(memory(o))))


if __name__=="__main__":
    begin()
    run(sys.argv[1],sys.argv[2],sys.argv[3:] or ("R1","Scratch"))

