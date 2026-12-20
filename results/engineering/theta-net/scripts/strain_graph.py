# (c) 2026 Vlad-Andrei Pomirleanu
"""Graph A. Conditional radial corrections fitted on observations and training pairs."""
import sys
import time
from pathlib import Path
from dataclasses import replace
from collections import defaultdict
import numpy as np
from theta.model import prepare,forward
from theta.config import Config
from inputs import dataset,read
from evaluation import score_one,class_summary
from omega.runtime import setup
from pilots import begin,record,BASE
from protect import digest


def dist(x):
    delta = x[:,None]-x[None,:]
    return np.sqrt(np.einsum('ijk,ijk->ij',delta,delta)+np.float32(.64))


def base(x,b,cfg):
    z = b["initial"].copy()
    z -= z.mean(0)
    x = x-x.mean(0)
    a,b0,c,d,e,f = cfg.axis_rule
    cov = (x.T@x)/(np.sum(x*x)+1.e-6)
    u = x@cov
    terms = (z.T@x)/((z*z).sum(0)[:,None]+1.e-8)
    radial = z@terms
    delta = (a*x + b0*u + c*(u@cov) + d*radial
             +e*z[:,0:1]*terms[0]+f*z[:,1:2]*terms[1])
    return x,delta


def features(x,b,out,cfg):
    x,delta=base(x,b,cfg)
    n=len(x)
    r=dist(x)
    bond=b["bond"].astype("f")
    loc=b["local"].astype("f")
    q=np.arange(n)
    gap=np.abs(q[:,None]-q[None])
    bridge=(loc>.6)*(1.-bond)
    link=(loc>.2)*(loc<.6)*(gap>4)
    short=(loc>.2)*(loc<.6)*(gap<=4)
    loose=(gap<=4)*(loc<.2)
    d=np.sqrt(out["d0"]**2+.64)
    prior=np.sqrt(b["prior"]**2+.64)
    ref=dist(b["initial"])
    score=np.exp(-(r/cfg.axis_length)**2)+4.*bond
    mass=score.sum(1)
    w=.87*score/(np.maximum(mass[:,None],mass[None,:])+1.e-6)
    dens=np.tanh((mass-24)/20.)
    t=r*.2
    rel=np.tanh((d-r)*.4)
    close=np.tanh((r-5.)*.50)
    eta=out["confidence"]-1.
    base_target=r*(1.+cfg.axis_expansion*(1.-bond))
    h=np.stack((np.ones_like(t),t,close,t*close,rel,bond,bridge,link,short,loose,
                np.tanh((prior-r)*.45),
                np.tanh((ref-r)*.35),out["P"],eta,out["elastic"]-.5,
                np.tanh((dist(x+delta)-r)*.5),dens[:,None]+dens[None,:],
                np.exp(-gap.astype("f")*.1),np.tanh((t-1.6)*2.),
                bond*rel,bridge*rel,link*rel,short*rel,loose*rel,
                rel*close, (prior-r)/(prior+r), (d-r)/(d+r),
                t*np.float32(np.log(n/128)),out["P"]*rel),-1)
    return dict(x=x,delta=delta,r=r,target=base_target,w=w,h=h.astype("f"))


def fit(rows,cols,scale,ridge):
    a=rows[:,:cols]
    rhs=rows[:,-2]
    base=rows[:,-1]
    coef=np.zeros(cols,dtype="f")
    penalty=ridge*base.sum()*np.eye(cols,dtype="f")
    for step in range(7):
        error=rhs-a@coef
        weights=base/(1.+(error/scale)**2)
        b=a.T*weights
        coef=np.linalg.solve(b@a+penalty,b@rhs)
    return coef


def samples(case,e,generator):
    r=case["r"]
    ii,jj=np.triu_indices(len(r),1)
    k=generator.choice(len(ii),size=min(1400,len(ii)),replace=False,
                       p=(case["w"][ii,jj]+.004)/((case["w"][ii,jj]+.004).sum()))
    i,j=ii[k],jj[k]
    y=dist(e["X"].astype("f"))
    rhs=y-case["target"]
    # Balanced sampling by the observed endpoints. Limit the influence of long pairs.
    base=np.exp(-((r/10.)**2))*(.2+.8*(y<15.))
    return np.column_stack((case["h"][i,j],rhs[i,j],base[i,j])).astype("f")


