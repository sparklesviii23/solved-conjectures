# (c) 2026 Vlad-Andrei Pomirleanu
"""Training-only grouped estimation of the contact field and local edge lengths."""
from collections import defaultdict
from pathlib import Path
import hashlib
import numpy as np
from scipy.special import expit
from scipy.optimize import minimize
from scipy.spatial.distance import cdist
from inputs import dataset,signature,AUTHOR,save,read
from theta3.holonomy import propose
from theta3.config import Config
from theta3.recruit import attributes
from theta3.covalent import classes,surroundings
from theta3.observations import incidence
from theta3.chirality import invariants

def groups(task):
    index=defaultdict(list)
    for e in dataset(task)["train"]: index[signature(e,task)].append(e)
    plan={}
    for small in (True,False):
        keys=sorted(k for k,v in index.items() if (len(v[0]["X"])<=85)==small)
        for i,k in enumerate(np.random.default_rng(413 if small else 421).permutation(keys)):
            plan[str(k)]=i%5
    if set(plan)!=set(index):raise ValueError("Group domain")
    return index,plan

def ridge(rows):
    a=np.concatenate([x for k,x,y in rows]).astype(float)
    y=np.concatenate([y for k,x,y in rows]).astype(float)
    rate=(y.sum()+.5)/(len(y)+1.)
    weights=np.where(y>0,1.,min(.2,8.*rate))
    def fun(v):
        p=a@v
        ridge=6.*np.r_[0.,v[1:]]
        return (weights@np.logaddexp(0.,(1.-2.*y)*p)+.5*v@ridge,
                (a.T@(weights*(expit(p)-y)))+ridge)
    opt=minimize(fun,np.zeros(a.shape[1]),method="L-BFGS-B",jac=True,options=dict(maxiter=120,ftol=3.e-10))
    if not np.isfinite(opt.x).all():raise ArithmeticError("Contact fit")
    return opt.x

def contacts(task):
    index,plan=groups(task)
    examples=[]
    for key,items in sorted(index.items()):
        x=items[0]["feats"][:,:4].argmax(1)
        v=propose(x,Config())
        eligible=np.triu((v.kind>0)&(~v.duplex)&(v.weld==0),12)
        i,j=np.where(eligible)
        if not len(i):continue
        ranges=np.stack([np.linalg.norm(e["X"][i].astype(float)-e["X"][j],axis=1) for e in items])
        distances=ranges.min(0)
        y=distances<8.
        f=attributes(v,i,j)
        sample=np.arange(len(y))
        if len(y)>3072:
            rng=np.random.default_rng(int(key[:16],16))
            sample=np.union1d(np.where(y)[0],rng.choice(len(y),3072,replace=False))
        examples.append((key,f[sample],y[sample],v.prior[i[sample],j[sample]],distances[sample],i[sample],j[sample]))
    tests=[];strengths=(.10,.25,.5,.75,1.)
    total=np.zeros(len(strengths))
    positive_energy=[]
    for fold in range(5):
        fit=[r[:3] for r in examples if plan[r[0]]!=fold]
        check=[r for r in examples if plan[r[0]]==fold]
        if not fit or not check:raise ValueError("Empty group fold")
        if {r[0] for r in fit}&{r[0] for r in check}:raise ValueError("Fold intersection")
        v=ridge(fit)
        quality=np.zeros(len(strengths))
        hits=0
        for key,a,y,p,r,i,j in check:
            u=a@v
            med=np.median(u)
            u=np.clip((u-med)/(.12+np.median(abs(u-med))),-6.,6.)
            if y.any():
                for h,beta in enumerate(strengths):
                    score=p+beta*u
                    high=score.max()
                    quality[h]+=np.mean(score[y]-high)-np.log(np.mean(np.exp(score-high)))
            # The positive residual is the radial work of the observed dipole.
            # Its empirical upper quantile fixes a strictly positive reward margin.
            for k in np.flatnonzero(y):
                positive_energy.append(.62*(r[k]-6.5)**2-1.25*np.clip(p[k]+.25*u[k],-5.,5.))
            hits+=int(y.sum())
        total+=quality
        tests.append(dict(author=AUTHOR,fold=fold,fit=len(fit),assessed=len(check),shared=0,
                          hits=hits,conditional_gain=quality.tolist(),
                          fitted_sha256=hashlib.sha256(v.tobytes()).hexdigest()))
    chosen=int(np.argmax(total))
    bound=float(np.quantile(positive_energy,.97)) if positive_energy else 0.
    # Four neighbouring contour springs can each change length by one characteristic length.
    margin=.35*.55*4.*5.9**2
    reward=margin+max(0.,bound)
    v=ridge([r[:3] for r in examples])
    return dict(author=AUTHOR,groups=len(plan),folds=tests,coefficients=v.tolist(),
                strength=strengths[chosen],radial_positive_q97=bound,reward=reward,
                strength_grid=strengths,positive_closures=len(positive_energy),
                margin=margin,assignment_sha256=hashlib.sha256(str(sorted(plan.items())).encode()).hexdigest())

def bond_response():
    rows=defaultdict(list)
    for e in dataset("R2")["train"]:
        x=e["feats"]
        m=incidence(len(x),list(map(tuple,e["chords"])))
        i,j,g=classes(x,m)
        f=surroundings(x,m,i,j)
        r=np.linalg.norm(e["X"][i].astype(float)-e["X"][j],axis=1)
        for k in np.unique(g):
            take=g==k
            rows[int(k)].append((f[take],r[take]))
    ans={}
    for k,data in sorted(rows.items(),key=lambda z:-len(z[1]))[:48]:
        x=np.concatenate([z[0] for z in data]);y=np.concatenate([z[1] for z in data])
        if len(y)<32:continue
        center=float(np.median(y));y=y-center
        c=np.zeros(x.shape[1])
        for _ in range(7):
            a=1./np.sqrt(1.+((y-x@c)/.009)**2)
            z=x.T*a
            c=np.linalg.solve(z@x+np.eye(len(c))*6.,z@y)
        ans[str(k)]=dict(author=AUTHOR,entries=len(y),center=center,coef=c.tolist())
    return ans

def estimate():
    p=Path("protocol/contacts.json")
    if p.exists(): raise ValueError("Fixed training calibration")
    result=dict(author=AUTHOR,tasks={t:contacts(t) for t in ("R1","Scratch")},bond_response=bond_response())
    save(p,result)
    from theta3.recruit import rule
    from theta3.covalent import classes_fit
    rule.cache_clear()
    classes_fit.cache_clear()
    return dict(author=AUTHOR,digest=hashlib.sha256(p.read_bytes()).hexdigest(),bond_classes=len(result["bond_response"]),
                groups=[v["groups"] for v in result["tasks"].values()])
