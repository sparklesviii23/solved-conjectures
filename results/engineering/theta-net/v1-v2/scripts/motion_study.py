# (c) 2026 Vlad-Andrei Pomirleanu
"""Measure a tangent correction fitted to independent geometric training groups."""

import gc,sys
from dataclasses import asdict,replace
from pathlib import Path
import numpy as np
from scipy.spatial.distance import cdist
from theta.config import Config
from theta.model import prepare,forward
from theta.contour import action
from theta.origami import energy
from theta.body_response import field
from omega.runtime import setup,memory
from grouping import grouped,split_rows,truth
from gauge_study import windows
from pilot_chains import summarize
from calibrate_chains import subset
from evaluation import control
from translation_study import details
from ribbon_control import learn
from ribbon_motion import collect,solve
from pilots import begin,record,BASE
from inputs import read
from protect import digest


def designs(kind):
    if kind=="joint":
        return {k:(k,3.,.15) for k in ("free","orthogonal","chords","axial")}
    if kind=="space":
        return {k:(k,3.,.15) for k in ("free","orthogonal","chords","torsion","even","axial")}
    if kind=="scale":
        return {f"{s}_{r}":("orthogonal",s,r) for s in (.05,1.,8.) for r in (.15,.9)}
    if kind=="parity":
        return {f"{s}_{r}":("torsion",s,r) for s in (.05,1.,8.) for r in (.15,.9)}
    raise ValueError("Body translation family")


def compare(o,task,r,w,bias,cfg,fit,variants,rules):
    h=prepare(r["entries"][0],task,cfg,fit)
    b=o.convert(h)
    out=forward(o,w,{k:v for k,v in b.items() if k!="contour"},bias,cfg=cfg)
    o.finite(out)
    d,args=details(o,b,out,bias,task)
    order=o.numpy(out["order"])
    sign=float(out["polarity"].item())
    sheets=out["sheets"]
    x=h["initial" if sign>=0. else "other"]
    array=field(x,h["contour"][2])
    shifts={}
    for key,v in rules.items():
        z=array@np.asarray(v,np.float32)
        shifts[key]=o.array(z/np.sqrt(1.+(z*z).sum(1,keepdims=True)/36.))
    results={}
    for name,q in variants.items():
        current=dict(b,body_shift=shifts[q["rule"]]*q["gain"]) if q else b
        z=action(o,current,sheets,d)
        state=o.numpy(energy(o,current,z,*args))
        k=int(np.argmin(state))
        points=o.numpy(z[k])
        if name=="full":
            full=forward(o,w,b,bias,cfg=cfg)
            if not np.array_equal(o.numpy(full["X"]),points):
                raise ValueError("Contour replay")
        info=summarize(task,r,h,points,(order,k,sign))
        info["seam"]=control(np.triu(cdist(points,points)<8.,12)&(h["weld"]>0),truth(r["entries"]))
        results[name]=info
    return results,len(h["body"][0])


def mechanics(kind):
    options={"full":{}}
    if kind=="flanks":
        for rate in (0.,.20,.50,.75,.96):
            for bind in (.5,1.,2.):
                options[f"f{rate}_{bind}"]=dict(flank=rate,binding_ratio=bind)
    elif kind=="temperature":
        for beta in (.5,1.,2.,4.,8.,12.):
            for mobility in (.12,.45,.75):
                options[f"t{beta}_{mobility}"]=dict(beta=beta,mobile=mobility)
    elif kind=="prior":
        for neural in (.4,.75,1.,1.5,2.):
            for weight in (.7,1.,1.4):
                options[f"p{neural}_{weight}"]=dict(neural_ratio=neural,prior_ratio=weight)
    elif kind=="cutoff":
        for threshold in (-.5,0.,.45,1.,1.5):
            for sep in (5,8,12):
                options[f"c{threshold}_{sep}"]=dict(threshold=threshold,separation=sep)
    elif kind=="coupling":
        for strength in (.1,.25,.5,.75,.95):
            for radius in (.02,.08,.2):
                options[f"h{strength}_{radius}"]=dict(closure=strength,closure_ridge=radius)
    else:
        return None
    return options


