# (c) 2026 Vlad-Andrei Pomirleanu
"""Fixed-state evaluation of cross-fitted contact intensities and collective mobilities."""

import sys,time
from pathlib import Path
import numpy as np
from dataclasses import replace,asdict
from pilots import begin,record,BASE
from inputs import read
from theta.model import prepare
from theta.config import Config
from theta.holonomy import propose
from theta.contact_prior import design
from omega.runtime import setup
from grouping import grouped,split_rows
from calibrate_chains import feedback,subset,view
from protect import digest


def controls(grid):
    options = dict(base=dict(params=None,strength=0.,neural=1.,binding=3.6))
    def add(key,params="315_0.4",strength=1.5,neural=1.,binding=3.6,**kw):
        options[key] = dict(params=params,strength=strength,neural=neural,binding=binding,**kw)
    if grid=="score":
        for param in ("315_0.4","315_2.0","315_10.0","81_2.0"):
            for quantity in (.75,1.5,3.):
                add(f"mixed_{param}_{quantity}",param,quantity)
            add(f"intensity_{param}",param,1.5,0.)
        for t in (15.,45.,100.,200.):
            add("binding"+str(t),binding=t)
    elif grid=="fusion":
        for param in ("315_0.4","315_2.0","315_10.0"):
            for neural in (.15,.35,.60,.85,1.):
                add(f"fusion_{param}_{neural}",param,1.5,neural)
        for t in (1.,2.,5.,8.):
            add("binding"+str(t),binding=t)
    elif grid=="stems":
        add("unchanged")
        for weight in (.25,.5,.75,1.):
            for source in ("both","separate"):
                add("shape_"+source+"_"+str(weight),shape=source,fraction=weight)
    elif grid=="angle":
        for raw in (-.2,0.,.18,.5,1.5):
            for hand in (0.,.05,.5,5.):
                add(f"gauge_{raw}_{hand}",raw_weight=raw,hand_weight=hand)
        for t in (0.,.1,.5,2.):
            add("angle_"+str(t),angle_weight=t)
        for key in list(options):
            options[key].update(shape="both",fraction=1.)
    elif grid=="drive":
        for beta in (1.,2.,4.):
            for m in (.25,.45,.75,1.):
                add(f"beta{beta}_m{m}",binding=60.,beta=beta,mobile=m)
        for t in (.1,.30,.50,.70):
            add(f"drive{t}",binding=60.,contour_drive=t)
    else:
        raise ValueError(grid)
    return options


def run(key,training,coefficient,grid,profile="shape1"):
    sources = read(BASE/(training+".json"))
    options = controls(grid)
    cfg = replace(Config(),ribbon_fit=False)
    params = read(Path(".cache")/(coefficient+".json"))["models"]
    o = setup("metal")
    tasks = {}
    if grid in ("stems","angle"):
        from theta.priors import RADIUS,TWIST,PHASE,HEIGHT,PITCH
        reference = np.array([RADIUS,TWIST,PHASE,HEIGHT,PITCH])
        profiles = read(BASE/(profile+".json"))["stem_statistics"]
    receipts = []
    for task in ("R1","Scratch"):
        all_rows = [r for s in ("train","val") for r in grouped(task,s)]
        answers = {k:[] for k in options}
        for fold in (0,1,2,3,4,-1):
            train,validation = split_rows(all_rows,fold)
            ref = next(r for r in sources["receipts"] if r["task"]==task and r["fold"]==fold)
            path = Path(".cache")/training/(task+str(fold)+".npz")
            if digest(path)!=ref["state"] or [r["key"] for r in validation]!=ref["check"]:
                raise ValueError("Invalid training fold")
            receipts.append(ref)
            w = o.convert(dict(np.load(path)))
            weights = params[task][str(fold)]
            for r in validation:
                e = r["entries"][0]
                v = propose(e["feats"][:,:4].argmax(1),cfg)
                last = None
                for label,opt in options.items():
                    current = cfg
                    if opt.get("shape"):
                        size = r["side"] if opt["shape"]=="separate" else "both"
                        table = profiles[task][str(fold)]
                        shape = np.asarray(table[size].get("shape",table["both"]["shape"]))
                        vector = tuple(reference+opt["fraction"]*(shape-reference))
                        current = replace(cfg,short_shape=vector,medium_shape=vector)
                    if current!=last:
                        b = prepare(e,task,current)
                        i,j = np.nonzero(np.triu(b["active"],12))
                        mat,_ = design(v,b["initial"],b["other"],i,j)
                        fields = {}
                        for coord in {op["params"] for op in options.values()}:
                            field = np.zeros_like(b["log_prior"])
                            if coord:
                                p = np.array(weights[coord],"f")
                                q = mat[:,:len(p)] @ p
                                field[i,j] = field[j,i] = q-q.mean()
                            fields[coord] = field
                        last = current
                    alt = dict(b,intensity=opt["strength"]*fields[opt["params"]],
                               binding=opt["binding"],neural_score=opt["neural"])
                    for name in ("beta","mobile","raw_weight","angle_weight","hand_weight"):
                        if name in opt:
                            alt[name] = opt[name]
                    if "contour_drive" in opt:
                        alt["contour"] = (*b["contour"][:-1],opt["contour_drive"])
                    answers[label].append(feedback(o,task,r,alt,current,w,ref["prior"]))
            print(task,fold,"scored",flush=True)
        tables = {}
        for label,items in answers.items():
            summary = {k:subset([q for q in items if k==("val" if q["fold"]==-1
                      else "short" if q["n"]<=85 else "medium")]) for k in ("short","medium","val")}
            tables[label] = dict(rows=items,summary=summary)
            view(task,label,summary)
        tasks[task] = tables
    record(key,dict(grid=grid,steps=sources["steps"],base=training,coefficients=coefficient,
                    profile=profile if grid in ("stems","angle") else None,config=asdict(cfg),controls=options,tasks=tasks,receipts=receipts))


if __name__=="__main__":
    begin()
    run(*sys.argv[1:])
