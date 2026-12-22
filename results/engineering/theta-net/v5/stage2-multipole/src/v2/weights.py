# (c) 2026 Vlad-Andrei Pomirleanu
"""Matched-width channel projections. Every array is trainable."""
import numpy as np
from schur.runtime import fp
from seal import ensure
def walsh():
    a=np.ones((1,1),'f')
    for _ in range(6):a=np.block([[a,a],[a,-a]])
    return fp(a/8.)
def initialize(seed):
    rng=np.random.default_rng(seed)
    def weight(a,b,v=1.):
        return fp(rng.normal(size=(a,b))*(v/np.sqrt(a)))
    h=walsh()
    win=weight(64,64,.55)
    win[:,0]=h[13]
    w=dict(embed=win,scalar=weight(64,1,.25),offset=np.zeros((1,),'f'),force=weight(8,1,.7))
    for j in range(4):
        # The charge feature has an explicit initial direction in the embedding.
        s=weight(64,29,.022)
        s[0]=1.+rng.normal(0,.045,29)
        if j==0:s[:,0:5]=0.;s[0,0:5]=1.
        t=weight(16,24 if j else 16,.09)
        t[:8,:8]+=np.eye(8)
        t[4:8,8:16]+=np.tile(np.eye(4),(1,2))
        if j:t[:8,16:]+=np.eye(8)*.25
        a=dict(source=s,filters=t,gram=fp(np.tile([1.,.04,.01],(5,1))),
               scales=fp(np.eye(5)+weight(5,5,.02)),
               vectors=weight(26 if j else 13,24,.7),
               gain=np.ones((103,),'f'),shift=np.zeros((103,),'f'),
               expand=weight(103,1032,.7),reduce=weight(1032,72,.36),
               skip=weight(18,64,.11),bias=np.zeros((64,),'f'),
               gate1=weight(64,24,.7),gate2=weight(24,8,.35))
        if j:a['vsource']=weight(8,13,.4)
        w.update({str(j)+'_'+k:v for k,v in a.items()})
    ensure(sum(v.size for v in w.values())==750657 and all(v.dtype==np.float32 for v in w.values()),
           'Trainable dimension')
    return w
def block(w,j):
    prefix=str(j)+'_'
    return {k[len(prefix):]:v for k,v in w.items() if k.startswith(prefix)}
def head(w):
    return {k:w[k] for k in ('scalar','offset','force')}
def validate(w):
    spec=initialize(0)
    ensure(spec.keys()==w.keys() and all(spec[k].shape==v.shape and v.dtype==np.float32
           and np.isfinite(v).all() for k,v in w.items()),'Coefficient fields')
