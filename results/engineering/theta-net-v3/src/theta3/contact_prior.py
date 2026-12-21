# (c) 2026 Vlad-Andrei Pomirleanu
"""Local observations of a candidate contact, ordered from the lower index."""

import numpy as np


def design(v,initial,alternate,i,j):
    """Finite descriptors on upper-triangular candidates, without a target argument."""
    n = len(v.symbols)
    if n>512 or np.any(j-i<12):
        raise ValueError("Invalid pair domain")
    x = v.symbols
    graph = v.graph
    body,face = graph.body,graph.face
    mates = v.part.mates
    items = []
    def add(*cols):
        items.extend(np.asarray(col,dtype="f") for col in cols)
    def bins(z,radii):
        for r in radii:
            add(z<=r)
    def labels(q,num):
        for k in range(num):
            add(q==k)
    span = j-i
    bins(span,(13,16,24,36,60))
    bins(span/n,(.15,.35,.60,.84))
    add(v.shifted[i,j],v.raw[i,j]*.1,v.prior[i,j],v.motif[i,j],v.separation[i,j],
        np.sqrt(v.separation[i,j]),face[i]==face[j],graph.parent[face[i]]==face[j],
        graph.parent[face[j]]==face[i],graph.parent[face[i]]==graph.parent[face[j]])
    labels(v.kind[i,j]-1,4)
    for k in (i,j):
        add(body[k]<0,v.part.open[k],graph.branch[face[k]],np.tanh(.25*graph.degree[face[k]]))
        bins(graph.corner[k],(0,1,2))
        bins(np.minimum(k,n-1-k),(0,2,5))
        add(mates[k]>k)
        for t in (-1,1):
            h = np.clip(k+t,0,n-1)
            add((body[k]!=body[h]),body[h]<0,v.part.open[h])
    for u,y in enumerate((initial,alternate)):
        z = y[i]-y[j]
        r = np.linalg.norm(z,axis=1)
        add(np.exp(-r/6),np.exp(-r/15),np.exp(-r/30))
        bins(r,(7,10,14,19,25,32))
        a = np.gradient(y,axis=0)
        a /= np.maximum(np.linalg.norm(a,axis=1,keepdims=True),.1)
        d = z / np.maximum(r[:,None],.1)
        add((d*a[i]).sum(1),(d*a[j]).sum(1),(a[i]*a[j]).sum(1))
    first = len(items)
    for t in (-2,-1,0,1,2):
        a,b = i+t,j-t
        left = np.where((a>=0)&(a<n),x[np.clip(a,0,n-1)],-4)
        right = np.where((b>=0)&(b<n),x[np.clip(b,0,n-1)],-8)
        labels(left,4)
        labels(right,4)
        add(left+right==3,left+right==5)
    labels(4*x[i]+x[j],16)
    second = len(items)
    for a in range(-6,7):
        idx = i+a
        near = (idx>=0)&(idx<n)
        partner = mates[np.clip(idx,0,n-1)]
        for b in range(-6,7):
            if a==b==0:
                continue
            add(near&(partner==j+b))
    return np.ascontiguousarray(np.column_stack(items),"f"),(first,second)


def augmented(v,initial,alternate,i,j):
    """Join the base field with three observed classes of local conditions."""
    from .contact_basis import blocks
    base,cuts = design(v,initial,alternate,i,j)
    fields = blocks(v,initial,alternate,i,j)
    data = np.column_stack((base,fields["surface"],fields["partition"],fields["triplet"]))
    return np.ascontiguousarray(data,np.float32),(*cuts,base.shape[1])


def scores(v,initial,alternate,active,params):
    i,j = np.nonzero(np.triu(active,12))
    out = np.zeros_like(active,dtype="f")
    if len(i):
        columns = augmented if len(params)>315 else design
        mat,_ = columns(v,initial,alternate,i,j)
        if mat.shape[1]<len(params):
            raise ValueError("Missing descriptors")
        val = mat[:,:len(params)] @ np.asarray(params,"f")
        out[i,j] = out[j,i] = val - np.mean(val)
    return out

from pathlib import Path
from functools import lru_cache
import json


@lru_cache(maxsize=1)
def registered():
    path = Path(__file__).resolve().parents[2]/"protocol"/"ribbon.json"
    return json.loads(path.read_text())["tasks"]


def profile(cfg,family,n,control=None):
    """Read only fixed training coefficients. Folds can supply an independent fit."""
    from dataclasses import replace
    selection = registered()[family] if control is None else control
    fit = tuple(selection["shape"])
    if n<=85:
        cfg = replace(cfg,short_shape=fit)
    else:
        cfg = replace(cfg,medium_shape=fit)
    return cfg,selection


def correction(v,initial,alternate,active,selection,cfg):
    """Use one field per input. The thresholds are independent of its labels."""
    n = len(initial)
    params = selection["coefficients"]
    if n<=85:
        key,neural = "short",cfg.short_neural
    else:
        key,neural = "medium",cfg.medium_neural
    x = scores(v,initial,alternate,active,params[key])
    if n<=85:
        shift = cfg.short_access*accessible(initial,alternate,"max",cfg.short_range)
    else:
        shift = cfg.medium_access*accessible(initial,alternate,"mean",cfg.medium_range)
    amplitude = 1. if len(params[key])>315 else cfg.intensity
    return dict(intensity=amplitude*x+shift,neural_score=neural)



def accessible(initial,alternate,kind,scale):
    """Kernel on the distance to the attainable length interval in the two screw fits."""
    def radius(x):
        return np.linalg.norm(x[:,None]-x[None],axis=-1)
    a,b=radius(initial),radius(alternate)
    if kind=="min":
        distance=np.minimum(a,b)
    elif kind=="mean":
        distance=.5*(a+b)
    elif kind=="max":
        distance=np.maximum(a,b)
    else:
        raise ValueError(kind)
    # The upper capture radius is 8 angstrom.
    displacement=np.maximum(distance-8.,0.)/scale
    return np.ascontiguousarray(1./(1.+displacement**2),np.float32)

