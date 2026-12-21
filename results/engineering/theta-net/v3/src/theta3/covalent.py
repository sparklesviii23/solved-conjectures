# (c) 2026 Vlad-Andrei Pomirleanu
"""An observed edge class and a training median for the terminal bond constraint."""

import json
from pathlib import Path
from functools import lru_cache
import numpy as np


def classes(x,bond):
    atom = x[:,:5].argmax(1)
    count = bond.sum(1)
    code = 8*atom+count
    touches = bond.astype("f")@x[:,:5]
    strength = 4.*x[:,10:15]/np.maximum(touches,1.)
    order = strength[:,atom]
    level = np.rint(2*np.minimum(order,order.T)).clip(0,7).astype(int)
    i,j = np.nonzero(np.triu(bond,1))
    a,b = np.minimum(code[i],code[j]),np.maximum(code[i],code[j])
    return i,j,(a*64+b)*8+level[i,j]


@lru_cache(maxsize=1)
def medians():
    path = Path(__file__).resolve().parents[2]/"protocol"/"bonds.json"
    d = json.loads(path.read_text())
    return {int(k):v for k,v in d["lengths"].items()}


def metric(x,bond,prior):
    i,j,group = classes(x,bond)
    lookup = medians()
    out = prior.copy()
    for u,v,h in zip(i,j,group,strict=True):
        if h in lookup:
            out[u,v] = out[v,u] = lookup[h]
    return np.ascontiguousarray(out,np.float32)



def response(o,x,m,h,d0):
    """Sixteen equivariant displacements. The origin is the center of the input frame."""
    from omega.ops import norm
    count = m.sum(1,keepdims=True)
    cov = (x.T@x)/((x*x).sum()+1.e-6)
    near = m@x/o.clip(count,1.,1.e6)-x
    center = (m*h.T)@x/o.clip(m@h,1.,1.e6)-x
    ll = (m@m)*h.T*h
    intra = ll@x/o.clip(ll.sum(1,keepdims=True),1.,1.e6)-h*x
    v = [x,x@cov,x@cov@cov,near,near@cov,h*x,(h*x)@cov,h*near,center,intra]
    heavy = m*(1.-h.T)
    ext = heavy@x/o.clip(heavy.sum(1,keepdims=True),1.,1.e6)-x
    arm = (m@near)/o.clip(count,1.,1.e6)
    z = x[:,None]-x[None]
    r = norm(o,z,1.e-6)
    far = (m==0)&(o.eye(len(x))==0.)
    delta = (d0/r-1.)*o.float(far)
    discrepancy = ((delta[...,None]*z).sum(1))/len(x)
    pairs = (o.float(far&(r<2.) & (h+h.T>0))[...,None]*z).sum(1)
    v.extend((ext,arm,h*arm,discrepancy,h*discrepancy,pairs))
    f = o.stack(v,2)
    return f-f.mean(0,keepdims=True)


def polish(o,b,x,m,d0,ell,scale,cfg):
    """Limit nonbond approach while restoring the lengths of the local graph."""
    from omega.ops import norm
    x=x-x.mean(0)
    f=response(o,x,m,b["hydrogen"],d0)
    rule=o.array(cfg.bond_rule,o.fp)
    x=x+cfg.response_rate*(f@rule)
    allowed=o.float((m==0.)&(o.eye(len(m))==0.))
    for _ in range(cfg.response_steps):
        delta=x[:,None]-x[None]
        length=norm(o,delta,1.e-6)
        drive=m*(ell/length-1.)
        force=o.clip(cfg.response_radius/length-1.,0.,1.e6)*allowed
        drive=drive+.38*force/o.clip(force.sum(1,keepdims=True),1.,1.e6)
        x=x+scale*(drive[...,None]*delta).sum(1)
    for _ in range(4):
        delta=x[:,None]-x[None]
        drive=m*(ell/norm(o,delta,1.e-6)-1.)
        x=x+scale*(drive[...,None]*delta).sum(1)
    return x




def surroundings(x,bond,i,j):
    """A symmetric two-neighbourhood description of a covalent edge."""
    types=x[:,:5].argmax(1)
    count=bond.sum(1)
    e=np.eye(5)[types]
    coord=np.eye(5)[np.clip(count,0,4)]
    inner=bond.astype(float)@e
    degree=bond.astype(float)@coord
    strength=x[:,10:15].astype(float)*4.
    second=bond.astype(float)@inner-count[:,None]*e
    adj=bond.astype(int)
    square=adj@adj
    cubic=square@adj
    fourth=square@square
    rings=np.column_stack(((square[i,j]>0),(cubic[i,j]>count[i]+count[j]-1),fourth[i,j]>0))
    def describe(u,v):
        return np.column_stack((inner[u]-e[v],degree[u]-coord[v],second[u]-(inner[v]-e[u]),
                 strength[u]-inner[u],(count[u]==3)&(types[u]==1),coord[u]))
    a,b=describe(i,j),describe(j,i)
    return np.column_stack((np.ones(len(i)),rings,a+b,np.abs(a-b),a[:,:5]*b[:,:5]))

@lru_cache(None)
def classes_fit():
    p=Path(__file__).resolve().parents[2]/"protocol/contacts.json"
    return json.loads(p.read_text())["bond_response"] if p.is_file() else {}

def corrected(x,bond,prior):
    d=metric(x,bond,prior)
    fit=classes_fit()
    if not fit:return d
    i,j,g=classes(x,bond)
    features=surroundings(x,bond,i,j)
    for code in np.unique(g):
        row=fit.get(str(code))
        if row is None:continue
        take=g==code
        values=row["center"]+np.clip(features[take]@np.asarray(row["coef"]),-.05,.05)
        d[i[take],j[take]]=d[j[take],i[take]]=values
    return d
