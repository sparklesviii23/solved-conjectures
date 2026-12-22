# (c) 2026 Vlad-Andrei Pomirleanu
"""Study the local signed-volume estimate on complete words and internal windows."""

from collections import Counter
import sys,gc,json
from dataclasses import replace,asdict
from pathlib import Path
import numpy as np
from fragments import cut
from theta.partition import inside
from theta.config import Config
from theta.model import prepare,trunk,geometry
from theta.chirality import votes
from omega.runtime import setup,memory
from omega.geometry import volume
from grouping import grouped,split_rows
from calibrate_chains import feedback,subset
from ribbon_control import learn
from pilots import begin,record,BASE
from inputs import read
from protect import digest


def windows(task,rows):
    """Select a unique window with many internal rungs and few external mates."""
    words = [r["entries"][0]["feats"][:,:4].argmax(1) for r in rows]
    partners = [inside(x).mates for x in words]
    packed = [x.astype("u1").tobytes() for x in words]
    out = []
    for length in (45,48,52):
        seen = Counter(x[i:i+length] for x in packed for i in range(len(x)-length+1))
        for r,x,p in zip(rows,packed,partners,strict=True):
            scores = []
            for i in range(len(x)-length+1):
                if seen[x[i:i+length]]!=1:
                    continue
                q=p[i:i+length]
                count=int(((q>=i)&(q<i+length)).sum())
                external=int((q>=0).sum())-count
                scores.append((count-2*external,-external,-i))
            if scores:
                _,ext,i=max(scores)
                view=cut(r,-i,length,task)
                view.update(external=-ext,origin="window")
                out.append(view)
    return out


def statistics(o,b,ref):
    near,far,raw = (float(k.item()) for k in votes(o,b,ref["chi"],ref["global_chi"]))
    local = ref["chi"]
    first = b.get("vote_initial",b["initial"])
    second = b.get("vote_other",b["other"])
    def signed(x):
        return o.xp.tanh(volume(o,x/5.9,b["stars"]))
    va,vb = signed(first),signed(second)
    valid = o.float(b["star_valid"])
    cost = (vb-va)*(vb+va-2.*local)*valid
    fit = 2.*(va-vb)*local*valid
    results = dict(near=near,far=far,raw=raw,fit=float(fit.mean().item()),
                   gauge=float(b["hand_score"]),chosen=float(ref["polarity"].item()))
    stiff=b["body"][2]
    for key,m in (("flex",1.-stiff),("rigid",stiff),
                  ("boundary",1.-stiff*stiff[b["stars"]].min(1) if not o.is_torch else 1.-stiff)):
        results[key]=float((m*cost).mean().item())
    results["weighted"]=float((cost*o.xp.abs(local)).mean().item())
    return results


def axial_reference(host,ref,scale):
    """Measure the orientation target and the O(3) optimum on the two initial fields."""
    def value(x,y):
        a,b=x.astype(float),y.astype(float)
        a,b=a-a.mean(0),b-b.mean(0)
        h=a.T@b/np.sqrt((a*a).sum()*(b*b).sum()+1.e-12)
        d=float(np.linalg.det(h))
        return d/np.sqrt(d*d+scale*scale)

    rows=np.array([[value(host[q],v["X"]) for q in ("initial","other")] for v in ref])
    return dict(smooth=rows.mean(0).tolist(),improper=(rows<0).mean(0).tolist())


def score(o,r,task,w,bias,cfg,fit):
    host=prepare(r["entries"][0],task,cfg,fit)
    b=o.convert(host)
    s,site,raw=trunk(o,w,b,cfg)
    ref=geometry(o,w,b,s,site,raw,bias,False,cfg,False)
    o.finite(ref)
    stats=statistics(o,b,ref)
    sign=stats["chosen"]>=0.
    alt=dict(b,hand_score=1.,hand_weight=(-100. if sign else 100.))
    other=geometry(o,w,alt,s,site,raw,bias,False,cfg,False)
    o.finite(other)
    if (float(other["polarity"].item())>=0.)==sign:
        raise ValueError("Both choices required")
    choices=(ref,other) if sign else (other,ref)
    both=[feedback(o,task,r,host,cfg,w,bias,q) for q in choices]
    return dict(parent=r["parent"],start=r["start"],n=r["n"],fold=r["fold"],key=r["key"],
                origin=r["origin"],external=r["external"],votes=stats,far=both[0]["far"],
                stems=both[0]["rigid"],signs=both,
                target=axial_reference(host,r["entries"],cfg.signed_floor))


def report(rows):
    groups = {}
    for q in rows:
        k = q["origin"]
        if k!="val":
            k += "_few" if q["stems"]<3 else "_many"
        groups.setdefault(k,[]).append(q)
    return {k:subset([q["signs"][int(q["votes"]["chosen"]<0.)] for q in v]) for k,v in groups.items()}


def run(key,training,settings,tasks=("R1","Scratch")):
    ref=read(BASE/(training+".json"))
    cfg=replace(Config(),**{k:tuple(v) if type(v) is list else v for k,v in settings.items()})
    o=setup("metal")
    results={}
    for task in tasks:
        parents=grouped(task)
        pool=windows(task,parents)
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
                data.append(score(o,q,task,w,info["prior"],cfg,fit))
            print(task,fold,len(data),flush=True)
            gc.collect()
        results[task]=dict(rows=data,summary=report(data))
        for k,r in results[task]["summary"].items():
            print(task,k,round(r["rmsd"],3),round(r["agreement"],4),round(r["reflected"],4),
                  r["hits"],r["calls"],r["reached"]["hits"],flush=True)
    record(key,dict(gauges=results,base=training,config=asdict(cfg),peak=int(memory(o))))


if __name__=="__main__":
    begin()
    run(sys.argv[1],sys.argv[2],json.loads(sys.argv[3]) if len(sys.argv)>3 else {},tuple(sys.argv[4:]) or ("R1","Scratch"))

