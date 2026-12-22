# (c) 2026 Vlad-Andrei Pomirleanu
"""Measure the support of coaxial contacts on four-rung local completions."""

import sys
import numpy as np
from itertools import combinations
from theta.partition import inside
from theta.ribbon import decompose
from theta.teichmuller import junctions,seam_candidates,weld
from theta.config import Config
from grouping import grouped,truth
from gauge_study import windows
from seam_conflict import excluded
from pilots import begin,record


def proposals(part,low=.015):
    n=len(part.mates)
    if n>300:
        raise ValueError("Full marginal law required")
    p=part.p
    exit_=[()]+[np.flatnonzero(np.minimum(p[i,:-1],p[i-1,1:])>=low) for i in range(1,n)]
    enter=[np.flatnonzero(np.minimum(p[j,1:],p[j+1,:-1])>=low)+1 for j in range(n-1)]+[()]
    for i in range(1,n-2):
        for j in range(i+1,min(i+3,n-1)):
            for u in exit_[i]:
                u=int(u)
                for v in enter[j]:
                    v=int(v)
                    if abs(u-v)<12:
                        continue
                    chords=((i-1,u+1),(i,u),(j,v),(j+1,v-1))
                    key=tuple(sorted((u,v)))
                    rungs=tuple(sorted(tuple(sorted(k)) for k in chords))
                    if len({a for k in rungs for a in k})<8 or any(excluded(a,b) for a,b in combinations(rungs,2)):
                        continue
                    if j-i==2 and any(i+1 in k for k in rungs):
                        continue
                    yield key,rungs


def catalogue(x,low=.015):
    part=inside(x)
    g=decompose(part.mates)
    fixed,_=weld(g.stacks,seam_candidates(g,Config()))
    protect={a for z in fixed for a,b in z.ends}
    pinned={(int(i),int(j)) for a in protect for i,j in g.stacks[a]}
    keys=[z.opposite for z in fixed]
    full=tuple(map(tuple,part.pairs.tolist()))
    selected={}
    for pair,rungs in proposals(part,low):
        if pair in keys:
            continue
        mass=np.array([part.p[k] for k in rungs])
        m=float(mass.min())
        strength=float(mass.mean())
        removed={p for p in full if any(excluded(p,q) for q in rungs)}
        free=not (removed&pinned)
        if not free or len(removed)>4:
            continue
        loss=float(sum(part.p[z] for z in removed))
        if loss>1.5:
            continue
        candidate=part.mates.copy()
        for u,v in removed:
            candidate[u]=candidate[v]=-1
        for u,v in rungs:
            candidate[u],candidate[v]=v,u
        # The grammar has no isolated pair. Remove unattached single rungs.
        for u,v in full:
            if (u,v) in removed or (u,v) in rungs:
                continue
            if (u==0 or candidate[u-1]!=v+1) and candidate[u+1]!=v-1:
                if (u,v) in pinned:
                    free=False
                    break
                removed.add((u,v))
                candidate[u]=candidate[v]=-1
                loss+=float(part.p[u,v])
        if not free or loss>1.5:
            continue
        h=decompose(candidate)
        if h.genus:
            raise ValueError("Planar completion")
        edges={z.opposite:z for z in junctions(h,2,2,2,True)}
        target=keys+[pair]
        if not all(q in edges for q in target):
            continue
        match,_=weld(h.stacks,[edges[k] for k in target])
        if len(match)!=len(target):
            continue
        score=strength*m/(1.+loss)
        term=dict(minimum=m,mean=strength,removed=len(removed),cost=loss,score=score,
                common=sum(int(part.mates[u]==v) for u,v in rungs))
        if pair not in selected or score>selected[pair]["score"]:
            selected[pair]=term
    return keys,sorted(selected.items(),key=lambda z:-z[1]["score"])


def inspect(task,row):
    x=row["entries"][0]["feats"][:,:4].argmax(1)
    fixed,choices=catalogue(x)
    y=truth(row["entries"])
    return dict(key=row["key"],fold=row["fold"],n=len(x),start=row["start"],parent=row["parent"],
                origin=row["origin"],baseline=len(fixed),earlier=sum(int(y[p]) for p in fixed),
                options=[dict(q,positive=int(y[p])) for p,q in choices])


def study(key):
    data={}
    for task in ("R1","Scratch"):
        pool=windows(task,grouped(task)) if task=="R1" else []
        for split in ("train","val"):
            for r in grouped(task,split):
                pool.append(dict(r,origin=r["side"] if split=="train" else "val",
                                 start=0,parent=r["key"]))
        rows=[inspect(task,r) for r in pool]
        data[task]=rows
        for kind in sorted({q["origin"] for q in rows}):
            sample=[q for q in rows if q["origin"]==kind]
            print(task,kind,len(sample),sum(q["earlier"] for q in sample),flush=True)
            for k in (0,1,2,5):
                take=[p for q in sample for p in q["options"] if p["removed"]<=k]
                print(k,len(take),sum(c["positive"] for c in take),flush=True)
    record(key,dict(seam_catalogue=data))


if __name__=="__main__":
    begin()
    study(sys.argv[1])

