# (c) 2026 Vlad-Andrei Pomirleanu
"""Test generalization of the contact intensity with fixed states and grouped folds."""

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
from contact_control import fit,count_masses
from response_study import sample,expand
from ribbon_control import learn
from protect import digest
from omega.runtime import setup,memory


def controls():
    options = dict(full=("raw",None,False,1.5))
    for group in ("raw","wide"):
        for reg in (2.,8.,32.):
            for balance in (False,True):
                for weight in (1.5,4.0):
                    options[f"{group}_{reg}_{int(balance)}_{weight}"] = group,reg,balance,weight
    options["sequence_free"]=("raw",None,False,0.)
    return options


def parameters(task,train,cfg,control,short,options,bases):
    wide=cfg.short_read_all if short else cfg.read_all
    shape=tuple(control["shape"])
    base=replace(cfg,short_shape=shape,medium_shape=shape,
                 short_read_all=wide,read_all=wide,ribbon_fit=False)
    sample_set=[]
    masses = count_masses(train)
    for r,mass in zip(train,masses,strict=True):
        obs=prepare(r["entries"][0],task,base)
        live=sample(r,obs,base)
        if live["hits"].sum():
            sample_set.append((live,mass))
    key="short" if short else "medium"
    result={}
    for basis,columns in bases.items():
        choice = [dict(feature=expand(q,columns),hits=q["hits"],mass=mass) for q,mass in sample_set]
        cols = choice[0]["feature"].shape[-1]
        for group,reg,balanced,_ in options.values():
            if group!=basis or (group,reg,balanced) in result:
                continue
            if reg is None:
                est = np.asarray(control["coefficients"][key],"f")
            else:
                est = fit(choice,cols,reg,balanced=balanced)
            result[(group,reg,balanced)] = est
        del choice
    return result


def score(o,task,row,w,bias,cfg,control,param,opts,bases):
    b=prepare(row["entries"][0],task,cfg,control)
    ob=o.convert(b)
    s,site,raw=trunk(o,w,ob,cfg)
    v=sample(row,b,cfg)
    i,j=v["src"],v["dst"]
    label=v["hits"].astype(float)
    ref=(v["feature"]@param[("raw",None,False)])
    ref=ref-ref.mean()
    table={}
    features = {key:expand(v,cols) for key,cols in bases.items()}
    for t,(group,reg,balanced,rate) in opts.items():
        a=features[group]@param[group,reg,balanced]
        a-=a.mean()
        change=rate*a-cfg.intensity*ref
        intensity=b["intensity"].copy()
        intensity[i,j]+=change
        intensity[j,i]+=change
        alt=dict(b,intensity=intensity)
        out=geometry(o,w,dict(ob,intensity=o.array(intensity)),s,site,raw,bias,False,cfg,False)
        values=feedback(o,task,row,alt,cfg,w,bias,out)
        for key,z in (("conditional",a),("joint",intensity[i,j]+b["neural_score"]*o.numpy(out["log_ratio"])[i,j])):
            z=z.astype(float)
            score=z-np.logaddexp.reduce(z)+np.log(len(z))
            values[key]=None if label.sum()==0 else float((label@score)/label.sum())
        table[t]=values
    return table



def run(key,training,tasks):
    o=setup("metal")
    cfg=replace(Config(),wide_correction=False,short_angle_weight=.01,local_raw_weight=.18)
    ref=read(BASE/(training+".json"))
    opts=controls()
    bases={"raw":[],"wide":["surface","partition","triplet"]}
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
            param={short:parameters(task,train,cfg,fit,short,opts,bases) for short in
                   (True,False) if any((q["n"]<=85)==short for q in validation)}
            receipts.append(info)
            for q in validation:
                tab=score(o,task,q,w,info["prior"],cfg,fit,param[q["n"]<=85],opts,bases)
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
    record(key,dict(grid="concentration",steps=ref["steps"],base=training,config=asdict(cfg),controls=opts,
                    tasks=summary,receipts=receipts,peak=int(memory(o))))


if __name__=="__main__":
    begin()
    run(sys.argv[1],sys.argv[2],sys.argv[3:] or ("R1","Scratch"))

