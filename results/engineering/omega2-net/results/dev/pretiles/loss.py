# (c) 2026 Vlad-Andrei Pomirleanu
import numpy as np
from omega.objective import proper_rotation
from .operators import energy

def prior(training):
    hits=0
    count=0
    for sample in training:
        x=sample["X"]
        i,j=np.triu_indices(len(x),12)
        hits+=int((((x[i]-x[j])**2).sum(1)<64).sum())
        count+=len(i)
    return float(np.log((hits+.5)/(count-hits+.5)))

def loss(o,b,out,y):
    xp=o.xp
    live=o.float(b['live'])
    n=live.sum()
    idx=b['index']
    x=out['X']
    d=xp.sqrt(((y[:,None]-y[idx])**2).sum(-1)+1e-6)
    mask=out['mask']
    p=out['P']
    free=energy(o,d,p,out['d1'],out['d0'],.6,1.5)
    nonlocal_mask=mask*o.float(xp.abs(idx-o.ids(len(x))[:,None])>=12)
    hit=nonlocal_mask*o.float(d<8)
    miss=nonlocal_mask-hit
    bce=-(hit*xp.log(p)).sum()/(1+hit.sum())-(miss*xp.log1p(-p)).sum()/(1+miss.sum())
    y=(y-(y*live[:,None]).sum(0)/n)*live[:,None]
    occupied=o.float(hit.sum(1)>0)
    capacity_loss=(((out["capacity"]-occupied)**2)*live).sum()/n
    error=x@proper_rotation(o,x,y)-y
    return xp.sqrt((error*error).sum()/n+1e-8)+(mask*free).sum()/mask.sum()+capacity_loss+.5*bce+.1*out['E'].mean()

