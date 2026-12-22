# (c) 2026 Vlad-Andrei Pomirleanu
"""MLX two-level moment contractions, polar filters and scalar-vector residual layers."""
from functools import lru_cache
import math
import numpy as np
import mlx.core as mx
from schur.runtime import fp,ix,output
from schur.models import loss
from seal import ensure
from .geometry import DET,BF,GLOBAL,B
from .weights import walsh,block,head
GRID=2.**30
def shell(r):
    # The last edge of a sixteen-site system has zero weight.
    k=mx.array([0.,.04,.12,.35])
    f=mx.array([math.pi*i/12. for i in range(1,9)])
    t=r[...,None];inv=(t>0.).astype(mx.float32)/mx.maximum(t,.06)
    a=mx.exp(-t*k)*inv
    return mx.concatenate([a,a*inv,mx.sin(mx.minimum(t,12.)*f)*inv],axis=-1)
def embedding(f):
    return f@mx.array(walsh())
def tile(layout,a,b,cache=False):
    ensure(a%B==b%B==0 and 0<=a<b<=layout.rows,'Whole leaves')
    s,t=a//B,b//B
    r=mx.array(layout.r[a:b])
    ul=layout.ul[s:t] if layout.ul.shape[-1] else np.zeros((t-s,5,B,1),'f')
    values=(mx.array(layout.xyz[a:b]),mx.array(layout.ug[s:t]),mx.array(ul),
            shell(r),mx.array(layout.unit[a:b]))
    if cache:mx.eval(values)
    return values
def fields(layout):
    ensure(layout.rows<=4160,'Unsliced witness limit')
    x=embedding(mx.array(layout.f))
    a=tile(layout,0,layout.rows)
    meta=tuple(mx.array(z) for z in (layout.gg,layout.mg,layout.frame))
    flat=layout.near.ravel()
    offsets=ix(np.r_[0,np.cumsum(np.bincount(flat,minlength=layout.rows))])
    pos=ix(np.argsort(flat,kind='stable'))
    data=x,a,(mx.array(layout.near),mx.array(offsets),mx.array(pos)),meta
    mx.eval(data)
    return data
def polar(w,h,v):
    a=h@w['source'];b=v@w['vsource'] if 'vsource' in w else None
    return a,b
def project_neighbors(w,h,v):
    a,b=polar(w,h,v)
    if b is None:return a[:,13:]
    return mx.concatenate([a[:,13:],b[:,:,5:].reshape(-1,24)],axis=-1)
def moments(x,a,b):
    # Source order is monopole, three dipole components, quadratic and the three vector channels.
    xx=mx.sum(x*x,axis=1,keepdims=True)
    loc=mx.concatenate([mx.ones_like(xx),x,xx],axis=-1)
    raw=a[:,:5,None]*loc[:,None,:]
    if b is not None:raw=mx.concatenate([raw,b[:,:,:5].transpose(0,2,1)],axis=-1)
    return raw.reshape(-1,B,5,raw.shape[-1]).transpose(0,2,1,3)
def lift(u,s):
    return u.swapaxes(-1,-2)@s
def grid_terms(u,s):
    products=u[...,None]*s[...,None,:]
    return mx.sum(mx.round(products*GRID).astype(mx.int64),axis=(0,2))
@mx.custom_function
def integer_gather(u,s):
    return grid_terms(u,s).astype(mx.float32)/GRID
@integer_gather.vjp
def _integer_pull(primals,dy,y):
    # Straight-through derivative of grid rounding.
    u,s=primals
    return s@dy.swapaxes(-1,-2),u@dy
def gather(u,s,fixed):
    if fixed:return integer_gather(u,s)
    return mx.sum(lift(u,s),axis=0)
def upward(w,h,v,x,u,fixed=False):
    a,b=polar(w,h,v)
    return gather(u,moments(x,a,b),fixed)
def dual(w,raw,gram):
    # Whitened Cholesky basis. Use the same action on each Cartesian component.
    m=w['gram'][:,0,None,None]*raw+w['gram'][:,1,None,None]*(gram@raw)
    tri=gram@(gram@raw[:,:,0:1])
    return mx.concatenate([m[:,:,:1]+w['gram'][:,2,None,None]*tri,m[:,:,1:]],axis=2)
@mx.custom_function
def fixed_scatter(u,z):return u@z
@fixed_scatter.vjp
def _scatter_pull(primals,dy,y):
    u,z=primals
    scale=GRID*(2.**14)
    parts=mx.round((u.swapaxes(-1,-2)@dy)*scale).astype(mx.int64)
    return dy@z.swapaxes(-1,-2),mx.sum(parts,axis=0).astype(mx.float32)/scale
def far(w,a,b,data,global_raw,gg,mg,local=True,fixed=False):
    x,ug,ul,_,_=data
    if gg is None:z=ug@global_raw
    else:
        coeff=mx.concatenate([dual(w,global_raw,gg),mg],axis=2)
        z=fixed_scatter(ug,coeff) if fixed else ug@coeff
    if local:
        src=moments(x,a,b)
        mass=mx.sum(ul,axis=2)[...,None]
        mass=mx.sign(mass)*mx.log1p(mx.abs(mass))
        z=z+ul@mx.concatenate([lift(ul,src),mass],axis=-1)
    y=z.transpose(0,2,3,1).reshape(len(x),z.shape[-1],5)
    y=y@w['scales']
    mono=y[:,0];first=y[:,1:4];second=y[:,4]
    quad=mx.sum(x*x,axis=1)[:,None]*mono-2.*mx.sum(x[:,:,None]*first,axis=1)+second
    dip=x[:,:,None]*mono[:,None,:]-first
    return mono,quad,dip,y[:,5:8] if b is not None else None,y[:,-1]
