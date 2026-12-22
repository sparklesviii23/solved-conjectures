# (c) 2026 Vlad-Andrei Pomirleanu
"""Gauge sensitivity on disjoint short words cut from training groups only."""

from collections import Counter
import json
from pathlib import Path
import sys
import gc
import numpy as np
from dataclasses import replace,asdict
from inputs import signature,read
from pilots import begin,record,BASE
from grouping import grouped,split_rows
from theta.config import Config
from theta.model import prepare,trunk,geometry
from theta.chirality import votes
from omega.runtime import setup,memory
from ribbon_control import learn
from pilot_chains import model
from calibrate_chains import feedback,subset
from protect import digest


def cut(row,start,n,task):
    items = [dict(feats=e["feats"][start:start+n].copy(),X=e["X"][start:start+n].copy())
             for e in row["entries"]]
    return dict(n=n,fold=row["fold"],entries=items,key=signature(items[0],task),
                start=start,parent=row["key"],side="short")


def windows(task,rows):
    """Retain at most one start per length and parent. Reject repeated words."""
    out = []
    for n in (42,48,54,60):
        seen = Counter()
        for row in rows:
            x = row["entries"][0]["feats"][:,:4].argmax(1).astype("u1").tobytes()
            seen.update(x[i:i+n] for i in range(len(x)-n+1))
        for row in rows:
            if row["n"]<=n or row["fold"]==-1:
                continue
            x = row["entries"][0]["feats"][:,:4].argmax(1).astype("u1").tobytes()
            m = row["n"]-n+1
            j = (int(row["key"][:8],16)+n*109)%m
            for offset in range(m):
                i = (j+offset)%m
                if seen[x[i:i+n]]==1:
                    out.append(cut(row,i,n,task))
                    break
    return out


def evaluate(o,r,task,w,bias,cfg,fit):
    """Measure both signs on the same trunk output. The target enters only the score."""
    host = prepare(r["entries"][0],task,cfg,fit)
    b = o.convert(host)
    s,site,raw = trunk(o,w,b,cfg)
    ref = geometry(o,w,b,s,site,raw,bias,False,cfg,False)
    o.finite(ref)
    z = [float(t.item()) for t in votes(o,b,ref["chi"],ref["global_chi"])]
    polarity = float(ref["polarity"].item())
    # Choose the opposite fit by changing only the additive sign margin.
    alt = dict(b,hand_score=1.,hand_weight=(-100. if polarity>=0. else 100.))
    other = geometry(o,w,alt,s,site,raw,bias,False,cfg,False)
    o.finite(other)
    if (float(other["polarity"].item())>=0.)==(polarity>=0.):
        raise ValueError("Both signs required")
    choices = (ref,other) if polarity>=0. else (other,ref)
    both = [feedback(o,task,r,host,cfg,w,bias,out) for out in choices]
    return dict(parent=r["parent"],start=r["start"],n=r["n"],fold=r["fold"],key=r["key"],
                votes=z,gauge=host["hand_score"],far=both[0]["far"],stems=both[0]["rigid"],
                polarity=polarity,signs=both)


def report(rows):
    rules = dict(model=lambda r:r["polarity"],local=lambda r:r["votes"][0],
                 raw=lambda r:r["votes"][2],near_raw=lambda r:r["votes"][0]+r["votes"][2],
                 first=lambda r:1.,other=lambda r:-1.)
    table = {}
    for key,rule in rules.items():
        stats = {}
        for label,check in (("few",lambda r:r["stems"]<3),
                            ("several",lambda r:r["stems"]>=3)):
            vals = [r["signs"][int(rule(r)<0.)] for r in rows if check(r)]
            if vals:
                stats[label] = subset(vals)
        table[key] = stats
    return table


def run(key,source,options):
    ref = read(BASE/(source+".json"))
    cfg = replace(Config(),**options)
    o = setup("metal")
    folder = Path(".cache")/source
    tasks = {}
    for task in ("R1","Scratch"):
        rows = grouped(task)
        pool = windows(task,rows)
        stats = []
        print(task,source,len(pool),flush=True)
        for fold in range(5):
            train,check = split_rows(rows,fold)
            sub = [r for r in pool if r["fold"]==fold]
            receipt, = [v for v in ref["receipts"] if v["fold"]==fold and v["task"]==task]
            if receipt["state"]!=digest(folder/(task+str(fold)+".npz")):
                raise ValueError("Fold state digest")
            if receipt["train"]!=[r["key"] for r in train]:
                raise ValueError("Incorrect grouping")
            fit = learn(task,train,cfg)
            w,bias = model(o,task,train,fold,ref["steps"],cfg,None,folder,True)
            stats.extend(evaluate(o,r,task,w,bias,cfg,fit) for r in sub)
            print(task,fold,len(sub),flush=True)
            gc.collect()
        tables = report(stats)
        for k,r in tables.items():
            print(task,k,[(z,round(t["rmsd"],3),round(t["agreement"],4),round(t["reflected"],4),
                           t["hits"],t["calls"],t["reached"]["hits"]) for z,t in r.items()],flush=True)
        tasks[task] = dict(rows=stats,summary=tables)
    record(key,dict(fragments=tasks,base=source,settings=asdict(cfg),peak=int(memory(o))))


if __name__=="__main__":
    begin()
    run(sys.argv[1],sys.argv[2],json.loads(sys.argv[3]) if len(sys.argv)>3 else {})