def collect(o,names,folder=Path(".cache"),training_only=False,base_cfg=Config()):
    data=dataset("A")
    cfg=replace(base_cfg,axis_steps=0,span_steps=3,span_softening=.8,span_depth=4,span_ridge=1.,span_link=.4)
    bias=read("protocol/prior.json")["by_task"]["A"]["logit"]
    states={}
    for name in names:
        path=folder/(name+".npz")
        previous=read(BASE/(name+".json"))
        if digest(path)!=previous["state"] or previous["task"]!="A":
            raise ValueError("Invalid graph state")
        states[name]=(o.convert(dict(np.load(path))),replace(cfg,tether=previous["config"]["tether"],
                      alpha=previous["config"]["alpha"]))
    rows=[]
    hold=[]
    seed=np.random.default_rng(501)
    for split in (("train",) if training_only else ("train","val")):
        for i,e in enumerate(data[split]):
            b=prepare(e,"A",cfg)
            ob=o.convert(b)
            for name,(w,c) in states.items():
                out=forward(o,w,ob,bias,cfg=c)
                case=features(o.numpy(out["X"]),b,{k:o.numpy(out[k]) for k in (
                          "d0","confidence","elastic","P")},c)
                if split=="train":
                    rows.append(samples(case,e,seed))
                else:
                    hold.append((case,e,name))
            if i%50==0:
                print(split,i,flush=True)
    return np.concatenate(rows),hold,len(data["train"])


def grid(hold,coeffs):
    stats=defaultdict(list)
    for case,e,name in hold:
        r=case["r"]
        for k,coef in coeffs.items():
            correction=case["h"][...,:len(coef)]@coef if len(coef) else 0.
            for scale in ((1.,.50) if len(coef) else (0.,)):
                target=case["target"]+np.clip(scale*correction,-.33*r,.40*r)
                for strength in (.85,1.10):
                    x=case["x"]+strength*case["delta"]
                    for step in range(1,11):
                        w=case["w"]*(target/dist(x)-1.)
                        x=x+w.sum(1)[:,None]*x-w@x
                        if step in (6,10):
                            row=score_one("A",x,e)
                            stats[(k,scale,strength,step)].append(dict(scores=row,state=name))
    trials=[]
    for key,rows in stats.items():
        total=class_summary(rows)
        state={name:class_summary([q for q in rows if q["state"]==name])
               for name in sorted(set(q["state"] for q in rows))}
        trials.append(dict(fit=key[0],scale=key[1],strength=key[2],steps=key[3],mean=total,states=state,
                          merit=total["agreement"]-.034*total["rmsd"]))
    return trials


def run(key,names):
    o=setup("metal")
    t=time.perf_counter()
    train,hold,training=collect(o,names)
    cfg=Config()
    print("Graph pairs",train.shape,len(hold),time.perf_counter()-t,flush=True)
    coefficients={"base":np.array([],dtype="f")}
    fits={}
    for cols in (10,19,29):
        for scale,ridge in ((.9,.00025),(2.0,.00025),(4.5,.00025)):
            label=f"m{cols}s{scale}"
            coef=fit(train,cols,scale,ridge)
            coefficients[label]=coef
            fits[label]=dict(cols=cols,scale=scale,ridge=ridge,coefficients=coef.tolist())
    trials=grid(hold,coefficients)
    for q in sorted(trials,key=lambda v:-v["merit"])[:8]:
        print(q["fit"],q["scale"],q["strength"],q["steps"],
              round(q["mean"]["rmsd"],5),round(q["mean"]["agreement"],5),flush=True)
    record(key,dict(states=names,axis_rule=cfg.axis_rule,training=training,pairs=len(train),
                    radial_fits=fits,calibration=trials,seconds=time.perf_counter()-t))


if __name__=="__main__":
    begin()
    run(sys.argv[1],sys.argv[2:])

