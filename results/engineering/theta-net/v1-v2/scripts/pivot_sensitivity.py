# (c) 2026 Vlad-Andrei Pomirleanu
"""Test pivot selection on interface features before drawing block operators."""

import sys
from dataclasses import replace
import numpy as np
from omega.runtime import setup
from theta.fast_prep import schur
from theta.config import Config
from two_scale import examine
from pilots import begin,record


def design(seed,n=2048):
    rng=np.random.default_rng(seed)
    ids=np.arange(n,dtype=np.int32).reshape(-1,64)
    interface=np.zeros(n,bool)
    for leaf in ids:
        interface[rng.choice(leaf,16,replace=False)]=True
    g=rng.standard_normal((n,8),dtype="f")
    g*=np.where(interface,.42,.12).astype("f")[:,None]
    x=rng.standard_normal((n,4),dtype="f")*np.float32(.68)
    return g,x,ids,interface


def select(g,x,ids,degree=0,detail=0,gate=.25,profile=None):
    n=len(g)
    def basis(f):
        return np.pad(f,((0,0),(0,48-f.shape[1])))
    piv=schur(basis(g),8)
    free=np.ones(n,bool)
    free[piv]=False
    lp=[]
    for row in ids:
        keep=row[free[row]]
        lp.append(keep[schur(basis(x[keep]),4)])
    lp=np.asarray(lp,np.int32)
    ok=free.copy()
    ok[lp]=False
    support=np.stack([row[ok[row]][:48] for row in ids])
    def masks(k):
        nbr=np.full((n,k),-1,np.int32)
        edges=[np.roll(support,d,axis=0) for d in (-1,1)]
        for t in range(1,k//2):
            edges.extend(np.roll(support,d,axis=1) for d in (-t,t))
        nbr[support.ravel()]=np.column_stack([e.ravel() for e in edges])
        return nbr
    base,extra=masks(4),masks(12)
    def layout(cap):
        def make(order,local):
            if order!=n:
                raise ValueError("Block order")
            cfg=replace(profile or Config(),local_pivots=local,refinement=degree,local_refinement=detail,detail_gate=gate)
            k=4 if local or not cap else 12
            desc=replace(cfg.layout(n),k=k,folded=False)
            anchors=lp[:,:local].copy()
            return cfg,dict(layout=desc,piv=piv,nbr=base if k==4 else extra,
                            lp=anchors,lv=np.ones_like(anchors,bool),free=free)
        return make
    return layout,piv,lp,support


def skew(rng,k):
    q=np.linalg.qr(rng.standard_normal((k,k),dtype="f"))[0]
    return q[:,::2] @ q[:,1::2].T-q[:,1::2] @ q[:,::2].T


def operands(seed,g,x,ids,support,noise):
    rng=np.random.default_rng(seed+10000)
    out=[]
    for _ in range(2):
        a=(g @ skew(rng,8)) @ g.T
        for row in ids:
            a[np.ix_(row,row)]+=(x[row] @ skew(rng,4)) @ x[row].T
        a[support,np.roll(support,-1,axis=0)]+=np.float32(.45)*rng.standard_normal(support.shape,dtype="f")
        a+=np.float32(noise)*rng.standard_normal(a.shape,dtype="f")
        out.append(a)
    return out


def evaluate(o,seed,leakage,noise,degree=0,detail=0,gate=.25,profile=None):
    g,x,ids,interface=design(seed)
    x[interface]*=np.float32(leakage)
    plan,piv,lp,support=select(g,x,ids,degree,detail,gate,profile)
    data=operands(seed,g,x,ids,support,noise)
    same=examine(o,seed,data,plan(False))
    equal=examine(o,seed,data,plan(True))
    if same["two_level"]!=equal["two_level"]:
        raise ArithmeticError("Inconsistent two-level estimate")
    return dict(order=len(g),seed=seed,leakage=leakage,noise=noise,
                global_anchors=piv.tolist(),leaf_anchors=lp.tolist(),
                global_interface=int(interface[piv].sum()),
                local_interface=int(interface[lp].sum()),same_mask=same,same_slots=equal)


def equal_support(seed):
    cfg=Config()
    g,x,ids,face=design(seed)
    x[face]=0.
    layout,piv,lp,support=select(g,x,ids,cfg.refinement,cfg.local_refinement,cfg.detail_gate)
    evidence={"pivots":piv.tolist(),"leaves":lp.tolist(),
              "global_boundary":int(face[piv].sum()),"local_boundary":int(face[lp].sum())}
    for l,name in ((0,"flat"),(4,"two_level")):
        _,meta=layout(True)(len(g),l)
        live=int((meta["nbr"]>=0).sum())
        evidence[name]=dict(width=meta["layout"].slots,residual=live)
    return evidence,(g,x,ids,support,layout(True))


def equal_budget(o,seed):
    evidence,(g,x,ids,support,make)=equal_support(seed)
    data=operands(seed,g,x,ids,support,.002)
    return dict(examine(o,seed,data,make,True),selection=evidence)


def main(key,degree,detail,gate):
    o=setup("metal")
    o.xp.set_cache_limit(250000000)
    rows=[]
    for leakage,noise in ((0.,.002),(.1,.002),(.5,.002),(1.,.002),(0.,.02)):
        for seed in (103,107,109,113,127):
            q=evaluate(o,seed,leakage,noise,degree,detail,gate)
            rows.append(q)
            print(leakage,noise,seed,q["global_interface"],q["local_interface"],
                  round(q["same_mask"]["ratio"],4),round(q["same_slots"]["ratio"],4),flush=True)
    record(key,dict(pivot_sensitivity=rows,global_gate=Config().global_gate,relief_radius=Config().relief_radius,leaf_boost=Config().leaf_boost,leaf_squares=Config().leaf_squares,refinement=degree,local_refinement=detail,detail_gate=gate))


if __name__=="__main__":
    begin()
    degree=int(sys.argv[2]) if len(sys.argv)>2 else 0
    main(sys.argv[1],degree,int(sys.argv[3]) if len(sys.argv)>3 else degree,float(sys.argv[4]) if len(sys.argv)>4 else .25)

