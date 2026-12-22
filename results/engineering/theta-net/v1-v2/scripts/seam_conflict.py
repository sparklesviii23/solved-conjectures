# (c) 2026 Vlad-Andrei Pomirleanu
"""Measure compatibility of a supported junction with the reference planar matching."""
from collections import Counter
import sys
import numpy as np
from theta.partition import inside,WEIGHTS
from theta.ribbon import decompose
from theta.teichmuller import junctions,weld
from grouping import grouped,truth
from pilots import begin,record
from partition_scope import controls


def seam_rungs(g,seam,k):
    blocks=[]
    for body,end in seam.ends:
        w=g.stacks[body]
        cut=w[-k:] if end else w[:k]
        blocks.extend((int(i),int(j)) for i,j in cut)
    return tuple(sorted(blocks))


def excluded(a,b):
    i,j=a
    u,v=b
    return (a!=b and (i==u or i==v or j==u or j==v)) or i<u<j<v or u<i<v<j


def assess(r):
    x=r["entries"][0]["feats"][:,:4].argmax(1)
    true=truth(r["entries"])
    baseline=inside(x)
    g=decompose(baseline.mates)
    fixed,_=weld(g.stacks,junctions(g,2 if len(x)<=85 else 1,2,3,len(x)<=85))
    bodies={k for z in fixed for k,side in z.ends}
    protected=set((int(i),int(j)) for k in bodies for i,j in g.stacks[k])
    earlier={z.opposite for z in fixed}
    proposed=Counter()
    for label,(au,cg,gu,init,stack) in controls():
        w=WEIGHTS.copy()
        w[0,3]=w[3,0]=au
        w[1,2]=w[2,1]=cg
        w[2,3]=w[3,2]=gu
        mode=decompose(inside(x,w,init,stack).mates)
        for seam in junctions(mode,2,2,2,True):
            if seam.opposite in earlier:continue
            links=seam_rungs(mode,seam,2)
            proposed[(seam.opposite,links)]+=1
    counts=[]
    initial=[(int(i),int(j)) for i,j in baseline.pairs]
    for (pair,rungs),times in proposed.items():
        drop={p for p in initial if any(excluded(p,q) for q in rungs)}
        mates=baseline.mates.copy()
        for u,v in drop:
            mates[u]=mates[v]=-1
        for u,v in rungs:
            if mates[u] not in (-1,v) or mates[v] not in (-1,u):raise ValueError("Conflicting endpoint")
            mates[u],mates[v]=v,u
        updated=decompose(mates)
        if updated.genus:raise ValueError("Crossing constrained stacks")
        new,_=weld(updated.stacks,junctions(updated,2,2,2,True))
        current={s.opposite for s in new}
        mass=np.array([baseline.p[p] for p in rungs])
        counts.append(dict(hits=int(true[pair]),votes=times,removed=len(drop),
             prior=float(mass.mean()),minimum=float(mass.min()),changed=len(drop&protected),
             added=int(pair in current),lost=len(earlier-current)))
    return dict(observed=counts,n=len(x),key=r["key"],fold=r["fold"])


def measure(name):
    result={}
    for task in ("Scratch","R1"):
        items=[]
        for split in ("train","val"):
            entries=grouped(task,split)
            if task=="R1":
                entries=[r for r in entries if r["side"]=="short"]
            current=[assess(r) for r in entries]
            items+=current
            fields=[p for r in current for p in r["observed"]]
            print(task,split,len(fields),sum(c["hits"] for c in fields),flush=True)
            for k in (0,1,2,3,5,50):
                allowed=[p for p in fields if p["added"] and not p["lost"] and p["removed"]<=k]
                print(k,len(allowed),sum(c["hits"] for c in allowed),flush=True)
        result[task]=items
    record(name,dict(compatibility=result,settings=dict(controls())))


if __name__=="__main__":
    begin()
    measure(sys.argv[1])

