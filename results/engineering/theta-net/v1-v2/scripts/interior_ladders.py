# (c) 2026 Vlad-Andrei Pomirleanu
"""Measure nested and disjoint internal ladders without a central reflection constraint."""

import sys,time
from statistics import median
import numpy as np
from theta.partition import _inside
from theta.ribbon import decompose
from pilots import begin,record

PLANTS=(
    (513,((38,175,19),(261,500,18))),
    (1025,((33,978,27),(87,331,21),(401,830,23))),
    (4097,((9,3890,27),(649,2719,24),(788,2620,20))),
    (10000,((31,9974,29),(1291,9194,26),(1459,7986,23),(1504,3706,20))),
    (16384,((199,15653,25),(1372,6900,23),(7031,15284,21))),
    (30000,((476,29975,27),(1390,25375,25),(5671,10103,23),(12001,24300,21))),
    (32768,((81,32324,29),(548,27073,25),(8346,22317,23))),
    (32867,((43,32811,26),(1092,29741,22),(1823,21171,20))),
)


def plant(n,pairs,seed):
    x=np.random.default_rng([n,seed]).integers(0,4,n,dtype=np.uint8)
    assigned=np.zeros(n,bool)
    for i,j,r in pairs:
        u,v=i+np.arange(r),j-np.arange(r)
        if i<0 or j>=n or v[-1]<=u[-1] or assigned[u].any() or assigned[v].any():
            raise ValueError("Invalid planting")
        x[v]=3-x[u]
        assigned[u]=assigned[v]=True
    return x


def run(n,pairs,seed,repeats=3):
    x=plant(n,pairs,seed)
    times=[]
    for _ in range(repeats+1):
        start=time.perf_counter_ns()
        z=_inside(x)
        times.append(time.perf_counter_ns()-start)
    ref=_inside(x,reference=True)
    fields=("p","open","mates","mass","far")
    mismatches={k:int(np.count_nonzero(getattr(z,k).view(np.uint8)!=getattr(ref,k).view(np.uint8)))
                for k in fields}
    if z.statistics!=ref.statistics or (z.log_z,z.log_mode)!=(ref.log_z,ref.log_mode):
        raise ValueError("Prefix law discrepancy")
    recovered=[int(np.count_nonzero(z.mates[i:i+r]==j-np.arange(r))) for i,j,r in pairs]
    out=dict(order=n,ladders=pairs,seed=seed,changed_bytes=mismatches,
             span=max(j-i for i,j,_ in pairs),recovered=recovered,
             genus=decompose(z.mates).genus,ns=times,median_ms=median(times[1:])*1.e-6)
    return out


if __name__=="__main__":
    begin()
    evidence=[]
    for n,pairs in PLANTS:
        for seed in (2,11,101):
            row=run(n,pairs,seed)
            evidence.append(row)
            print(n,seed,row["recovered"],row["span"],row["genus"],round(row["median_ms"],3),flush=True)
    record(sys.argv[1],dict(interior_ladders=evidence))

