# (c) 2026 Vlad-Andrei Pomirleanu
"""Sensitivity of the planar mode to weights of complementary runs."""
from collections import defaultdict
import sys
import numpy as np
from theta.partition import inside,WEIGHTS,INIT,STACK
from theta.ribbon import decompose
from theta.teichmuller import junctions,weld
from grouping import grouped,truth
from pilots import begin,record


def controls():
    yield "reference",(1.65,3.10,.88,INIT,STACK)
    for wobble in (0.,.50,.88,1.35):
        for initiation in (.005,.02,.055,.16,.50):
            for strength in (1.5,2.8,5.):
                weight=(1.65,3.10,wobble,initiation,strength)
                if weight!=(1.65,3.10,.88,INIT,STACK):
                    yield f"s{wobble}_{initiation}_{strength}",weight
    for wc in (1.25,2.,3.1):
        for dg in (1.5,2.3,4.4):
            for wobble in (0.,.88):
                yield f"w{wc}_{dg}_{wobble}",(wc,dg,wobble,INIT,STACK)


def study(name):
    summary={}
    for task in ("Scratch","R1"):
        rows=[]
        for split in ("train","val"):
            for r in grouped(task,split):
                x=r["entries"][0]["feats"][:,:4].argmax(1)
                y=truth(r["entries"])
                probes={}
                groups=defaultdict(set)
                for k,setting in controls():
                    first,second,third,init,stack=setting
                    weights=WEIGHTS.copy()
                    weights[0,3]=weights[3,0]=first
                    weights[1,2]=weights[2,1]=second
                    weights[2,3]=weights[3,2]=third
                    p=inside(x,weights,init,stack)
                    g=decompose(p.mates)
                    search=junctions(g,2,2,2,True)
                    fitted,_=weld(g.stacks,search)
                    allpairs=set(a.opposite for a in search)
                    used=set(a.opposite for a in fitted)
                    for pair in allpairs:
                        groups[pair].add(k)
                    probes[k]=dict(candidates=len(allpairs),joined=len(used),rungs=len(p.pairs),
                        possible=sum(int(y[pair]) for pair in allpairs),hits=sum(int(y[pair]) for pair in used))
                union={k:dict(calls=sum(len(v)>=k for v in groups.values()),
                       hits=sum(int(y[p]) for p,v in groups.items() if len(v)>=k)) for k in (1,3,7,14,24,36)}
                rows.append(dict(key=r["key"],fold=r["fold"],n=len(x),side=r["side"] if split=="train" else "val",
                                 support=probes,union=union))
            print(task,split,len(rows),flush=True)
        tables={}
        for category in ("short","medium","val"):
            selected=[r for r in rows if r["side"]==category]
            stats={k:{m:sum(r["support"][k][m] for r in selected) for m in v} for k,v in probes.items()}
            bands={k:{m:sum(r["union"][k][m] for r in selected) for m in v} for k,v in union.items()}
            tables[category]=dict(settings=stats,union=bands)
            print(task,category,len(selected),stats["reference"],max(s["hits"] for s in stats.values()),
                  bands[1],bands[7],flush=True)
        summary[task]=dict(rows=rows,tables=tables)
    record(name,dict(perturbed_modes=summary,variations=dict(controls())))


if __name__=="__main__":
    begin()
    study(sys.argv[1])

