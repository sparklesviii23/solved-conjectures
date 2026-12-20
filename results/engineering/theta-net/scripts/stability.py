# (c) 2026 Vlad-Andrei Pomirleanu
"""Measure sensitivity of fixed-state derivatives to the ridge and unrolling depth."""

from pathlib import Path
import numpy as np
from dataclasses import replace
from compare import cases,ENGINES,capture,signature
from theta.model import initialize,preprocess
from theta.config import Config
from omega.runtime import setup
from omega.parity import compare
from pilots import begin,record
from inputs import read
import sys,gc


def options(mode,base):
    if mode=="global_gate":
        return [(f"{g}_{e}",replace(base,refinement=g,global_gate=2.**-e))
                for g,e in ((16,2),(32,2),(32,3),(32,4),(32,5),(32,6),(32,7),(32,8),
                            (32,9),(32,10),(32,12),(64,12),(64,16),(64,20))]
    if mode=="wavelets":
        return [(f"{g}_{l}_{gate}_{s}_{a}",replace(base,refinement=g,local_refinement=l,
                         detail_gate=gate,leaf_squares=s,leaf_boost=a)) for g,l,gate,s,a in (
                    (16,4,.0625,5,4.),(16,8,.0625,5,4.),(32,8,.0625,5,4.),
                    (32,8,.25,5,4.),(32,8,.25,6,5.),(32,8,.0625,6,5.),
                    (32,8,.015625,6,5.),(32,8,.015625,5,4.),(32,4,.25,5,4.),
                    (32,8,.25,6,4.),(32,8,.25,5,5.),(32,8,.25,4,4.),
                    (32,8,.25,5,3.),(16,8,.25,5,4.),(16,8,.25,6,4.))]
    if mode=="D":
        return [(f"{start}_{steps}_{relax}",replace(base,stress_start=start,
                        stress_steps=steps,stress_relaxation=relax))
                for start,steps,relax in [(128,32,1.65),(192,12,1.),(192,24,1.),
                                           (192,8,1.),(128,12,1.35),(96,12,1.)]]
    if mode=="objective":
        return [(f"{amp}_{soft}_{weight}",replace(base,alpha=amp,bond_softening=soft,
                   metric_weight=weight)) for amp in (.006,.015)
                  for soft,weight in ((0.,.25),(.8,.25),(1.2,.25),(.8,.5),(.8,1.),(.8,1.5),(.8,2.),(0.,2.))]
    if mode=="prior_strength":
        return [(f"{amp}_{soft}_{radius}",replace(base,alpha=amp,span_softening=soft,
                   tether=radius)) for amp in (.0,.003,.006,.012,.015,.025)
                  for soft,radius in ((.8,.22),(1.05,.22),(.94,.24))]
    if mode=="softening":
        return [(f"{amp}_{soft}_{t}",replace(base,alpha=amp,span_softening=soft,
                   span_steps=t)) for amp in (.006,.015)
                  for soft in (.65,.86,1.,1.15,1.35) for t in (2,3)]
    if mode=="response":
        return [(f"{gain}_{steps}_{w}",replace(base,axis_strength=gain,axis_steps=steps,
                         radial_strength=w)) for gain,steps,w in (
                (1.,8,0.),(1.,8,.35),(1.,5,.35),(1.,3,.70),(1.,3,.35),(1.,3,1.),
                (1.35,5,.35),(1.35,8,.35),(1.35,5,0.),(1.35,8,0.),(1.2,5,.50),
                (1.15,4,.65),(1.25,4,.5),(1.10,4,.45))] 
    if mode=="normalization":
        return [(str(z),replace(base,folded_power=z)) for z in (.5,.625,.75,.875,1.)]
    if mode=="ridge":
        return [(str(z),replace(base,ridge=z)) for z in (.25,.375,.5,.625,.75,1.)]
    if mode=="depth":
        return [(str(z),replace(base,stress_steps=z,stress_relaxation=1.)) for z in (4,8,12,16,24,32)]
    raise ValueError(mode)


def run(key,mode,labels,names):
    options_=options(mode,Config())
    trials=[]
    examples=[q for q in cases() if q[0] in labels]
    for label,task,seed,example,bias in examples:
        for name in names:
            if name=="initial":
                w=initialize(seed)
            else:
                folder=Path(".cache")/name
                w=dict(np.load(folder/"fitted.npz"))
                if signature(w)!=read(folder/"fit.json")["weights"]:
                    raise ValueError("Invalid held state")
            scores=[]
            for tag,cfg in options_:
                values={}
                for engine in ENGINES:
                    o=setup(engine)
                    if not o.is_torch:
                        o.xp.set_cache_limit(250000000)
                    b=preprocess(o,example,task,cfg)
                    values[engine]=capture(o,b,w,o.array(example["X"]),bias,cfg)
                data=[]
                for a in values:
                    for b in values:
                        if a==b:
                            continue
                        q=compare(values[a],values[b])
                        all_errors=q["outputs"]|{"g_"+k:v for k,v in q["gradients"].items()}
                        k=max(all_errors,key=lambda x:all_errors[x] if all_errors[x]!=None else 1.e15)
                        data.append(dict(pair=[a,b],passed=q["pass_strict"],key=k,value=all_errors[k],
                                         maximum_gradient=q["max_gradient"],maximum_output=max((t for t in q["outputs"].values() if t!=None),default=None)))
                high=max(data,key=lambda q:q["value"] if q["value"]!=None else 1.e15)
                scores.append([tag,round(high["value"]*1.e6,2) if high["value"]!=None else None,high["key"]])
                trials.append(dict(case=label,mode=name,control=tag,metrics=data))
                gc.collect()
            print(label,name,scores,flush=True)
    record(key,dict(intervention=mode,trials=trials))


if __name__=="__main__":
    begin()
    run(sys.argv[1],sys.argv[2],sys.argv[3].split(","),sys.argv[4:])

