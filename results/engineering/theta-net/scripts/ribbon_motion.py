# (c) 2026 Vlad-Andrei Pomirleanu
"""Estimate constrained displacements of the independent screw centers."""

import numpy as np
from theta.priors import proper
from theta.model import prepare
from theta.body_response import field,difference


def statistics(x,observations,project,depth):
    x=x.astype(np.float64)
    x=x-x.mean(0)
    # Equal weight for each target of the same word.
    response=np.mean([proper(e["X"].astype(np.float64),x) for e in observations],0)-x
    data=field(x,project,depth).astype(np.float64)
    width=data.shape[-1]
    matrix=data.reshape(-1,width)
    local=difference(data)
    shape=matrix.T@matrix
    stress=local.T@local
    rhs=matrix.T@response.ravel()
    return tuple(z/len(x) for z in (shape,stress,rhs))


def solve(terms,kind,smoothing=3.,ridge=.15):
    shape,stress,rhs=terms
    cov=shape+smoothing*stress
    diag=np.diag(cov)
    lhs=cov+ridge*np.diag(diag+.01*diag.mean())
    ids=np.arange(len(rhs))
    odd=(ids>=6)&(ids%6>=4)
    scope={"free":ids>=0,"orthogonal":ids>=3,"chords":ids>=6,
           "torsion":odd,"even":~odd,"axial":ids<6}
    use=scope[kind]
    coefficients=np.zeros_like(rhs)
    coefficients[use]=np.linalg.solve(lhs[np.ix_(use,use)],rhs[use])
    if not np.isfinite(coefficients).all():
        raise ValueError("Nonfinite body motion")
    return coefficients


def collect(task,train,cfg,fit,depth=4):
    if not train or min(r["fold"] for r in train)<0:
        raise ValueError("Invalid training word")
    total=0
    for row in train:
        b=prepare(row["entries"][0],task,cfg,fit)
        for key in ("initial","other"):
            current=statistics(b[key],row["entries"],b["contour"][2],depth)
            if total==0:
                terms=current
            else:
                terms=tuple(old+new for old,new in zip(terms,current,strict=True))
            total+=1
    return tuple(v/total for v in terms)

