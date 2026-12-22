# (c) 2026 Vlad-Andrei Pomirleanu
"""Paired geometric interventions on five held-out training folds and separate validation."""

import sys, time, gc, json
from pathlib import Path
from dataclasses import replace, asdict
import numpy as np
from scipy.spatial.distance import cdist
from pilots import begin, record, BASE
from pilot_chains import pooled, summarize, model
from evaluation import control, contact_table, score_one
from grouping import grouped, truth, split_rows
from theta.model import prepare, forward
from theta.chirality import votes
from theta.origami import collapse
from theta.config import Config
from omega.runtime import setup, memory
from protect import digest


def settings(cfg,grid):
    table = {"full":cfg}
    def add(key,**kw):
        table[key] = replace(cfg,**kw)
    if grid=="core":
        add("no_access",short_access=0.,medium_access=0.)
        add("matrix",dipoles=False)
        add("background",cavity=False)
        add("no_relief",flank=0.)
        add("short_inflation",short_barrier=.75)
        add("no_weld",coaxial=False)
        add("unit_gap",bridge=1,medium_bridge=1,bulges=False,medium_bulges=False)
        add("no_bulges",bulges=False,medium_bulges=False)
        add("high_binding",binding=18.,medium_binding=42.)
        add("light_binding",binding=1.,medium_binding=3.6)
    elif grid=="completion_mass":
        for low,mean in ((.2,.4),(.2,.5),(.25,.5),(.3,.5),(.4,0.),(.3,.6)):
            w=(.88,5.,low,mean)
            add(f"m{low}_{mean}",short_completion=w,medium_completion=w)
    elif grid=="completions":
        add("primary",short_completion=(),medium_completion=())
        for wobble,stack in ((.88,5.),(.50,5.),(.88,2.8)):
            for margin in (0.,.1,.2,.3):
                w=(wobble,stack,margin)
                add(f"m{wobble}_{stack}_{margin}",short_completion=w,medium_completion=w)
    elif grid=="modes":
        for tag,w in (("l1",(1.65,3.10,.88,.005,1.5)),
                      ("l2",(1.65,3.10,.5,.005,2.8)),
                      ("l3",(1.65,3.10,.88,.02,1.5)),
                      ("l4",(1.65,3.10,.88,.055,1.5)),
                      ("h1",(1.65,3.10,.88,.055,5.)),
                      ("h2",(1.65,3.10,.50,.055,5.)),
                      ("g1",(2.,4.4,0.,.055,2.8)),
                      ("g2",(2.,4.4,.88,.055,2.8))):
            add(tag,short_partition=w,medium_partition=w)
            add(tag+"b",short_partition=w,medium_partition=w,short_stack=2,
                long_stack=2,medium_bridge=2,medium_bulges=True)
        add("b",short_stack=2,long_stack=2,medium_bridge=2,medium_bulges=True)
    elif grid=="gauge":
        for rate in (0.,.20,.50,.80):
            for early in (True,False):
                add(f"gauge{rate}_{int(early)}",short_mix=rate,medium_mix=rate,deferred_vote=early)
        add("zero",short_mix=0.,medium_mix=0.,angle_weight=0.)
        add("strong",short_mix=0.,medium_mix=0.,angle_weight=.5)
    elif grid=="arc_refine":
        for rate in (.57,.68,.76,.84):
            for ridge in (.06,.12,.20):
                add(f"arc{rate}_{ridge}",short_contraction=rate,medium_contraction=rate,
                    contour_ridge=ridge,contour_steps=16)
        for t in (0.,.10,.28,.40):
            add("drive"+str(t),contour_ridge=.12,contour_steps=16,contour_drive=t)
    elif grid=="contour":
        for rate in (.64,.76,.88,1.):
            for ridge in (.12,.28,.7):
                add(f"contour{rate}_{ridge}",short_contraction=rate,medium_contraction=rate,
                    contour_ridge=ridge,contour_steps=8)
        for t in (4,12,22):
            add("iter"+str(t),short_contraction=.88,medium_contraction=.88,
                contour_ridge=.28,contour_steps=t)
    elif grid=="arc":
        for rate in (.25,.60,1.,1.5):
            for extent in (2,3,5):
                add(f"arc{rate}_{extent}",arc_weight=rate,medium_arc_weight=rate,
                    arc_extent=extent,arc_bond=6.05)
        for t in (15,25,40):
            add("rounds"+str(t),arc_weight=1.,medium_arc_weight=1.,
                arc_extent=3,arc_bond=6.05,anchor_steps=t)
    elif grid=="closure":
        for rate in (.2,.45,.75,1.):
            for bind in (3.6,15.,60.,180.):
                add(f"drive{rate}_{bind}",mobile=rate,binding=bind,medium_binding=bind)
        for t in (0.,.75,1.5,2.25,3.):
            add("threshold"+str(t),threshold_patch=t,binding=60.,medium_binding=60.)
        for t in (.5,1.,4.,8.):
            add("beta"+str(t),beta=t,short_beta=t,binding=60.,medium_binding=60.)
    elif grid=="relief":
        for h in (0.,.5,.96):
            for t in (0.,.75,1.5,2.4):
                add(f"relief{h}_{t}",flank=h,barrier=t,short_barrier=t)
    elif grid=="weld":
        for a,b in ((1,False),(1,True),(2,False),(2,True)):
            for s in (2,3):
                add(f"seam{a}_{int(b)}_{s}",bridge=a,medium_bridge=a,bulges=b,medium_bulges=b,
                    short_stack=s,long_stack=s)
        add("no_weld",coaxial=False)
    elif grid=="guard":
        for hand in (0.,.05,.5,1000.):
            for angle in (0.,.01,.5,2.):
                add(f"hand{hand}_{angle}",angle_weight=angle,hand_weight=hand)
    elif grid!="base":
        raise ValueError(grid)
    return table


