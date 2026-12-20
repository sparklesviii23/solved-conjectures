# (c) 2026 Vlad-Andrei Pomirleanu
import numpy as np
from omega.objective import proper_rotation
from .tiles import tile,sumall
from .operators import energy, volume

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
    bce=-sumall(o,hit*xp.log(p))/(1+hit.sum())-sumall(o,miss*xp.log1p(-p))/(1+miss.sum())
    y=(y-tile(o,y*live[:,None]).sum(0)/n)*live[:,None]
    occupied=o.float(hit.sum(1)>0)
    capacity_loss=sumall(o,((out["capacity"]-occupied)**2)*live)/n
    i=o.ids(len(x))[:,None]+idx*0
    q=o.float(b['chord'] & (idx>i+1))
    v=volume(o,y,o.clip(i.reshape(-1),0,len(x)-2),o.clip(idx.reshape(-1),1,len(x)-1))
    v=xp.tanh(.01*v.reshape(idx.shape))
    chirality=sumall(o,q*(out['chi'][:,None]-v)**2)/(1+q.sum())
    error=x@proper_rotation(o,tile(o,x),tile(o,y))-y
    return xp.sqrt(sumall(o,error*error)/n+1e-8)+sumall(o,mask*free)/mask.sum()+capacity_loss+chirality+.5*bce+.1*out['E'].mean()