def response_case(o,task,r,w,bias,cfg,fit,variants,rules):
    from theta.model import trunk,geometry
    h=prepare(r["entries"][0],task,cfg,fit)
    b=o.convert(h)
    s,site,raw=trunk(o,w,b,cfg)
    results={}
    shifts={}
    for key,v in rules.items():
        from theta.body_response import response
        shifts[key]=o.array(response(h,v))
    for name,q in variants.items():
        changes=dict(q)
        if "rule" in q:
            rule=changes.pop("rule")
            gain=changes.pop("gain")
            if rule:
                changes["shifts"]=gain*shifts[rule]
        if "binding_ratio" in q:
            changes["binding"]=b["binding"]*changes.pop("binding_ratio")
        if "neural_ratio" in q:
            changes["neural_score"]=b["neural_score"]*changes.pop("neural_ratio")
            changes["intensity"]=b["intensity"]*changes.pop("prior_ratio")
        if "threshold" in q:
            changes["plaque"]=(*b["plaque"][:2],changes.pop("threshold"),changes.pop("separation"))
        param=dict(b,**changes)
        out=geometry(o,w,param,s,site,raw,bias,False,cfg,False)
        o.finite(out)
        order=o.numpy(out["order"])
        sign=float(out["polarity"].item())
        k=int(np.argmin(o.numpy(out["E"])))
        points=o.numpy(out["X"])
        info=summarize(task,r,h,points,(order,k,sign))
        info["seam"]=control(np.triu(cdist(points,points)<8.,12)&(h["weld"]>0),truth(r["entries"]))
        results[name]=info
    return results,len(h["body"][0])


def study(key,training,kind,tasks):
    ref=read(BASE/(training+".json"))
    cfg=replace(Config(),body_response=False)
    o=setup("metal")
    grid=mechanics(kind)
    choices={} if grid else designs(kind)
    run=response_case if grid else compare
    variants=grid or {"full":{}}
    for k in choices:
        for t in ((.35,.8,1.4) if kind=="space" else (.5,1.)):
            variants[f"{k}_{t}"]=dict(rule=k,gain=t)
    if kind=="joint":
        variants={"full":{}}
        run=response_case
        for flank in (0.20,0.50,0.96):
            for k,t in (("",0.),("free",.35),("orthogonal",.35),("axial",.35),
                        ("chords",.35),("chords",.8)):
                variants[f"{flank}_{k}_{t}"]=dict(rule=k,gain=t,flank=flank)
    reports={}
    for task in tasks:
        parents=grouped(task)
        pool=windows(task,parents) if task=="R1" else []
        for side in ("train","val"):
            for r in grouped(task,side):
                pool.append(dict(r,origin="val" if side=="val" else r["side"],
                                 parent=r["key"],start=0,external=0))
        data=[]
        estimates=[]
        print(task,len(pool),flush=True)
        for fold in (0,1,2,3,4,-1):
            train,_=split_rows(parents,fold)
            info,=[v for v in ref["receipts"] if v["task"]==task and v["fold"]==fold]
            path=Path(".cache")/training/(task+str(fold)+".npz")
            if info["train"]!=[r["key"] for r in train] or digest(path)!=info["state"]:
                raise ValueError("Nonmatching fold")
            fit=learn(task,train,cfg)
            coeff={}
            if choices:
                terms=collect(task,train,cfg,fit)
                coeff={k:solve(terms,*v).tolist() for k,v in choices.items()}
                estimates.append(dict(fold=fold,words=info["train"],state=info["state"],coefficients=coeff,
                                 gram=terms[0].tolist(),first=terms[1].tolist(),rhs=terms[2].tolist()))
            w=o.convert(dict(np.load(path,allow_pickle=False)))
            for q in pool:
                if q["fold"]!=fold:
                    continue
                if q["parent"] in info["train"]:
                    raise ValueError("Overlapping parent")
                result,stems=run(o,task,q,w,info["prior"],cfg,fit,variants,coeff)
                name=q["origin"]
                if name=="window":
                    name+=("_few" if stems<3 else "_many")
                data.append(dict(label=name,key=q["key"],parent=q["parent"],fold=fold,
                                 n=q["n"],start=q["start"],stems=stems,result=result))
            print(task,fold,len(data),flush=True)
            gc.collect()
        summary={}
        for name in sorted(set(q["label"] for q in data)):
            values={label:subset([q["result"][label] for q in data if q["label"]==name])
                    for label in variants}
            summary[name]=values
            def objective(v):
                return v["agreement"]-.01*v["rmsd"]-.05*v["reflected"]
            best=max(values,key=lambda k:objective(values[k]))
            for k in ("full",best):
                v=values[k]
                print(task,name,k,round(v["rmsd"],3),round(v["agreement"],4),round(v["reflected"],4),
                      v["hits"],v["calls"],v["reached"]["hits"],flush=True)
        reports[task]=dict(rows=data,summary=summary)
        if estimates:
            reports[task]["response"]=estimates
    record(key,dict(translation=reports,base=training,variants=variants,directions=choices,
                    config=asdict(cfg),peak=int(memory(o))))


if __name__=="__main__":
    begin()
    study(sys.argv[1],sys.argv[2],sys.argv[3],tuple(sys.argv[4:]) or ("R1","Scratch"))