def feedback(o,task,row,b,c,w,bias,out=None):
    ob = o.convert(b)
    if out is None:
        out = forward(o,w,ob,bias,cfg=c)
    o.finite(out)
    order = o.numpy(out["order"])
    energy = o.numpy(out["E"])
    sheet = int(energy.argmin())
    x = o.numpy(out["X"])
    sign = float(out["polarity"].item())
    votes_ = [float(z.item()) for z in votes(o,ob,out["chi"],out["global_chi"])]
    scores = summarize(task,row,b,x,(order,sheet,sign))
    calls = np.triu(cdist(x,x)<8.,12)
    live = truth(row["entries"])
    scores["seam"] = control(calls & (b["weld"]>0),live)
    scores["volumes"] = votes_
    scores["gauge"] = float(b["hand_score"])
    scores["energy"] = energy.tolist()
    scores["far"] = int(b["coarse"][2].sum())
    scores["rigid"] = int(len(b["body"][0]))
    scores["margin"] = float(energy[0]-energy[sheet])
    return scores


def subset(items):
    result = pooled(items)
    if result:
        result["seam"] = contact_table([r["seam"] for r in items])
        result["chart"] = np.bincount([r["sheet"] for r in items],minlength=4).tolist()
    return result


def view(task,label,tables):
    print(task,label,[(key,round(z["rmsd"],3),round(z["agreement"],4),round(z["reflected"],3),
                      z["hits"],z["calls"],round(z["uniform_hits"],2),
                      z["plaque"]["hits"],z["imposed"]["hits"],z["reached"]["hits"],
                      z["seam"]["hits"],z["chart"][0]) for key,z in tables.items() if z],flush=True)


def run(name,grid,steps,base=None,override=None,task_list=("R1","Scratch")):
    cfg = replace(Config(),**(override or {}))
    choices = settings(cfg,grid)
    folder = Path(".cache")/(base or name)
    folder.mkdir(exist_ok=True)
    ref = json.loads((BASE/(base+".json")).read_text()) if base else None
    o = setup("metal")
    tasks,receipts = {},[]
    for task in task_list:
        rows = [r for k in ("train","val") for r in grouped(task,k)]
        if len(set(r["key"] for r in rows))!=len(rows):
            raise ValueError("Repeated development group")
        print(task,len(rows),max(r["n"] for r in rows),flush=True)
        cache = {} if cfg.ribbon_fit else {r["key"]:prepare(r["entries"][0],task,cfg) for r in rows}
        answers = {label:[] for label in choices}
        for fold in (0,1,2,3,4,-1):
            train,validation = split_rows(rows,fold)
            control_ = None
            if cfg.ribbon_fit:
                from ribbon_control import learn
                control_ = learn(task,train,cfg)
                select = validation if base else train+validation
                cache = {r["key"]:prepare(r["entries"][0],task,cfg,control_) for r in select}
            t = time.perf_counter()
            w,bias = model(o,task,train,fold,steps,cfg,cache,folder,base is not None)
            state = digest(folder/(task+str(fold)+".npz"))
            if ref and state not in {r["state"] for r in ref["receipts"] if
                                    r["task"]==task and r["fold"]==fold and r["steps"]==steps}:
                raise ValueError("Fold state mismatch")
            receipts.append(dict(task=task,fold=fold,train=[r["key"] for r in train],
                                 check=[r["key"] for r in validation],state=state,
                                 steps=steps,prior=bias,seconds=time.perf_counter()-t,
                                 intensity_groups=control_["groups"] if control_ else []))
            print(task,fold,"fitted",round(time.perf_counter()-t,2),flush=True)
            for r in validation:
                for label,c in choices.items():
                    b = cache[r["key"]] if c==cfg else prepare(r["entries"][0],task,c,control_)
                    answers[label].append(feedback(o,task,r,b,c,w,bias))
            print(task,fold,"scored",round(time.perf_counter()-t,2),flush=True)
        tables = {}
        for label,items in answers.items():
            summary = {k:subset([q for q in items if k==("val" if q["fold"]==-1
                      else "short" if q["n"]<=85 else "medium")]) for k in ("short","medium","val")}
            tables[label] = dict(rows=items,summary=summary)
            view(task,label,summary)
        tasks[task] = tables
        del cache
        gc.collect()
        o.xp.clear_cache()
    record(name,dict(grid=grid,steps=steps,base=base,controls={k:asdict(c) for k,c in choices.items()},
                    tasks=tasks,receipts=receipts,peak=int(memory(o))))


if __name__=="__main__":
    begin()
    run(sys.argv[1],sys.argv[2],int(sys.argv[3]),None if len(sys.argv)<5 or sys.argv[4]=="-" else sys.argv[4],
        {} if len(sys.argv)<6 else json.loads(sys.argv[5]))

