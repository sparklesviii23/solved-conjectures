# (c) 2026 Vlad-Andrei Pomirleanu
"""Geometric closure at the same weights, support and conditional intensities."""

from pathlib import Path
from dataclasses import replace,asdict
import time,sys,json
import numpy as np
from pilots import begin,BASE,record
from inputs import read
from grouping import grouped,split_rows
from ribbon_control import learn
from theta.model import prepare,trunk,geometry
from theta.config import Config
from calibrate_chains import feedback,subset,view
from protect import digest
from omega.runtime import setup,memory


def controls(grid):
    opt = {"full":{}}
    def add(key,**values):
        opt[key] = values
    if grid=="rigid":
        for rate in (.45,.76,.98):
            for ridge in (.015,.10):
                for bind in (3.6,42.):
                    add(f"proj{rate}_{ridge}_{bind}",closure=rate,closure_ridge=ridge,binding=bind)
        for t in (12.,42.,150.):
            add("raw"+str(t),binding=t)
        for t in (150.,450.):
            add("strong"+str(t),closure=.98,closure_ridge=.015,binding=t)
    elif grid=="effort":
        for kind in ("min","mean","max"):
            for scale in (4.,10.):
                for level in (1.,2.5,5.,9.):
                    add(f"e{kind}_{scale}_{level}",access=(kind,scale,level))
    elif grid=="profile":
        for rate in (0.,.42,.76,.98):
            for ridge in ((.04,) if rate==0 else (.025,.10)):
                for binding in (7.5,12.,19.,28.):
                    add(f"p{rate}_{ridge}_{binding}",closure=rate,closure_ridge=ridge,binding=binding)
    elif grid=="temperature":
        for temp in (.25,1.,2.,4.,8.,12.):
            for bind in (3.6,12.,24.):
                add(f"t{temp}_{bind}",beta=temp,binding=bind)
    elif grid=="attitude":
        for far in (0.,.002,.01,.05,.2,1.):
            for hand in (0.,.002,.02,.20):
                add(f"v{far}_{hand}",angle_weight=far,hand_weight=hand)
    elif grid=="dilation":
        for rad in (4.,5.,6.,7.,8.):
            for strength in (.085,.25,.6,1.5):
                add(f"c{rad}_{strength}",clearance_rate=strength,clearance_radius=rad)
    elif grid=="repel":
        for rad in (3.6,4.2,4.8,5.4,6.0):
            for rate in (.1,.25,.5):
                add(f"repel{rad}_{rate}",clearance_rate=rate,clearance_radius=rad)
    elif grid=="shape":
        for beta in (.25,1.,2.,4.,8.,16.):
            for mobile in (.0,.2,.6):
                add(f"shape{beta}_{mobile}",beta=beta,mobile=mobile)
    elif grid=="energy":
        for strength in (.25,.5,1.25,4.,8.):
            for bind in (1.,15.,42.,90.):
                add(f"stats{strength}_{bind}",collective=strength,binding=bind)
    elif grid=="relief":
        for barrier in (0.,.35,.75,1.5,2.4):
            for flank in (0.,.5,.96):
                add(f"hinge{barrier}_{flank}",barrier=barrier,flank=flank)
    else:
        raise ValueError(grid)
    return opt


def run(key,training,grid,settings):
    reference = read(BASE/(training+".json"))
    cfg = replace(Config(),**settings)
    o = setup("metal")
    options = controls(grid)
    if grid=="effort":
        cfg = replace(cfg,short_access=0.,medium_access=0.)
    receipts = []
    summary = {}
    for task in ("R1","Scratch"):
        responses = {k:[] for k in options}
        rows = [r for s in ("train","val") for r in grouped(task,s)]
        for fold in (0,1,2,3,4,-1):
            t = time.perf_counter()
            train,validation = split_rows(rows,fold)
            old, = [v for v in reference["receipts"] if v["task"]==task and v["fold"]==fold]
            path = Path(".cache")/training/(task+str(fold)+".npz")
            if digest(path)!=old["state"] or old["train"]!=[q["key"] for q in train]:
                raise ValueError("Invalid training state")
            receipts.append(old)
            w = o.convert(dict(np.load(path)))
            bias = old["prior"]
            coef = learn(task,train,cfg)
            for r in validation:
                e = r["entries"][0]
                b = prepare(e,task,cfg,coef)
                ob = o.convert(b)
                s,site,raw = trunk(o,w,ob,cfg)
                for label,opt in options.items():
                    change = opt
                    if "access" in opt:
                        from theta.contact_prior import accessible
                        a,c,k = opt["access"]
                        z = accessible(b["initial"],b["other"],a,c)
                        change = dict(intensity=b["intensity"]+k*z)
                    alt = dict(b,**change)
                    result = geometry(o,w,dict(ob,**o.convert(change)),s,site,raw,bias,False,cfg,False)
                    value = feedback(o,task,r,alt,cfg,w,bias,result)
                    sheets = o.numpy(result["sheets"])
                    value["extent"] = np.sqrt(((sheets-sheets[0])**2).sum(-1).mean(1)).tolist()
                    responses[label].append(value)
            print(task,fold,"scored",round(time.perf_counter()-t,2),flush=True)
        tables = {}
        for label,items in responses.items():
            pooled = {k:subset([q for q in items if k==("val" if q["fold"]==-1
                      else "short" if q["n"]<=85 else "medium")]) for k in ("short","medium","val")}
            tables[label] = dict(rows=items,summary=pooled)
            view(task,label,pooled)
        summary[task] = tables
    record(key,dict(grid=grid,steps=reference["steps"],base=training,config=asdict(cfg),controls=options,
                    tasks=summary,receipts=receipts,peak=int(memory(o))))


if __name__=="__main__":
    begin()
    run(sys.argv[1],sys.argv[2],sys.argv[3],json.loads(sys.argv[4]))

