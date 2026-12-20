# (c) 2026 Vlad-Andrei Pomirleanu
"""Measure the finite-span distances on each independent training fold."""

from pilots import begin,record
from grouping import grouped,split_rows
from theta.holonomy import propose
from theta.config import Config
from collections import defaultdict
import numpy as np
import sys


def reference(row):
    x = row["entries"][0]["feats"][:,:4].argmax(1)
    v = propose(x,Config())
    y = np.stack([e["X"].astype(float) for e in row["entries"]])
    body = v.graph.body
    for gap in range(1,9):
        same = (body[gap:]==body[:-gap])&(body[gap:]>=0)
        free = (body[gap:]<0)&(body[:-gap]<0)
        d = np.linalg.norm(y[:,gap:]-y[:,:-gap],axis=-1)
        for group,mask in (("coil",free),("stem",same),("joint",~(same|free))):
            if np.any(mask):
                yield group+str(gap),d[:,mask].ravel()
    yield "radius",np.sqrt(((y-y.mean(1,keepdims=True))**2).sum(-1).mean(1))


def run(name):
    result = {}
    for task in ("R1","Scratch"):
        data = grouped(task,"train")
        blocks = {r["key"]:list(reference(r)) for r in data}
        result[task] = {}
        for fold in (*range(5),-1):
            train = [r for r in data if r["fold"]!=fold]
            study = {}
            for size in ("short","medium"):
                groups = [r for r in train if (r["n"]<=85)==(size=="short")]
                sample = defaultdict(list)
                for r in groups:
                    for part,values in blocks[r["key"]]:
                        sample[part].append(values)
                def summary(values):
                    u = np.concatenate(values)
                    return dict(count=len(u),quantile=np.quantile(u,[.1,.25,.5,.75,.9]).tolist())
                study[size] = {k:summary(v) for k,v in sample.items()}
                if fold<0:
                    for part in ("coil","stem","joint"):
                        print(task,size,part,[round(study[size][part+str(j)]["quantile"][2],3)
                              for j in range(1,9) if part+str(j) in study[size]])
            result[task][str(fold)] = study
    record(name,dict(span_statistics=result))


if __name__=="__main__":
    begin()
    run(sys.argv[1])
