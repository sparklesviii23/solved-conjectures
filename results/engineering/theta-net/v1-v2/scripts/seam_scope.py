# (c) 2026 Vlad-Andrei Pomirleanu
"""Measure the support of candidate coaxial continuations independent of the fit."""
import sys
import numpy as np
from theta.partition import inside
from theta.ribbon import decompose
from theta.teichmuller import junctions,weld
from grouping import grouped,truth
from pilots import begin,record


def study(name):
    reports={}
    for task in ("R1","Scratch"):
        data=[]
        for split in ("train","val"):
            for r in grouped(task,split):
                x=r["entries"][0]["feats"][:,:4].argmax(1)
                g=decompose(inside(x).mates)
                y=truth(r["entries"])
                probes={}
                for length in (1,2,3):
                    for gap in (1,2,3,4,6,8):
                        search=junctions(g,gap,length,length,True)
                        fitted,_=weld(g.stacks,search)
                        pairs=set(a.opposite for a in search)
                        used=set(a.opposite for a in fitted)
                        probes[f"w{length}_{gap}"]=dict(candidates=len(pairs),joined=len(used),
                            possible=sum(int(y[p]) for p in pairs),hits=sum(int(y[p]) for p in used))
                data.append(dict(key=r["key"],fold=r["fold"],n=len(x),side=r["side"] if split=="train" else "val",
                                 stems=len(g.stacks),support=probes))
        summary={}
        for category in ("short","medium","val"):
            rows=[r for r in data if r["side"]==category]
            stats={k:{m:sum(r["support"][k][m] for r in rows) for m in v} for k,v in probes.items()}
            summary[category]=stats
            print(task,category,len(rows),[(k,v["candidates"],v["possible"],v["hits"]) for k,v in stats.items()
                   if k.startswith("w2")],flush=True)
        reports[task]=dict(rows=data,summary=summary)
    record(name,dict(seam_support=reports))


if __name__=="__main__":
    begin()
    study(sys.argv[1])

