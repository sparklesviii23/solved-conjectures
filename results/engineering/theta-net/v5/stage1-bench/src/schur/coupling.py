# (c) 2026 Vlad-Andrei Pomirleanu
"""Two-buffer reverse differentiation and independent floating-point references."""
import ctypes as C
import math,time
import numpy as np
from seal import ensure
from .runtime import lib,ptr,check,fp,relative
from .observations import pair_task
from . import guards

def blocks(task):return 181 if pair_task(task) else 183
def initial(task,seed):
    rng=np.random.default_rng(seed)
    v=fp(rng.normal(size=(blocks(task),64,64))*(.92/8))
    v[:4]*=.83
    return v

def run(batch,chart,w,dy=None,width=4096,fast=False,capture=False,probe=False):
    n=len(batch);B=blocks(batch.obs.task)
    ensure(chart.layout.n==n and w.shape==(B,64,64) and w.dtype==np.float32,'Matrix extents')
    ensure(8<=width<=4096 and width%8==0 and (not probe or dy is None),'Tile width')
    ensure(dy is None or dy.shape==(n,64) and dy.dtype==np.float32,'Adjoint field')
    ensure(batch.f.shape==(n,64) and chart.a.shape[0]>=n and chart.t.shape==chart.a.shape,'Channel extent')
    m=lib();g=None if dy is None else np.empty_like(w)
    guards.reserve(125000000*(m.reserved_bytes()==0)+n*256*(int(capture)*2+int(not probe)))
    y=np.empty((n,64),'f') if not probe and (capture or dy is None) else None
    words=np.empty((2,n,64),'i') if capture or probe else None
    stamp=C.c_double()
    check(m.coupled(n,-width if probe else width,B,int(fast),*[ptr(v) for v in (batch.f,chart.a,chart.t,w,dy,y,g,words)],C.byref(stamp)))
    guards.charge()
    return y,g,words,stamp.value

def floating(x,a,t,w,xp,rounded=False):
    # This definition uses ordinary differentiable arrays. Each expansion is
    # one concatenated product and each contraction is one flattened product.
    B=w.shape[0]
    def smooth_grid(v):
        if not rounded:return v
        residue=xp.round(v*16777216.)/16777216.-v
        return v+(residue.detach() if xp.__name__=='torch' else xp.stop_gradient(residue))
    q=smooth_grid(xp.tanh(x@w[0]+a@w[1]))
    p=smooth_grid(xp.tanh(x@w[2]+t@w[3]))
    def update(u,k,count):
        fields=w[k:k+count].swapaxes(0,1).reshape(64,count*64)
        hidden=xp.tanh(u@fields)
        return xp.tanh((hidden@w[k+count:k+2*count].reshape(count*64,64))*(1./math.sqrt(count)))
    for k in range(0,6,2):
        p=p+smooth_grid(.25*update(q,4+28*k,14))
        q=q+smooth_grid(-.25*update(p,4+28*(k+1),14))
    h=.5*(p+q)
    h=h+.375*update(h,172,(B-173)//2)
    return h@w[-1]

def cpu(batch,chart,w,dy,backend):
    n=len(batch)
    values=batch.f,chart.a[:n],chart.t[:n],w,dy
    if backend=='torch':
        import torch
        x,a,t,v,d=[torch.from_numpy(u) for u in values]
        v.requires_grad_(True)
        y=floating(x,a,t,v,torch,True)
        (grad,)=torch.autograd.grad((y*d).sum(),v)
        return fp(y.detach().numpy()),fp(grad.numpy())
    import mlx.core as mx
    with mx.stream(mx.cpu):
        x,a,t,v,d=[mx.array(u) for u in values]
        def f(w):return [floating(x,a,t,w,mx,True)]
        (y,),(g,)=mx.vjp(f,[v],[d]);mx.eval(y,g)
        return fp(y),fp(g)
