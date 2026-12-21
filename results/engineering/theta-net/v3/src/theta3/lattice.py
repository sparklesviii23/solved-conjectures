# (c) 2026 Vlad-Andrei Pomirleanu
"""Canonical dyadic fluctuation coordinates and compact joint moments."""
import numpy as np
from functools import lru_cache

@lru_cache(None)
def hadamard(k=64):
    if k==1: return np.ones((1,1),"f")
    if k<=0 or k&(k-1): raise ValueError("Binary order")
    h=hadamard(k//2)
    return np.block([[h,h],[h,-h]])

def walsh(x):
    y=np.array(x,"f",copy=True,order="C")
    if y.shape[-1]!=64: raise ValueError("Walsh width")
    for step in (1,2,4,8,16,32):
        p=y.reshape(-1,2,step)
        a,b=p[:,0].copy(),p[:,1].copy()
        p[:,0],p[:,1]=a+b,a-b
    return y*np.float32(.125)

def quantize(modes,rank=64):
    if modes.shape[1:]!=(64,4) or rank not in (16,64) or len(modes)>4096:
        raise ValueError("Fluctuation tile")
    a=walsh(modes.swapaxes(1,2))[:,:,:rank]
    if not np.isfinite(a).all(): raise ValueError("Nonfinite fluctuation")
    high=np.max(np.abs(a),axis=(1,2)).astype(float)
    exp=np.ceil(np.log2(np.maximum(high/127.,2.**-24))).astype(int)
    if np.any(exp>15): raise OverflowError("Scale range")
    scale=np.ldexp(np.ones(len(a)),exp).astype('e')
    q=np.rint(a/scale.astype('f')[:,None,None]).astype(np.int16)
    if np.max(np.abs(q))>127: raise OverflowError("Lattice range")
    return np.ascontiguousarray(q,'b'),scale

def gram(q,s,i,j):
    if q.dtype!=np.int8 or q.shape[1]!=4 or q.shape[2] not in (16,64):
        raise ValueError("Expected four lattice vectors")
    u,v=q[i].astype('i'),q[j].astype('i')
    exact=u@v.swapaxes(-1,-2)
    scale=np.asarray(s,'f')
    return exact.astype('f')*(scale[i]*scale[j])[...,None,None]

def compact_moments(modes,rows,cols):
    """Integer contractions, also for the transposed crossing slots of finite graphs."""
    q,s=quantize(modes)
    from .hankel import integers
    i,j=np.broadcast_arrays(rows,cols)
    out=np.empty((*i.shape,16),'f')
    for start in range(0,len(i),16):
        ix=slice(start,start+16)
        f=s.astype("f")
        value=integers(q,i[ix],j[ix]).astype("f")
        out[ix]=value.reshape(*i[ix].shape,16)*(f[i[ix]]*f[j[ix]])[...,None]
    return out

def conditioning(node,modes):
    """Seventy-one bounded contractions of input data. No geometry targets enter."""
    n=len(node)
    avg=np.mean(node,0,dtype=np.float64)
    spread=np.std(node[:,12:28],0,dtype=np.float64)
    x=np.arange(1,8,dtype=float)*np.log1p(n)
    v=np.r_[avg,spread,np.sin(x)]
    z=hadamard()@v[:64]*.125
    v[:64]=np.sin(z*1.7)
    return np.ascontiguousarray(v/np.sqrt(np.dot(v,v)+1.e-6),'f')
