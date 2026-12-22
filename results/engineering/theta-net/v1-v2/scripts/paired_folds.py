# (c) 2026 Vlad-Andrei Pomirleanu
"""Paired parent resampling for the exploratory training and contour comparisons."""

import sys
import numpy as np
from inputs import read
from pilots import begin,record,BASE
from protect import digest


def rows(item,task,name):
    if "translation" in item:
        for q in item["translation"][task]["rows"]:
            yield q["label"],q["parent"],q["result"][name]
    elif "training_intervals" in item:
        for q in item["training_intervals"]["windows"]:
            v=q["result"]
            yield "window_few" if v["rigid"]<3 else "window_many",q["parent"],v
        for v in item["tasks"][task][name]["rows"]:
            yield "val" if v["fold"]==-1 else "short" if v["n"]<=85 else "medium",v["key"],v
    else:
        raise ValueError("Invalid comparison")


def totals(y):
    def ratio(a,b):
        return np.divide(a,b,out=np.zeros_like(a),where=b>0)
    return dict(rmsd=y[:,1]/y[:,0],agreement=y[:,2]/y[:,0],reflected=y[:,3]/y[:,0],
                f1=ratio(2.*y[:,4],y[:,5]+y[:,6]),survived=y[:,7],
                hits=y[:,4],balance=y[:,4]-y[:,8],calls=y[:,5],seam=y[:,9])


def sample(q):
    n=q["entries"]
    return np.array([n,n*q["rmsd"],n*q["agreement"],n*q["reflected"],q["hits"],q["calls"],
                   q["pairs"],q["reached"]["hits"],q["uniform_hits"],q["seam"]["hits"]],float)


def contrasts(left,right,seed,draws=5000):
    def index(rows):
        table={(p,v["key"]):(label,v) for label,p,v in rows}
        if len(table)!=len(rows):
            raise ValueError("Nonunique row")
        return table
    l,r=index(left),index(right)
    if l.keys()!=r.keys():
        raise ValueError("Matched rows required")
    report={}
    for label in sorted({k for k,q in l.values()}):
        keys=[key for key,v in l.items() if v[0]==label]
        parents={p:i for i,p in enumerate(sorted(set(q[0] for q in keys)))}
        # A parent has one multiplicity shared by all its windows and both methods.
        n=len(parents)
        rng=np.random.default_rng(seed)
        weights=rng.multinomial(n,np.full(n,1./n),size=draws)
        w=np.vstack((np.ones(n),weights))
        for k in keys:
            if any(l[k][1][t]!=r[k][1][t] for t in ("entries","pairs","fold","n")):
                raise ValueError("Mismatched targets")
        def summarize(d):
            points=np.zeros((n,10))
            for key in keys:
                points[parents[key[0]]]+=sample(d[key][1])
            return totals(w@points)
        x,y=summarize(l),summarize(r)
        record={}
        for name,a in x.items():
            b=y[name]
            delta=b-a
            interval=np.quantile(delta[1:],(.025,.975))
            record[name]=dict(base=float(a[0]),estimate=float(b[0]),delta=float(delta[0]),
                              interval=interval.tolist(),positive=int(np.count_nonzero(delta[1:]>0)))
        report[label]=dict(parents=n,rows=len(keys),changes=record)
    return report


def compare(task,a,b,controls):
    files=[BASE/(v+".json") for v in (a,b)]
    old,new=map(read,files)
    left=list(rows(old,task,"full"))
    result={}
    for name in controls:
        right=list(rows(new,task,name))
        result[name]=contrasts(left,right,2026)
    return dict(task=task,first=a,second=b,inputs=list(map(digest,files)),draws=5000,seed=2026,
                settings=result)


if __name__=="__main__":
    begin()
    data=compare(sys.argv[2],sys.argv[3],sys.argv[4],sys.argv[5:])
    for name,blocks in data["settings"].items():
        for label,s in blocks.items():
            z=s["changes"]
            print(name,label,s["parents"],[(k,round(z[k]["delta"],4)) for k in ("rmsd","agreement","reflected","survived")],flush=True)
    record(sys.argv[1],dict(parent_intervals=data))

