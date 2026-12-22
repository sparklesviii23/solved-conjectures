# (c) 2026 Vlad-Andrei Pomirleanu
"""Stable segmented edge transposes and binary-grid sums."""
from functools import lru_cache
import numpy as np
import mlx.core as mx
from schur.runtime import ix
from seal import ensure
GRID=1073741824.

def index(rows,n):
    keys=ix(rows)
    a=keys.reshape(-1)
    ensure(a.min()>=0 and a.max()<n,'Index interval')
    ptr=ix(np.r_[0,np.bincount(a,minlength=n).cumsum()])
    pos=ix(np.argsort(a,kind='stable'))
    return tuple(map(mx.array,(keys,ptr,pos)))

@lru_cache(None)
def kernel():
    return mx.fast.metal_kernel(name='sorted_transpose',input_names=['values','ptr','pos'],
        output_names=['dst'],source="""
        int k=thread_position_in_grid.x;
        int d=values_shape[1];
        int i=k/d, j=k%d;
        float a=0;
        for(int p=ptr[i];p<ptr[i+1];p++)a+=values[pos[p]*d+j];
        dst[k]=a;
        """,compile_options={'math_mode':'safe'})
@mx.custom_function
def accum(v,ids):
    rows,ptr,pos=ids
    n=len(ptr)-1
    d=v.size//pos.size
    shape=(n,)+v.shape[rows.ndim:]
    return kernel()(inputs=[v.reshape(-1,d),ptr,pos],grid=(n*d,1,1),
        threadgroup=(128,1,1),output_shapes=[shape],output_dtypes=[mx.float32])[0]
@mx.custom_function
def take(x,ids):return x[ids[0]]
def zeros(ids):return tuple(mx.zeros_like(x) for x in ids)
@take.vjp
def _take(p,g,y):return accum(g,p[1]),zeros(p[1])
@accum.vjp
def _accum(p,g,y):return take(g,p[1]),zeros(p[1])
@take.jvp
def _tj(p,d):return take(d[0],p[1])
@accum.jvp
def _aj(p,d):return accum(d[0],p[1])

@mx.custom_function
def rounded(x):
    return mx.round(x*GRID).astype(mx.int64).astype(mx.float32)*(1./GRID)
@rounded.vjp
def _rv(p,g,y):return g
@rounded.jvp
def _rj(p,d):return d
@mx.custom_function
def column(x):
    return mx.sum(mx.round(x*GRID).astype(mx.int64),axis=0).astype(mx.float32)*(1./GRID)
@column.vjp
def _cv(p,g,y):return mx.broadcast_to(g,p.shape)
@column.jvp
def _cj(p,d):return mx.sum(d,axis=0)
def sumrows(x,fixed):
    return column(x) if fixed else mx.sum(x,axis=0)