def near(w,a,edge,rad,unit):
    taps=rad@w['filters']
    scalar=mx.sum(taps[:,:,:8]*edge[:,:,:8],axis=1)
    coeff=taps[:,:,8:16]*edge[:,:,8:16]
    vec=mx.sum(unit[:,:,:,None]*coeff[:,:,None,:],axis=1)*a[:,None,5:13]
    if 'vsource' in w:
        vec=vec+mx.sum(taps[:,:,None,16:]*edge[:,:,16:].reshape(len(a),16,3,8),axis=1)
    return scalar,vec
def sat(z,level):
    return z*mx.rsqrt(1.+(1./(level*level))*z*z)
def orient(z,level):
    return z*mx.rsqrt(1.+(1./(level*level))*mx.sum(z*z,axis=1,keepdims=True))
def silu(x):return x*mx.sigmoid(x)
@mx.custom_function
def low(x,w):
    return (x.astype(mx.bfloat16)@w.astype(mx.bfloat16)).astype(mx.float32)
@low.vjp
def low_pull(primals,dy,y):
    x,w=primals
    q=lambda t:t.astype(mx.bfloat16).astype(mx.float32)
    return dy@q(w).swapaxes(-1,-2),q(x).swapaxes(-1,-2)@dy
def mix(w,h,v,fields,local_fields,bf):
    mono,quad,dip,vfar,mass=fields
    scalar,direction=local_fields
    groups=[.12*orient(dip,2.),direction]
    if vfar is not None:groups=[v,groups[0],.16*orient(vfar,2.),direction]
    vectors=mx.concatenate(groups,axis=-1)
    p,q,dv=mx.split(vectors@w['vectors'],3,axis=-1)
    norm=mx.sqrt(1.e-6+mx.sum(p*p,axis=1));dot=mx.sum(p*q,axis=1)
    basic=mx.concatenate([.24*sat(mono,8.),.2*sat(quad,6.),sat(scalar,4.)],axis=1)
    inv=mx.concatenate([h,basic,.04*mass,norm,dot],axis=1)
    inp=inv*mx.rsqrt(mx.mean(inv*inv,axis=1,keepdims=True)+1.e-5)*w['gain']+w['shift']
    # Explicit contraction groups avoid selecting a different split of the reduction axis at small row counts.
    bank=w['expand'].reshape(103,4,258).transpose(1,0,2)
    inp=mx.broadcast_to(inp,(4,len(inp),103))
    part=silu(low(inp,bank) if bf else inp@bank)
    kernels=w['reduce'].reshape(4,258,72)
    out=mx.sum(low(part,kernels) if bf else part@kernels,axis=0)
    delta=.2*out[:,:64]+.35*(basic@w['skip'])+w['bias']
    gate=.5+.3*mx.tanh(out[:,64:]+silu(h@w['gate1'])@w['gate2'])
    return h+delta,v+gate[:,None,:]*dv
def downward(w,h,v,data,edges,raw,gg,mg,local=True,bf=False,isolate=False,fixed=False):
    a,b=polar(w,h,v)
    z=far(w,a,b,data,raw,gg,mg,local,fixed)
    if isolate:z=tuple(mx.zeros_like(t) if t is not None else t for t in z)
    near_fields=near(w,a,edges,data[3],data[4])
    return mix(w,h,v,z,near_fields,bf)
def read(w,h,v,basis):
    return mx.concatenate([h@w['scalar']+w['offset'],(v@w['force'])[:,:,0]@basis.T],axis=1)
@lru_cache(None)
def reverse_kernel():
    from pathlib import Path
    return mx.fast.metal_kernel(name='adjacent_rows',input_names=['derivative','offsets','positions'],
          output_names=['answer'],source=Path(__file__).with_name('neighbors.metal').read_text())
@mx.custom_function
def read_edges(x,idx,offsets,pos):return x[idx]
@read_edges.vjp
def _edges_pull(primals,dy,y):
    x,idx,offsets,pos=primals
    g,=reverse_kernel()(inputs=[dy,offsets,pos],template=[('D',x.shape[1])],grid=(x.size,1,1),
                         threadgroup=(256,1,1),output_shapes=[x.shape],output_dtypes=[mx.float32])
    return g,mx.zeros_like(idx),mx.zeros_like(offsets),mx.zeros_like(pos)
def network(w,data,name,isolate=False,save=False,cpu=False):
    f,t,idx,(gg,mg,basis)=data
    h=f@w['embed'];v=mx.zeros((len(f),3,8),dtype=mx.float32)
    stats=[]
    for j in range(4):
        z=block(w,j)
        raw=upward(z,h,v,t[0],t[1],name==DET)
        sources=project_neighbors(z,h,v)
        edges=sources[idx[0]] if cpu else read_edges(sources,*idx)
        if save:stats.append((h,v,raw,far(z,*polar(z,h,v),t,raw,gg,mg,name!=GLOBAL)))
        h,v=downward(z,h,v,t,edges,raw,gg,mg,name!=GLOBAL,name==BF,isolate,name==DET)
    result=read(head(w),h,v,basis)
    return (result,stats) if save else result
@lru_cache(None)
def compiled(name,n,action):
    def forward(w,data):return network(w,data,name)
    def objective(w,data,y):return loss('N2',forward(w,data)[:n],y[:n])
    return mx.compile(mx.value_and_grad(objective) if action=='step' else forward)
def full(layout,w,target=None,data=None):
    if data is None:data=fields(layout)
    if target is None:
        return layout.restore(output(compiled(layout.name,len(layout),'pred')(w,data)))
    y=mx.array(layout.target(target))
    val,g=compiled(layout.name,len(layout),'step')(w,data,y)
    mx.eval(val,g)
    return float(val),g
