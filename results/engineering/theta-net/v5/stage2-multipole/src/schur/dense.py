# (c) 2026 Vlad-Andrei Pomirleanu
"""Row-sliced dense pair algebra and reverse products for large orders.

The same two gated triangular updates, transition and attention are used at
every order. The split between rows is only an evaluation order.
"""
from functools import lru_cache
import numpy as np
from .models import *
from . import guards

def chunks(n,tile):
    for i in range(0,n,tile):yield slice(i,min(n,i+tile))

@mx.compile
def span_features(c,pos,z,idx,jdx):
    i=idx[:,None];j=jdx[None,:]
    same=c[i]==c[j];g=mx.where(same,mx.abs(pos[i]-pos[j]),0).astype(mx.float32)
    a=mx.minimum(z[i],z[j]);b=mx.maximum(z[i],z[j])
    code=127*a+47*b+11*(i+j)+3*mx.abs(i-j)
    return mx.stack([same,~same,g==1,g==2,g==3,g==4,g>=12,mx.log1p(g)/6.,
                mx.exp(-g/5.)*same,mx.exp(-g/30.)*same,mx.cos(g*.29),mx.sin(g*.41),
                a==b,a>=20,mx.cos(.32*a+.71*b),mx.cos((code%103)*.317)],axis=2)
@mx.compile
def distance_features(a,b):
    v=a[:,None,:]-b[None,:,:]
    d=mx.sqrt(mx.sum(v*v,axis=2))
    t=(d[:,:,None]-mx.linspace(0,24,16))/1.8
    return mx.exp(-t*t)

def context(o):
    if o.task=='N1':
        return tuple(mx.array(x) for x in (o.chain,o.index,o.z))+(mx.arange(len(o)),)
    return (mx.array(o.x),)
def relations(ctx,sl,dt):
    if len(ctx)==1:e=distance_features(ctx[0][sl],ctx[0])
    else:e=span_features(*ctx[:3],ctx[3][sl],ctx[3])
    return e.astype(dt)

def input_layer(w,f):
    return transition_start(w,mx.tanh(f@w['single']))
def outer(w,hi,h,e):
    return mx.tanh((hi@w['outer'][:,:C])[:,None,:]+(h@w['outer'][:,C:])[None,:,:]+e@w['pair'])
def post(w,z,y):
    u=z+mx.sigmoid(norm(z)@w['gate'])*y
    return u+gate(norm(u)@w['swiglu'])@w['transition']
def dense_post(w,z,p,q):
    return post(w,z,mx.concatenate((p,q),axis=2)@w['contraction'])
def mix_post(w,z,zt,rows,cols):
    left=rows@w['directions'][:,:C]
    right=cols@w['directions'][:,C:]
    return post(w,z,left[:,None,:]+right[None,:,:]+norm(zt)@w['transpose'])
def side(w,z):return mx.concatenate(sides(w,'',z),axis=2)
def out_row(l,r,a,b):
    out=(l@r.swapaxes(1,2)).transpose(1,2,0)
    inc=(a.swapaxes(1,2)@b).transpose(1,2,0)
    scale=1./math.sqrt(r.shape[1])
    return out*scale,inc*scale
def projection(w,z):
    return mx.mean(z,axis=1),mx.sum(z,axis=0)
def rms_pool(z):return norm(z)
def pull(fun):
    def back(g,w,*x):
        def fn(w,*z):return mx.sum(fun(w,*z)*g)
        return mx.grad(fn,argnums=tuple(range(1+len(x))))(w,*x)
    return mx.compile(back)
initial=mx.compile(input_layer)
initial_grad=pull(input_layer)
outer_row=mx.compile(outer)
outer_grad=mx.compile(mx.grad(lambda w,a,b,e,g:mx.sum(outer(w,a,b,e)*g),argnums=(0,1,2)))
dense_end=mx.compile(dense_post);dense_grad=pull(dense_post)
mix_end=mx.compile(mix_post);mix_grad=pull(mix_post)
side_row=mx.compile(side);side_grad=pull(side)
tri_row=mx.compile(out_row)
rms_grad=mx.compile(mx.grad(lambda z,g:mx.sum(norm(z)*g),argnums=0))

def layer_params(w,s):
    return {k[1:]:v for k,v in w.items() if k.startswith(s)}
def materialize(x):
    mx.eval(x)
    return x
def collect(out):
    x=materialize(mx.concatenate(out,axis=0))
    out.clear()
    return x
def add(d,v,prefix=''):
    for k,t in v.items():d[prefix+k]=d.get(prefix+k,0)+t

def build_sides(w,parts):
    rows=[]
    for z in parts:
        rows.append(materialize(side_row(w,z)))
    # The storage is channel major for contiguous BLAS triangle products.
    value=materialize(mx.concatenate([u.transpose(2,0,1) for u in rows],axis=1))
    return mx.split(value,4,axis=0)
def pools(parts):
    row=[];total=0
    for z in parts:
        v=norm(z);row.append(mx.mean(v,axis=1))
        total=total+mx.sum(v,axis=0)
        mx.eval(row[-1],total)
    return collect(row),materialize(total/sum(len(z) for z in parts))
