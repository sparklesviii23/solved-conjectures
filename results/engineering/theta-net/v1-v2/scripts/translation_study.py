# (c) 2026 Vlad-Andrei Pomirleanu
"""Anisotropy of the restricted translations on grouped training folds and windows."""

import sys,gc
from dataclasses import asdict,replace
from pathlib import Path
from collections import defaultdict
import numpy as np
from scipy.spatial.distance import cdist
from theta.config import Config
from theta.model import prepare,forward
from theta.contour import action
from theta.origami import energy
from theta.plaquette_v2 import dense
from omega.runtime import setup,memory
from grouping import grouped,split_rows,truth
from gauge_study import windows
from pilot_chains import summarize
from calibrate_chains import subset
from evaluation import control
from ribbon_control import learn
from pilots import begin,record,BASE
from inputs import read
from protect import digest


def cases(kind):
    opt={"full":{}}
    if kind=="center":
        for rate in (.65,.75,.85):
            for shape in (-.6,-.3,0.,.3,.6):
                opt[f"c{rate}_{shape}"]=dict(contraction=rate,anisotropy=shape)
    elif kind=="curve":
        for rate in (.72,.80,.88,.96):
            for shape in (.45,.75,1.,1.25):
                opt[f"c{rate}_{shape}"]=dict(contraction=rate,anisotropy=shape)
    elif kind=="joint":
        for rate,shape in ((.8,1.25),(.85,.6),(.88,1.),(.72,.75),(.88,.75)):
            for extension in (.90,.97):
                for drive in (.18,.60,1.):
                    opt[f"j{rate}_{shape}_{extension}_{drive}"]=dict(contraction=rate,
                        anisotropy=shape,radius=5.82,extension=extension,drive=drive)
    elif kind=="chords":
        for dist in (5.82,5.94,6.1):
            for factor in (.9,.97,1.04):
                opt[f"d{dist}_{factor}"]=dict(radius=dist,extension=factor)
        for k in (.04,.45,1.):
            opt[f"drive{k}"]=dict(drive=k)
    else:
        raise ValueError(kind)
    return opt


def details(o,b,out,bias,task,train=None):
    n=len(out["X"])
    h=out["log_ratio"]*b["neural_score"]+b["intensity"]
    order=out["order"]
    active=o.float((order[None]>0)&(order[None]<=o.ids(4)[:,None,None]))
    dipoles=dense(o,b,order,out["d1"],h)
    nonbond=(~b["bond"])&(o.ids(n)[:,None]!=o.ids(n)[None,:])
    return dipoles,(active,out["P"],out["d0"],out["d1"],nonbond,bias,dipoles)


def transform(o,x,b,dipoles,contraction=None,anisotropy=0.,radius=None,extension=None,drive=None):
    w,dist,P,inv,ridge,q,steps,force=b["contour"]
    if radius is not None:
        dist=o.xp.where(b["bond"],radius,extension*dist)
    if drive is not None:
        force=drive
    if contraction is None:
        anisotropy=b.get("anisotropy",0.)
    else:
        q=contraction
    change=dict(b,contour=(w,dist,P,inv,ridge,q,steps,force),anisotropy=anisotropy)
    return action(o,change,x,dipoles)


def case(o,task,r,w,bias,cfg,fit,controls):
    h=prepare(r["entries"][0],task,cfg,fit)
    b=o.convert(h)
    out=forward(o,w,{k:v for k,v in b.items() if k!="contour"},bias,cfg=cfg)
    o.finite(out)
    if "shifts" in b:
        u=b["shifts"]
        b=dict(b,body_shift=o.xp.where(o.stop(out["polarity"])>=0.,u[0],u[1]))
    d,args=details(o,b,out,bias,task)
    order=o.numpy(out["order"])
    sign=float(out["polarity"].item())
    sheets=out["sheets"]
    results={}
    for key,opt in controls.items():
        z=transform(o,sheets,b,d,**opt)
        state=o.numpy(energy(o,b,z,*args))
        k=int(np.argmin(state))
        points=o.numpy(z[k])
        if key=="full":
            full=forward(o,w,b,bias,cfg=cfg)
            if not np.array_equal(o.numpy(full["X"]),points):
                raise ValueError("Contour replay")
        info=summarize(task,r,h,points,(order,k,sign))
        info["seam"]=control(np.triu(cdist(points,points)<8.,12)&(h["weld"]>0),truth(r["entries"]))
        results[key]=info
    return results,len(h["body"][0])


def study(key,training,kind,override=None):
    ref=read(BASE/(training+".json"))
    cfg=replace(Config(),**(override or {}))
    o=setup("metal")
    controls=cases(kind)
    reports={}
    for task in ("R1","Scratch"):
        parents=grouped(task)
        pool=windows(task,parents) if task=="R1" else []
        for side in ("train","val"):
            for r in grouped(task,side):
                pool.append(dict(r,origin="val" if side=="val" else r["side"],
                                 parent=r["key"],start=0,external=0))
        data=[]
        print(task,len(pool),flush=True)
        for fold in (0,1,2,3,4,-1):
            train,_=split_rows(parents,fold)
            info,=[v for v in ref["receipts"] if v["task"]==task and v["fold"]==fold]
            path=Path(".cache")/training/(task+str(fold)+".npz")
            if info["train"]!=[r["key"] for r in train] or digest(path)!=info["state"]:
                raise ValueError("Nonmatching fold")
            fit=learn(task,train,cfg)
            w=o.convert(dict(np.load(path)))
            for q in pool:
                if q["fold"]!=fold:
                    continue
                if q["parent"] in info["train"]:
                    raise ValueError("Overlapping parent")
                result,stems=case(o,task,q,w,info["prior"],cfg,fit,controls)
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
                    for label in controls}
            summary[name]=values
            def objective(v):
                return v["agreement"]-.01*v["rmsd"]-.05*v["reflected"]
            best=max(values,key=lambda k:objective(values[k]))
            for k in ("full",best):
                v=values[k]
                print(task,name,k,round(v["rmsd"],3),round(v["agreement"],4),round(v["reflected"],4),
                      v["hits"],v["calls"],v["reached"]["hits"],flush=True)
        reports[task]=dict(rows=data,summary=summary)
    record(key,dict(translation=reports,base=training,variants=controls,config=asdict(cfg),peak=int(memory(o))))


if __name__=="__main__":
    begin()
    study(sys.argv[1],sys.argv[2],sys.argv[3])

