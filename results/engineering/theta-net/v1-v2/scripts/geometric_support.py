# (c) 2026 Vlad-Andrei Pomirleanu
"""Dense geometric queries of the low-rank node decoder through order 512."""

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
from theta.holonomy import propose
from theta.contact_prior import design
from calibrate_chains import feedback,subset,view
from protect import digest
from omega.runtime import setup,memory


def controls():
    opt = {"full":dict(expand=False)}
    for reg in (.4,2.,10.):
        for weight in (.0,.35,.75,1.3):
            opt[f"query{reg}_{weight}"] = dict(expand=True,ridge=reg,neural=weight)
    return opt


def run(key,training,settings):
    reference = read(BASE/(training+".json"))
    cfg = replace(Config(),**settings)
    o = setup("metal")
    options = controls()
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
            wide = replace(cfg,read_all=True,short_reg=.4,medium_reg=2.)
            coef_all = learn(task,train,wide,extra=(10.,))
            for r in validation:
                e = r["entries"][0]
                b = prepare(e,task,cfg,coef)
                ob = o.convert(b)
                s,site,raw = trunk(o,w,ob,cfg)
                ans = feedback(o,task,r,b,cfg,w,bias)
                responses["full"].append(ans)
                if r["n"]<=80:
                    for label in options:
                        if label!="full":
                            responses[label].append(ans)
                    continue
                v = propose(e["feats"][:,:4].argmax(1),cfg)
                active = b["eligible"] & (~b["center"]) & (b["weld"]==0)
                i,j = np.nonzero(np.triu(active,12))
                matrix,_ = design(v,b["initial"],b["other"],i,j)
                fields = {}
                for name,ridge in (("short",.4),("medium",2.),("10.0",10.)):
                    a = np.zeros_like(b["log_prior"])
                    value = matrix @ np.asarray(coef_all["coefficients"][name],dtype="f")
                    a[i,j] = a[j,i] = value-value.mean()
                    fields[ridge] = cfg.intensity*a
                for label,opt in options.items():
                    if label=="full":
                        continue
                    alt = dict(b,active=active,intensity=fields[opt["ridge"]],neural_score=opt["neural"])
                    data = o.convert(alt)
                    result = geometry(o,w,data,s,site,raw,bias,False,cfg,False)
                    responses[label].append(feedback(o,task,r,alt,cfg,w,bias,result))
            print(task,fold,"scored",round(time.perf_counter()-t,2),flush=True)
        tables = {}
        for label,items in responses.items():
            pooled = {k:subset([q for q in items if k==("val" if q["fold"]==-1
                      else "short" if q["n"]<=85 else "medium")]) for k in ("short","medium","val")}
            tables[label] = dict(rows=items,summary=pooled)
            view(task,label,pooled)
        summary[task] = tables
    record(key,dict(grid="query",steps=reference["steps"],base=training,config=asdict(cfg),controls=options,
                    tasks=summary,receipts=receipts,peak=int(memory(o))))


if __name__=="__main__":
    begin()
    run(sys.argv[1],sys.argv[2],json.loads(sys.argv[3]))

