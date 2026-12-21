# (c) 2026 Vlad-Andrei Pomirleanu
"""Hadamard coordinates, two binary16 residual slices and graph-conditioned heads."""
from functools import lru_cache
import math
from .lattice import hadamard
from omega.projection import project,block_product

_WALSH="""
    uint id=thread_position_in_grid.x, lane=id&31;
    float2 w=float2(x[2*id],x[2*id+1]);
    w=float2(w.x+w.y,w.x-w.y);
    #pragma unroll
    for (ushort step=1;step<32;step*=2) {
        float2 t=simd_shuffle_xor(w,step);
        w=(lane&step)?t-w:w+t;
    }
    out[2*id]=w.x*.125f;out[2*id+1]=w.y*.125f;
"""
_PRODUCT="""
    const uint id=thread_position_in_grid.x, lane=id%32;
    const uint group=id/32, row=group/(D/8)*8, col=(group%(D/8))*8;
    simdgroup_float8x8 acc=make_filled_simdgroup_matrix<float,8,8>(0.f);
    simdgroup_float8x8 hl=acc,lh=acc;
    #pragma unroll
    for (ushort k=0;k<64;k+=8) {
        simdgroup_float8x8 u,v;
        simdgroup_load(u,x+row*64+k,64);
        simdgroup_load(v,wt+k*D+col,D);
        simdgroup_half8x8 a,b,c,d;
        #pragma unroll
        for (ushort j=0;j<2;j++) {
            float s=u.thread_elements()[j],t=v.thread_elements()[j];
            half p=half(s),q=half(t);
            a.thread_elements()[j]=p;
            b.thread_elements()[j]=q;
            c.thread_elements()[j]=half(s-float(p));
            d.thread_elements()[j]=half(t-float(q));
        }
        simdgroup_multiply_accumulate(acc,a,b,acc);
        simdgroup_multiply_accumulate(hl,a,d,hl);
        simdgroup_multiply_accumulate(lh,c,b,lh);
    }
    for (ushort j=0;j<2;j++) {
        acc.thread_elements()[j]+=hl.thread_elements()[j]+lh.thread_elements()[j];
    }
    simdgroup_store(acc,out+row*D+col,D);
"""
_BFLOAT="""
    uint id=thread_position_in_grid.x, g=id/32;
    simdgroup_bfloat8x8 p,q;
    simdgroup_float8x8 z=make_filled_simdgroup_matrix<float,8,8>(0);
    simdgroup_load(p,x+64*g,8);
    simdgroup_load(q,x+64*g,8,ulong2(0),true);
    simdgroup_multiply_accumulate(z,p,q,z);
    simdgroup_store(z,y+64*g,8);
"""
@lru_cache(None)
def ops():
    import mlx.core as mx
    def make(name,args,out,body):
        return mx.fast.metal_kernel(name="theta3_"+name,input_names=args,output_names=[out],source=body)
    return make("walsh",["x"],"out",_WALSH),make("product",["x","wt"],"out",_PRODUCT),make("wide",["x"],"y",_BFLOAT)

def launch(op,args,shape,n,options=()):
    import mlx.core as mx
    if n%32: raise ValueError("Incomplete SIMD group")
    return op(inputs=list(args),template=list(options),output_shapes=[shape],output_dtypes=[mx.float32],
              grid=(n,1,1),threadgroup=(min(128,n),1,1))[0]

def bf_distance(x):
    """A wide-exponent Gram tile for auxiliary squared distances."""
    import mlx.core as mx
    if x.shape[-2:]!=(8,8): raise ValueError("Distance tile extent")
    s=launch(ops()[2],[x.astype(mx.bfloat16)],x.shape,x.size//2)
    d=s[...,mx.arange(8),mx.arange(8)]
    return mx.maximum(0.,d[...,None,:]+d[...,None]-2*s)

def raw_rotation(x):
    return launch(ops()[0],[x],x.shape,x.size//2)

def rotate(o,z):
    if z.shape[-1]!=64: raise ValueError("Walsh width")
    if o.device!="metal":
        return z@o.array(hadamard()*.125)
    @o.xp.custom_function
    def butterfly(x):
        return raw_rotation(x)
    @butterfly.vjp
    def inverse(p,g,y):
        return (raw_rotation(g),)
    return butterfly(z)

def metal_product(x,w):
    import mlx.core as mx
    a=x.reshape(-1,64)
    b=w.T
    n,d=len(a),len(b)
    if d%8: raise ValueError("Matrix tile columns")
    pad=(-n)%8
    if pad: a=mx.concatenate([a,mx.zeros((pad,64))],axis=0)
    # A power-of-two normalization on each operand also normalizes the low slice.
    def normalize(v):
        scale=2.**mx.clip(10.-mx.ceil(mx.log2(mx.maximum(mx.max(mx.abs(v)),2.**-70))),-100.,80.)
        return raw_rotation(v*scale),scale
    u,s=normalize(a)
    v,t=normalize(b)
    r=launch(ops()[1],[u,v.T],(len(a),d),len(a)*d//2,[("D",d)])
    return ((r[:n]/s)/t).reshape(*x.shape[:-1],d)

def contraction(o,x,w):
    if o.device!="metal": return project(o,x,w)
    @o.xp.custom_function
    def apply(u,v):
        return metal_product(u,v)
    @apply.vjp
    def pull(primals,cot,out):
        a,b=primals
        return cot@b.T,block_product(o,a,cot)
    return apply(x,w)

def monarch(o,x,w,t,count=24):
    """Two block diagonals separated by the 8 by 8 perfect shuffle."""
    from omega.ops import rms
    z=rms(o,x)
    gate=o.softmax(project(o,z,w[f"gate{t}"]),-1)
    z=rotate(o,z)
    # (8,n,8) by (8,8,8*count), then (count,8,n,8) by (count,8,8,8).
    part=z.reshape(-1,8,8).swapaxes(0,1)@w[f"expand{t}"]
    n=len(z)
    p=o.xp.tanh(part).reshape(8,n,count,8)
    q=p.swapaxes(0,2).swapaxes(1,3).swapaxes(2,3)
    v=q@w[f"reduce{t}"]
    y=(v.swapaxes(0,2).swapaxes(2,3).reshape(n,64,count)@gate[...,None]).reshape(n,64)
    return rotate(o,y)*math.sqrt(count)

def condition(o,w,vector):
    """Both heads share the orthogonal coordinates of the graph descriptor."""
    a=(vector.reshape(1,-1)@w["metric_field"]).reshape(64,64)
    b=(vector.reshape(1,-1)@w["dipole_field"]).reshape(64,64)
    return w["metric_in"]@w["gauge"]+.17*a, b
