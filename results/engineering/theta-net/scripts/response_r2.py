# (c) 2026 Vlad-Andrei Pomirleanu
"""Proper equivariant response fitted to training residuals before bond relaxation."""

from collections import defaultdict
from dataclasses import replace
from pathlib import Path
import numpy as np
from scipy.linalg import solve
from theta.model import prepare,forward
from theta.config import Config
from inputs import dataset,read
from omega.runtime import setup
from pilots import begin,record,BASE
from protect import digest
import sys


def features(x,b,h,d0):
    """Polynomial and local displacement fields in the current frame."""
    m = b.astype("f")
    cov = (x.T@x)/((x*x).sum()+1.e-6)
    count = m.sum(1,keepdims=True)
    near = m@x/np.maximum(count,1.)-x
    center = (m*h.T)@x/np.maximum(m@h,1.)-x
    ll = (m@m)*h.T*h
    intra = ll@x/np.maximum(ll.sum(1,keepdims=True),1.)-h*x
    v = [x,x@cov,x@cov@cov,near,near@cov,h*x,(h*x)@cov,h*near,center,intra]
    heavy = m*(1.-h.T)
    ext = heavy@x/np.maximum(heavy.sum(1,keepdims=True),1.)-x
    arm = (m@near)/np.maximum(count,1.)
    z = x[:,None]-x[None]
    r = np.sqrt((z*z).sum(2)+1.e-6)
    far = (m==0)&(~np.eye(len(x),dtype=bool))
    delta = (d0/r-1.)*far
    discrepancy = ((delta[...,None]*z).sum(1))/len(x)
    pairs = ((far&(r<2.) & (h+h.T>0))[...,None]*z).sum(1)
    v.extend((ext,arm,h*arm,discrepancy,h*discrepancy,pairs))
    for base in (1.-h,h):
        for i in (0,1,2,3):
            ind = base*(heavy.sum(1,keepdims=True)==i)
            v.extend((ind*near,ind*x))
    f = np.stack(v,2)
    return f-f.mean(0,keepdims=True)


def projection(x,m,f,regular=.015):
    i,j = np.nonzero(np.triu(m,1))
    u = x[i]-x[j]
    u /= np.maximum(np.linalg.norm(u,axis=1,keepdims=True),.01)
    e = np.eye(len(x))
    a = ((e[i]-e[j])[:,:,None]*u[:,None,:]).reshape(len(u),-1)
    inv = solve(a@a.T+regular*np.eye(len(a)),a,assume_a="pos")
    return f - (a.T@(inv@f.reshape(len(x)*3,-1))).reshape(f.shape)


def regression(rows,cols,penalty,rounds=5):
    coef = np.zeros(cols)
    for it in range(rounds):
        lhs = np.zeros((cols,cols))
        rhs = np.zeros(cols)
        for x,m,_,y,_,features in rows:
            f=features[...,:cols]
            z=x+f@coef
            u,_,v=np.linalg.svd(y.T@z)
            u[:,2]*=np.linalg.det(u@v)
            aligned=y@u@v
            norm=np.sqrt(((z-aligned)**2).sum()/len(z)+.05)
            target=(aligned-x).ravel()
            design=f.reshape(-1,cols)
            lhs += design.T@design/(len(z)*norm)
            rhs += design.T@target/(len(z)*norm)
        coef=solve(lhs+len(rows)*penalty*np.eye(cols),rhs,assume_a="pos")
    return coef.astype("f")


def batch(packed,coef,rate,steps):
    x,m,ell,y,f,_ = map(np.stack,zip(*packed,strict=True))
    z=x+rate*(f[...,:len(coef)]@coef)
    weight=.82/np.maximum(m.sum(2,keepdims=True),1.)
    for it in range(steps):
        delta=z[:,:,None]-z[:,None]
        length=np.sqrt((delta*delta).sum(-1)+1.e-6)
        drive=m*(ell/length-1.)
        z=z+weight*(drive[...,None]*delta).sum(2)
    z=z-z.mean(1,keepdims=True)
    u,_,v=np.linalg.svd(z.swapaxes(1,2)@y)
    det=np.linalg.det(u@v)
    u[:,:,2]*=det[:,None]
    error=z@(u@v)-y
    rmsd=np.sqrt((error*error).sum(2).mean(1))
    r=np.linalg.norm(z[:,:,None]-z[:,None],axis=-1)
    true=np.linalg.norm(y[:,:,None]-y[:,None],axis=-1)
    bond=(m*abs(r-true)).sum((1,2))/m.sum((1,2))
    nonbond=(m==0)&(~np.eye(m.shape[1],dtype=bool))
    clashes=(nonbond&(r<1.)).sum((1,2))/nonbond.sum((1,2))
    return np.stack((rmsd,bond,clashes,det<0),1)


def run(key,names):
    o=setup("metal")
    cfg=replace(Config(),bond_rule=())
    task="R2"
    cases=dataset(task)
    bias=read("protocol/prior.json")["by_task"][task]["logit"]
    data=defaultdict(list)
    rows=[]
    for name in names:
        path=Path(".cache")/(name+".npz")
        if digest(path)!=read(BASE/(name+".json"))["state"]:
            raise ValueError("Invalid training state")
        w=o.convert(dict(np.load(path)))
        for side in ("train","val"):
            for e in cases[side]:
                b=prepare(e,task,cfg)
                q=forward(o,w,o.convert(b),bias,cfg=cfg)
                x,d0=o.numpy(q["X"]).copy(),o.numpy(q["d0"]).copy()
                ell=d0+cfg.bond_blend*(b["covalent"]-d0)
                m=b["bond"].astype("f")
                f=features(x,m,e["feats"][:,0:1].astype("f"),d0)
                y=e["X"].astype("f")
                y=y-y.mean(0)
                if side=="train":
                    rows.append((x,m,ell,y,f,projection(x,m,f)))
                else:
                    data[(name,len(x))].append((x,m,ell,y,f,f))
            print(name,side,len(cases[side]),flush=True)
    fits = []
    for cols in (3,10,16,32):
        for penalty in (.002,.02,.1):
            coef=regression(rows,cols,penalty)
            grid=[]
            for rate,steps in [(0.,0),(.5,4),(1.,6),(1.,12),(1.5,12),(.75,8)]:
                scores={k:batch(p,coef,rate,steps) for k,p in data.items()}
                means={n:np.vstack([v for k,v in scores.items() if k[0]==n]).mean(0).tolist() for n in names}
                pooled=np.mean(list(means.values()),0).tolist()
                grid.append(dict(rate=rate,steps=steps,mean=pooled,by_state=means))
            fits.append(dict(cols=cols,penalty=penalty,coefficients=coef.tolist(),grid=grid))
            print(cols,penalty,[(round(q["mean"][0],5),round(q["mean"][1],5),
                                 round(q["mean"][2],6)) for q in grid],flush=True)
    record(key,dict(states=names,rows=len(rows),task=task,control="tangent",fits=fits))


if __name__=="__main__":
    begin()
    run(sys.argv[1],sys.argv[2:])

