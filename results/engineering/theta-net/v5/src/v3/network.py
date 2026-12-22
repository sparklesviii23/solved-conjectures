# (c) 2026 Vlad-Andrei Pomirleanu
"""Intensive scalar and polar residual network and symmetric channel coefficients."""
import math,numpy as np
import mlx.core as mx
from schur.runtime import fp
from seal import ensure
from .geometry import DIRECT,BF,TWO,RADII,DET

WIDTHS=(1224,1224,1224,1217)
# Initial coefficients on the normalized autocorrelations of eight quadratic balls.
INITIAL=tuple(1.25*x/math.sqrt(x*x+1.5) for x in RADII)
def initialize(seed,name):
    rng=np.random.default_rng(seed)
    def weight(m,n,s=1.):
        return fp(rng.normal(size=(m,n))*(s/math.sqrt(m)))
    w={'input':weight(37,64),'read':weight(64,47,.046),'amplitude':np.zeros(47,'f'),
       'polar':weight(1,26,.1).ravel()}
    w['amplitude'][:8]=-np.arctanh(0.375)
    w['amplitude'][8:23]=.008
    for j,d in enumerate(WIDTHS):
        w[str(j)+'_mix']=weight(9 if j==0 else 17,24,.8)
        w[str(j)+'_gain']=np.ones(80,'f')
        w[str(j)+'_bias']=np.zeros(80,'f')
        w[str(j)+'_expand']=weight(80,d,1.)
        w[str(j)+'_reduce']=weight(d,72,.5)
    return w
def validate(w):
    shape=initialize(13,None)
    ensure(w.keys()==shape.keys() and sum(v.size for v in w.values())==750657,'Parameter count')
    ensure(all(t.shape==shape[k].shape and t.dtype==np.float32 and np.isfinite(t).all() for k,t in w.items()),'Parameters')
def variables(w):
    return {k:mx.array(t) for k,t in w.items()}
def quant(x):
    return x+mx.stop_gradient(x.astype(mx.bfloat16).astype(mx.float32)-x)
@mx.custom_function
def low(a,b):
    return (a.astype(mx.bfloat16)@b.astype(mx.bfloat16)).astype(mx.float32)
@low.vjp
def _low_rev(p,g,y):
    a,b=p
    return g@quant(b).T,quant(a).T@g
@low.jvp
def _low_fwd(p,d):
    a,b=p;u,v=d
    if v is None:return u@quant(b)
    if u is None:return quant(a)@v
    return u@quant(b)+quant(a)@v
def wide(a,b,bf):
    return low(a,b) if bf else a@b
def silu(x):return x*mx.sigmoid(x)
def trunk(w,s,v,name):
    h=s@w['input']
    r=None
    for i in range(4):
        t=str(i)+'_'
        z=v if r is None else mx.concatenate([v,r],axis=2)
        b=z@w[t+'mix']
        a,d,e=b[:,:,:8],b[:,:,8:16],b[:,:,16:]
        norm=mx.sqrt(1.e-6+mx.sum(a*a,axis=1))
        dot=mx.sum(a*d,axis=1)
        h0=mx.concatenate([h,norm,dot],axis=1)
        y=h0*mx.rsqrt(mx.mean(h0*h0,axis=1,keepdims=True)+1.e-5)
        y=y*w[t+'gain']+w[t+'bias']
        if name==DET:
            # Eight bounded contractions avoid a row-dependent split of the reduction axis.
            ex=w[t+'expand'];f=w[t+'reduce']
            if ex.shape[1]!=1224:
                ex=mx.pad(ex,[(0,0),(0,7)]);f=mx.pad(f,[(0,7),(0,0)])
            groups=ex.reshape(80,8,153).transpose(1,0,2)
            v0=silu(mx.broadcast_to(y,(8,len(y),80))@groups)
            y=mx.sum(v0@f.reshape(8,153,72),axis=0)
        else:
            y=silu(wide(y,w[t+'expand'],name==BF))
            y=wide(y,w[t+'reduce'],name==BF)
        h=h+.25*y[:,:64]
        dr=e*mx.sigmoid(y[:,None,64:])
        r=dr if r is None else r+dr
    h=mx.concatenate([h[:,:56],h[:,56:]+mx.sqrt(1.e-6+mx.sum(r*r,axis=1))],axis=1)
    return h,r

def coefficients(w,s,v,name):
    h,r=trunk(w,s,v,name)
    y=h*mx.rsqrt(1.+mx.mean(h*h,axis=1,keepdims=True))
    u=y@w['read']
    a=u/8.+w['amplitude']
    if name!=DIRECT:
        a=mx.concatenate([a[:,:21],a[:,21:]+.1*y[:,:26]*w['polar']],axis=1)
    spectrum=a[:,:8]-.25*mx.sum(a[:,:8],axis=1,keepdims=True)
    compact=mx.tanh(spectrum)*(2.*mx.array(INITIAL)/mx.array(RADII))
    weights=mx.array([.008,.003,.001,.0005,.00025])/8.
    sch=mx.tanh(a[:,8:23].reshape(-1,3,5))*weights
    local=.012*mx.tanh(a[:,23:])
    return mx.concatenate([compact,sch.reshape(-1,15),local],axis=1),h,r
def scalar(w,s,v,name):return coefficients(w,s,v,name)[0]
def direct(w,s,v,basis,q):
    a,h,r=coefficients(w,s,v,DIRECT)
    g=mx.tanh(h[:,:26]+w['polar'])*.12
    z=mx.concatenate([basis,r[:,:,:2]],axis=2)
    return a,q[:,None]*mx.sum(z*g[:,None,:],axis=2)
