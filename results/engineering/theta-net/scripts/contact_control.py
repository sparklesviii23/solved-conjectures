# (c) 2026 Vlad-Andrei Pomirleanu
"""Conditional contact intensity on paired strata and validation observations."""

import sys
from pathlib import Path
from dataclasses import replace
import numpy as np
from scipy.optimize import minimize
from theta.model import prepare,forward
from theta.holonomy import propose
from theta.contact_prior import design
from theta.config import Config
from grouping import grouped,truth,split_rows
from inputs import read,serialize,AUTHOR
from omega.runtime import setup
from pilots import begin,record,BASE
from protect import digest


def count_masses(rows):
    words = [r["entries"][0]["feats"][:,:4].argmax(1) for r in rows]
    def kernel(x,y):
        a,b = sorted((x,y),key=len)
        if len(a)<.77*len(b):
            return 0.
        matched = np.max((np.lib.stride_tricks.sliding_window_view(b,len(a))==a).sum(1))
        return np.exp(-12.*(1.-matched/len(b)))
    gram = np.asarray([[kernel(w,z) for z in words] for w in words])
    mass = 1./gram.sum(1)
    return mass/mass.mean()


def observations(row,cfg,extended=False):
    e = row["entries"][0]
    b = prepare(e,"R1",cfg)
    v = propose(e["feats"][:,:4].argmax(1),cfg)
    i,j = np.nonzero(np.triu(b["active"],12))
    from theta.contact_prior import augmented
    columns = augmented if extended else design
    matrix,cols = columns(v,b["initial"],b["other"],i,j)
    gold = truth(row["entries"])[i,j].astype("f")
    if len(i)==0:
        raise ValueError("No accessible sample")
    return dict(feature=matrix,cut=cols,hits=gold,src=i,dst=j)


def fit(features,cols,ridge,balanced=False):
    """Fit a conditional exponential family. The unit of weight is one input."""
    active = [r for r in features if np.any(r["hits"])]
    count = np.asarray([len(r["hits"]) for r in active])
    start = np.cumsum(np.r_[0,count[:-1]])
    ids = np.repeat(np.arange(len(count)),count)
    z = np.ascontiguousarray(np.vstack([r["feature"][:,:cols] for r in active]),"f")
    gold = np.concatenate([r["hits"]/r["hits"].sum() for r in active]).astype(float)
    weights = np.array([r["mass"] for r in active],float) if balanced else None
    def objective(x):
        a = (z @ x.astype("f")).astype(float)
        peak = np.maximum.reduceat(a,start)
        intensity = np.exp(a-peak[ids])
        mass = np.add.reduceat(intensity,start)
        ll = np.sum(peak+np.log(mass))-a @ gold
        diff = intensity/mass[ids]-gold
        if balanced:
            ll = weights @ (peak+np.log(mass)-np.add.reduceat(a*gold,start))
            diff *= weights[ids]
        g = (z.T @ diff.astype("f")).astype(float)
        return ll+.5*ridge*(x@x),g+ridge*x
    sol = minimize(objective,np.zeros(cols),jac=True,method="L-BFGS-B",
                   options=dict(maxiter=70,ftol=1.e-8))
    if not np.isfinite(sol.fun):
        raise ValueError("Conditional fit")
    return sol.x.astype("f")


def predict(field,beta,live,n):
    """Three non-overlapping patch centers and their local support."""
    i,j = live["src"],live["dst"]
    z = np.asarray(field,dtype="f")
    m = np.zeros((n,n),"f")
    m[i,j] = np.maximum(z,0.)
    ext = np.pad(m,1)
    merit = z.copy()
    for a,c in ((1,0),(-1,0),(0,1),(0,-1),(1,1),(1,-1),(-1,1),(-1,-1)):
        merit += (.12 if a*c else .20)*ext[i+1+a,j+1+c]
    mask = z>beta
    result = np.zeros_like(mask)
    peaks = []
    for _ in range(3):
        if not mask.any():
            break
        k = np.argmax(np.where(mask,merit,-np.inf))
        di,dj = np.abs(i-i[k]),np.abs(j-j[k])
        result |= (di<=1)&(dj<=1)&mask
        peaks.append(k)
        mask &= (di>=6)|(dj>=6)
    return int(live["hits"][result].sum()),int(result.sum()),int(live["hits"][peaks].sum())


def coefficients(samples):
    cols = (*samples[0]["cut"],samples[0]["feature"].shape[1])
    return {str(k)+"_"+str(reg):fit(samples,k,reg) for k in cols for reg in (.4,2.,10.)}


def run(name,base):
    cfg = replace(Config(),ribbon_fit=False)
    source = read(BASE/(base+".json"))
    tasks,estimates = {},{}
    o = setup("metal")
    for task in ("R1","Scratch"):
        rows = [r for side in ("train","val") for r in grouped(task,side)]
        fields = {r["key"]:observations(r,cfg) for r in rows}
        table = {}
        estimates[task] = {}
        for fold in (0,1,2,3,4,-1):
            train,check = split_rows(rows,fold)
            sample = [fields[r["key"]] for r in train]
            model = coefficients(sample)
            estimates[task][str(fold)] = {k:a.tolist() for k,a in model.items()}
            path = Path(".cache")/base/(task+str(fold)+".npz")
            receipt = next(v for v in source["receipts"] if v["task"]==task and v["fold"]==fold)
            if digest(path)!=receipt["state"] or receipt["check"]!=[r["key"] for r in check]:
                raise ValueError("Mismatched fold")
            w = o.convert(dict(np.load(path)))
            for r in check:
                v = fields[r["key"]]
                b = o.convert(prepare(r["entries"][0],task,cfg))
                out = forward(o,w,b,receipt["prior"],cfg=cfg)
                field = o.numpy(out["log_ratio"])[v["src"],v["dst"]]
                choices = {"base":field}
                for label,a in model.items():
                    z = v["feature"][:,:len(a)] @ a
                    z -= z.mean()
                    for rate in (.5,1.5,4.):
                        choices[label+"_"+str(rate)] = field+rate*z
                    choices[label+"_pure"] = z
                category = "val" if fold<0 else r["side"]
                for key,z in choices.items():
                    stats = table.setdefault(key,dict(short=[],medium=[],val=[]))
                    h,q,peaks = predict(z,.45,v,r["n"])
                    k = np.argsort(-z,kind="stable")
                    stats[category].append([h,q,peaks,int(v["hits"][k[:20]].sum())])
            print(task,fold,"scored",flush=True)
        tasks[task] = {k:{name:np.sum(obs,0).tolist() for name,obs in series.items()} for k,series in table.items()}
        for side in ("short","medium","val"):
            entries = sorted([(vals[side][0],k,vals[side][1:]) for k,vals in tasks[task].items()],reverse=True)
            print(task,side,tasks[task]["base"][side],entries[:4],flush=True)
    record(name,dict(training_states=base,recruitment=tasks))
    target = Path(".cache")/(name+".json")
    target.write_text(serialize(dict(author=AUTHOR,models=estimates)))


if __name__=="__main__":
    begin()
    run(sys.argv[1],sys.argv[2])
