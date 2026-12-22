# (c) 2026 Vlad-Andrei Pomirleanu
"""Graph A. Conditional trade between a global deformation and local strain."""

from collections import defaultdict
from response_balance import validation
from omega.runtime import setup
from evaluation import score_one,class_summary
from theta.config import Config
from pilots import begin,record
import numpy as np
import sys


def experiment(name,domain,names):
    cases=validation(setup("metal"),names)
    if domain=="spectrum":
        grid=[(g,a,t,s,p) for g in (1.2,1.35,1.5,1.65) for a in (0.,.35,.65,.95)
              for t in (.018,.032,.046) for s in (6.,) for p in (1.,)]
    elif domain=="shape":
        grid=[(1.35,a,t,s,p) for a in (.35,.65) for t in (.025,.04)
              for s in (4.,5.,6.,7.,8.) for p in (1.,2.,3.)]
    elif domain=="detail":
        grid=[(g,a,.032,s,p) for g in (1.35,1.55,1.75) for a in (.4,.7)
              for s in (4.,5.,6.) for p in (1.,2.,3.)]
    else:
        raise ValueError(domain)
    outcomes=defaultdict(list)
    for idx,(case,e,key) in enumerate(cases):
        r=case["r"]
        z=case["h"]@np.asarray(Config().radial_rule,dtype="f")
        bond=case["h"][...,5]
        for gain,scale,extra,width,exponent in grid:
            target=r*(1.+extra*(1.-bond))+np.clip(scale*z,-.33*r,.40*r)
            x=case["x"]+gain*case["delta"]
            score=np.exp(-(r/width)**(2.*exponent))+4.*bond
            m=score.sum(1)
            w=.87*score/(np.maximum(m[:,None],m[None,:])+1.e-6)
            for k in range(1,9):
                radius=np.einsum("ij,ij->i",x,x)
                d=np.sqrt(np.maximum(.64+radius[:,None]+radius[None,:]-2.*(x@x.T),.64))
                a=w*(target/d-1.)
                x=x+a.sum(1)[:,None]*x-a@x
                if k in (3,4,5,6,8):
                    row=score_one("A",x,e)
                    outcomes[(gain,scale,extra,width,exponent,k)].append(dict(scores=row,state=key,n=len(x)))
        if idx%20==0:print("State",idx,flush=True)
    table=[]
    for (g,a,t,s,p,k),rows in outcomes.items():
        by_size={n:class_summary([r for r in rows if r["n"]==n]) for n in (64,128,256)}
        by_state={key:class_summary([r for r in rows if r["state"]==key]) for key in names}
        table.append(dict(gain=g,scale=a,expansion=t,width=s,exponent=p,steps=k,
                          by_size=by_size,by_state=by_state,mean=class_summary(rows)))
    record(name,dict(tradeoff=table,states=names,domain=domain))
    for penalty in (.03,.06,.10,.15):
        q=max(table,key=lambda r:r["mean"]["agreement"]-penalty*r["mean"]["rmsd"])
        print(penalty,[q[k] for k in ("gain","scale","expansion","width","exponent","steps")],
              q["mean"]["rmsd"],q["mean"]["agreement"],flush=True)


if __name__=="__main__":
    begin()
    experiment(sys.argv[1],sys.argv[2],sys.argv[3:])

