# (c) 2026 Vlad-Andrei Pomirleanu
"""Real Hankel convolution on four-symbol ribbons."""
from pathlib import Path
import ctypes as ct
from functools import lru_cache
import numpy as np
from .partition import WEIGHTS

@lru_cache(None)
def kernels():
    lib=ct.CDLL(str(Path(__file__).resolve().parents[2]/"native/hankel.dylib"))
    p=ct.c_void_p
    i=ct.c_int
    lib.hankel.argtypes=[i,p,p,p]
    lib.lattice_gram.argtypes=[i,i,p,i,p,p,p]
    lib.schoenberg.argtypes=[i,p,p]
    lib.pivots.argtypes=[i,i,i,p,p,p]
    return lib

def convolution(x,w=WEIGHTS):
    a=np.ascontiguousarray(x,dtype='d')
    weights=np.ascontiguousarray(w,dtype='d')
    if a.ndim!=2 or a.shape[1]!=4 or weights.shape!=(4,4) or not np.isfinite(a).all() or not np.isfinite(weights).all():
        raise ValueError("Four channels")
    out=np.empty(2*len(a)-1,'d')
    if kernels().hankel(len(a),a.ctypes.data,weights.ctypes.data,out.ctypes.data):
        raise ArithmeticError("Hankel contraction")
    return out

def density(symbols,amplitude=None):
    a=np.eye(4)[symbols]
    if amplitude is not None: a*=amplitude[:,None]
    n=len(a)
    h=convolution(a)
    divisor=np.minimum(np.arange(1,2*n),np.arange(2*n-1,0,-1))
    u=h/divisor
    # Mean density on three ranges of anti-diagonal indices, omitting the self term.
    p=np.r_[0.,np.cumsum(u)]
    r=np.arange(n)
    def band(lo,hi):
        l=np.maximum(0,r-hi)
        z=np.maximum(0,r-lo+1)
        end=np.minimum(n,r+hi+1)
        start=np.minimum(n,r+lo)
        return (p[r+z]-p[r+l]+p[r+end]-p[r+start])/np.maximum(1,z-l+end-start)
    return h,np.stack((band(1,12),band(13,96),band(97,n),u[r*2]),1).astype("f")

def integers(q,i,j):
    q=np.ascontiguousarray(q)
    if q.dtype!=np.int8 or q.shape[1:] not in ((4,64),(4,16)): raise ValueError("Integer coordinates")
    a,b=[np.ascontiguousarray(t,"i") for t in np.broadcast_arrays(i,j)]
    y=np.empty((*a.shape,4,4),np.int32)
    if kernels().lattice_gram(len(q),q.shape[-1],q.ctypes.data,a.size,a.ctypes.data,b.ctypes.data,y.ctypes.data):
        raise ValueError("Integer cross")
    return y

def schur(x,k):
    x=np.ascontiguousarray(x,"f")
    index=np.empty(k,'i')
    f=np.empty((k,len(x)),'f')
    if kernels().pivots(*x.shape,k,x.ctypes.data,index.ctypes.data,f.ctypes.data):
        raise ValueError("Schur size")
    return index,f.T

def schoenberg(dist):
    m=np.array(dist,dtype='d',order='C',copy=True)
    s=np.empty(len(m),'d')
    if m.shape!=(len(m),len(m)) or not np.isfinite(m).all(): raise ValueError("Metric")
    if kernels().schoenberg(len(m),m.ctypes.data,s.ctypes.data): raise ArithmeticError("Spectrum")
    return s,m.T
