# (c) 2026 Vlad-Andrei Pomirleanu
"""Deterministic reductions for all output coefficient blocks."""
import numpy as np
from .models import *
from .runtime import lib,ptr,fp,ix

def grid_sum(parts):
    a=fp(parts)
    out=np.empty(a.shape[1:],'f')
    ensure(lib().grid_sum(len(a),out.size,ptr(a),ptr(out))==0,'Grid moment bounds')
    return mx.array(out)
def partial(a,b):
    m=(-len(a))%32
    if m:
        a=mx.pad(a,((0,m),(0,0)));b=mx.pad(b,((0,m),(0,0)))
    return a.reshape(-1,32,a.shape[1]).swapaxes(1,2)@b.reshape(-1,32,b.shape[1])
@lru_cache(None)
def derivative(task):
    return mx.value_and_grad(lambda p,t:loss(task,p,t),argnums=0)
@lru_cache(None)
def pull(task,linear=False):
    def pairs(w,h,q,y):
        i,j,e,s=q
        a,b=h[i],h[j]
        combine=.5*(a+b)+.35*a*b
        delta=a[:,:32]-b[:,:32]
        z=mx.concatenate((combine,delta*delta*(.5+s[:,None]),e),axis=1)
        p=z@w['read']+w['bias']
        value,dp=(mx.sum(p*y),y) if linear else derivative(task)(p,y)
        d=dp@w['read'].T
        left=d[:,:64]*(.5+.35*b)
        right=d[:,:64]*(.5+.35*a)
        u=mx.pad(d[:,64:96]*(2.*delta)*(.5+s[:,None]),((0,0),(0,32)))
        return value,partial(z,dp),dp,left+u,right-u
    def sites(w,h,unit,y):
        p=point_readout(w,h,unit,S16,task)
        value,dp=(mx.sum(p*y),y) if linear else derivative(task)(p,y)
        raw=mx.sum(unit*dp[:,None,-3:],axis=-1)
        d=raw@w['vector'].T
        db=dp[:,:1]
        if task=='N2':
            d=d+db@w['scalar'].T
            raw=mx.concatenate((raw,db),axis=1)
        return value,partial(h,raw),db,d
    return mx.compile(pairs if pair_task(task) else sites)

def adjoint(task,w,h,unit,q,y,linear=False):
    if pair_task(task):
        val,part,db,a,b=pull(task,linear)(w,h,q,y)
        mx.eval(val,part,db,a,b)
        dh=np.empty(h.shape,'f')
        keep=ix(q[0]),ix(q[1]),fp(a),fp(b),dh
        ensure(lib().scatter_sum(len(h),len(a),*map(ptr,keep))==0,'Endpoint gradient')
        return val,{'read':grid_sum(part),'bias':grid_sum(db)},mx.array(dh)
    val,part,db,d=pull(task,linear)(w,h,unit,y)
    mx.eval(val,part,db,d)
    mat=grid_sum(part)
    g={'vector':mat[:,:16]}
    if task=='N2':g.update(scalar=mat[:,16:],offset=grid_sum(db))
    return val,g,d
