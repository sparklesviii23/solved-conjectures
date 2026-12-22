# (c) 2026 Vlad-Andrei Pomirleanu
"""Independent word and initialization controls for the sparse four-sheet geometry."""

import sys,time,gc
import numpy as np
from scipy.spatial import cKDTree
from pilots import begin,record
from omega.runtime import setup,reset_peak,memory
from omega import guards
from theta.model import preprocess
from theta.training import Solver
from theta.partition import inside
from theta.ribbon import decompose
from inputs import read
from register import CALIBRATION
from compare import signature
from local_scale import sheet_record
from words import planted


def counts(y):
    """Bracket all unordered clashes with an independent, single-thread spatial tree."""
    y=y.astype(float)
    neighbor=np.linalg.norm(y[1:]-y[:-1],axis=1)
    tree=cKDTree(y)
    def count(r):
        total=tree.query_ball_point(y,r,workers=1,return_length=True).sum()
        return int((total-len(y))//2-(neighbor<=r).sum())
    return [count(3.6-1.e-5),count(3.6+1.e-5)]


def collect(o,n,seed,model):
    word=planted(n,seed)
    x=word["feats"].argmax(1)
    if not (np.all(x[:18]+x[n-72:n-54][::-1]==3) and np.all(x[-15:]+x[n-54:n-39][::-1]==3)):
        raise ValueError("Missing duplex")
    o.sync()
    reset_peak(o)
    start=time.perf_counter_ns()
    b=preprocess(o,word,"R1")
    out=model.predict(b)
    o.sync(out)
    ns=time.perf_counter_ns()-start
    peak=int(memory(o))
    o.finite(out)
    arrays={k:o.numpy(out[k]).copy() for k in ("X","E","sheets")}
    details=sheet_record(arrays)
    lower_upper=[counts(q) for q in arrays["sheets"]]
    if not all(lo<=k<=hi for (lo,hi),k in zip(lower_upper,details["clashes"],strict=True)):
        raise ValueError("Independent exclusion count")
    q=inside(x)
    a=int((q.mates[:18]==n-55-np.arange(18)).sum())
    c=int((q.mates[-15:]==n-40-np.arange(15)).sum())
    return dict(order=n,seed=seed,initialization=seed%3,word=signature({"feats":word["feats"]}),
                output=signature(arrays),slots=b["layout"].slots,ns=ns,peak=peak,
                genus=int(decompose(q.mates).genus),first=a,last=c,bracket=lower_upper,**details)


if __name__=="__main__":
    begin()
    o=setup("metal")
    o.xp.set_cache_limit(250000000)
    prior=read(CALIBRATION)["by_task"]["R1"]["logit"]
    models=[Solver(o,prior,j) for j in range(3)]
    result=[]
    for n in (30000,32768):
        collect(o,n,2101,models[1])
        for seed in range(24):
            row=collect(o,n,seed,models[seed%3])
            print(n,seed,row["first"],row["last"],row["contact"],
                  row["clashes"][row["sheet"]],round(row["ns"]/1.e6,1),flush=True)
            result.append(row)
        gc.collect()
        o.xp.clear_cache()
    record(sys.argv[1],dict(word_sensitivity=result,combined=guards.high_water))

