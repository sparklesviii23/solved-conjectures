# (c) 2026 Vlad-Andrei Pomirleanu
"""Shape, derivative and repeat checks on synthetic examples with no partition reads."""
from inputs import AUTHOR
from theta3.folded import relative
from theta3.model import initialize,prepare,forward
from theta3.training import Solver,flat
from theta3.loss import loss
from omega.data import fixture
import numpy as np
from tests.difference import compare

def capture(o,b,w,y,prior):
    data=o.convert(b)
    params=o.convert(w)
    target=o.array(y)
    def f(p):
        r=forward(o,p,data,prior,True)
        val=loss(o,data,r,target)
        return val,r
    if o.is_torch:
        for v in params.values():v.requires_grad_(True)
        val,r=f(params)
        g=dict(zip(params,o.xp.autograd.grad(val,list(params.values())),strict=True))
    else:
        (val,r),g=o.xp.value_and_grad(f)(params)
    out={"loss":val,**r,**{"g_"+k:v for k,v in g.items()}}
    o.finite(out)
    return {k:o.numpy(v).copy() for k,v in out.items()}

def artificial(o,task,n):
    e=fixture(n,43,task)
    e["feats"][:,13]=(np.arange(n)%5==0)
    if task=="R2": e["feats"][:,10:15]=0.
    y=np.random.default_rng(133).normal(size=(n,10 if task=="D" else 3)).astype("f")
    b=prepare(e,task)
    w=initialize(0)
    r=capture(o,b,w,y,-3.)
    return dict(author=AUTHOR,task=task,n=n,loss=float(r["loss"]),g_norm=float(np.linalg.norm(r["g_input"])))