def forward_block(name,w,parts,slabs):
    out=[]
    if name==DENSE:
        l,r,a,b=build_sides(w,parts)
        for z,sl in zip(parts,slabs):
            p,q=tri_row(l[:,sl],r,a[:,:,sl],b)
            out.append(materialize(dense_end(w,z,p,q)))
    else:
        rr,cc=pools(parts)
        for z,sl in zip(parts,slabs):
            zt=mx.concatenate([u[:,sl,:] for u in parts],axis=0).swapaxes(0,1)
            out.append(materialize(mix_end(w,z,zt,rr[sl],cc)))
    return out

def reverse_dense(w,parts,slabs,dz):
    l,r,a,b=build_sides(w,parts)
    d={};local=[];gp=[];gq=[]
    for z,sl,t in zip(parts,slabs,dz):
        p,q=tri_row(l[:,sl],r,a[:,:,sl],b)
        g,h,u,v=dense_grad(t,w,z,p,q)
        add(d,g);local.append(h);gp.append(u);gq.append(v)
        mx.eval(d,h,u,v)
    dz.clear()
    ps=collect(gp).transpose(2,0,1);qs=collect(gq).transpose(2,0,1)
    scale=1./math.sqrt(l.shape[1])
    # Multiplication by the transpose of each of the four triangle maps.
    out=[]
    for z,sl,t in zip(parts,slabs,local):
        dl=ps[:,sl]@r
        dr=ps[:,:,sl].swapaxes(1,2)@l
        da=b[:,sl]@qs.swapaxes(1,2)
        db=a[:,sl]@qs
        ds=mx.concatenate((dl,dr,da,db),axis=0).transpose(1,2,0)*scale
        g,r0=side_grad(ds,w,z);add(d,g);out.append(t+r0)
        mx.eval(d,out[-1])
    return d,out

def reverse_mix(w,parts,slabs,dz):
    rr,cc=pools(parts);n=len(rr)
    d={};local=[];opposite=[];dr=[];dc=0
    for z,sl,t in zip(parts,slabs,dz):
        zt=mx.concatenate([u[:,sl,:] for u in parts],axis=0).swapaxes(0,1)
        g,h,u,a,b=mix_grad(t,w,z,zt,rr[sl],cc)
        add(d,g);local.append(h);opposite.append(u);dr.append(a);dc=dc+b
        mx.eval(d,local[-1],opposite[-1],a,dc)
    dz.clear()
    full=collect(opposite).swapaxes(0,1);out=[]
    for z,sl,t,u in zip(parts,slabs,local,dr):
        dmean=(u[:,None,:]+dc[None,:,:])*(1./n)
        out.append(materialize(t+full[sl]+rms_grad(z,dmean)))
    return d,out

def begin(v,w,dt,span):
    n=len(v);ctx=context(v.batch.obs);h=materialize(initial(w,v.fields[0].astype(dt)))
    slabs=list(chunks(n,span))
    z=[materialize(outer_row(w,h[sl],h,relations(ctx,sl,dt))) for sl in slabs]
    return ctx,h,z,slabs

def forward(v,w,precision='fp32',span=None):
    n=len(v);dt=PRECISION[precision]
    span=span or (256 if n<=2048 else 128)
    ws={k:r.astype(dt) for k,r in w.items()}
    ctx,h,z,slabs=begin(v,ws,dt,span)
    for l in range(2):z=forward_block(v.name,layer_params(ws,str(l)),z,slabs)
    joined=collect(z)
    site=materialize(finish(ws,single(ws,h,joined)))
    return site,joined

@lru_cache(None)
def terminal(name,task):
    def objective(w,h,z,direction,q,y):
        site=finish(w,single(w,h,z))
        return loss(task,project(name,task,w,site,z,direction,q),y)
    return mx.compile(mx.value_and_grad(objective,argnums=(0,1,2)))

def training(v,w,q,y,precision='fp32',span=192):
    from .execute import cast_query
    n=len(v);dt=PRECISION[precision]
    ws={k:r.astype(dt) for k,r in w.items()}
    ctx,h,z0,slabs=begin(v,ws,dt,span)
    middle=forward_block(v.name,layer_params(ws,'0'),z0,slabs)
    z=forward_block(v.name,layer_params(ws,'1'),middle,slabs)
    joined=collect(z)
    val,(g,dh,dz)=terminal(v.name,v.task)(ws,h,joined,v.fields[3].astype(dt),cast_query(q,dt),y)
    mx.eval(val,g,dh,dz)
    del joined
    parts=[dz[sl] for sl in slabs]
    del dz
    for s,src in (('1',middle),('0',z0)):
        fn=reverse_dense if v.name==DENSE else reverse_mix
        rows,parts=fn(layer_params(ws,s),src,slabs,parts)
        add(g,rows,s);mx.eval(g);src.clear()
    hparts=[]
    sub={key:ws[key] for key in ('outer','pair')}
    for t,sl in zip(parts,slabs):
        a,b,c=outer_grad(sub,h[sl],h,relations(ctx,sl,dt),t)
        add(g,a);dh=dh+c;hparts.append(b)
        mx.eval(g,dh,b)
    dh=dh+collect(hparts)
    inc,_=initial_grad(dh,{k:a for k,a in ws.items() if k.startswith('early') or k=='single'},v.fields[0].astype(dt))
    add(g,inc)
    return val,{k:val.astype(mx.float32) for k,val in g.items()}
