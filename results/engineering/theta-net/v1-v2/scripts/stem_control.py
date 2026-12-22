# (c) 2026 Vlad-Andrei Pomirleanu
"""Within-stem distance statistics and a bounded right-handed screw fit."""

from collections import defaultdict
import numpy as np
from scipy.optimize import least_squares
from theta.holonomy import propose
from theta.config import Config
from theta.priors import RADIUS,TWIST,PHASE,HEIGHT,PITCH
from grouping import grouped
from pilots import begin,record
import sys


def distances(row,cfg=Config()):
    x = row["entries"][0]["feats"][:,:4].argmax(1)
    groups = propose(x,cfg).graph.stacks
    y = np.stack([e["X"].astype(float) for e in row["entries"]])
    for stack in groups:
        if len(stack)<3:
            continue
        a,b = stack.T
        for delta in range(1,min(10,len(stack))):
            for side in (a,b):
                diff = y[:,side[delta:]]-y[:,side[:-delta]]
                yield (0,delta),np.linalg.norm(diff,axis=-1).ravel()
        for delta in range(-min(9,len(stack)-1),min(10,len(stack))):
            u,v = (a[-delta:],b[:delta]) if delta<0 else (a[:len(a)-delta],b[delta:])
            yield (1,delta),np.linalg.norm(y[:,u]-y[:,v],axis=-1).ravel()


def fit(rows,bounded=False):
    collect = defaultdict(list)
    for row in rows:
        for key,vals in row:
            collect[key].append(vals)
    obs,table = [],{}
    for (mode,k),item in sorted(collect.items()):
        arr = np.concatenate(item)
        if len(arr)<12 or (bounded and abs(k)>(2 if mode else 4)):
            continue
        q = np.quantile(arr,[.1,.25,.5,.75,.9])
        weight = min(np.sqrt(len(arr)),50.)
        weight /= max(.75,q[3]-q[1])
        obs.append([mode,k,q[2],max(3.,weight) if bounded else weight])
        table[f"{mode}_{k}"] = dict(quantile=q.tolist(),count=len(arr))
    if len(obs)<5:
        return dict(samples=table)
    mode,k,m,w = np.asarray(obs).T
    def error(p):
        r,t,phase,h,pitch = p
        d = np.hypot(2.*r*np.sin(.5*(t*k+mode*phase)),pitch*k+mode*h)
        return w*(d-m)
    old = [RADIUS,TWIST,PHASE,HEIGHT,PITCH]
    interval = (([8.5,.46,1.3,-7.2,2.2],[11.,.69,2.,-4.,3.2]) if bounded else
                ([7.,.3,.5,-12.,1.5],[14.,.8,2.4,-3.,4.]))
    start = [9.75,.57,1.62,-5.4,2.54] if bounded else old
    model = least_squares(error,start,bounds=interval)
    return dict(samples=table,shape=model.x.tolist(),
                initial=float(np.linalg.norm(error(old))),loss=float(np.linalg.norm(model.fun)))


def run(name,bounded=False):
    result = {}
    for task in ("R1","Scratch"):
        data = grouped(task)
        cache = {r["key"]:list(distances(r)) for r in data}
        result[task] = {}
        for fold in (0,1,2,3,4,-1):
            values = {}
            for size in ("short","medium","both"):
                rows = [r for r in data if r["fold"]!=fold and (r["side"]==size or size=="both")]
                v = fit([cache[r["key"]] for r in rows],bounded)
                if fold==-1:
                    print(task,size,[round(a,4) for a in v.get("shape",[])],
                          round(v.get("initial",0),2),round(v.get("loss",0),2))
                values[size] = v
            result[task][str(fold)] = values
    record(name,dict(stem_statistics=result,bounded=bounded))


if __name__=="__main__":
    begin()
    run(sys.argv[1],"--local" in sys.argv)
