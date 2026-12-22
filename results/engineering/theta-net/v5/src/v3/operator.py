# (c) 2026 Vlad-Andrei Pomirleanu
"""One-slab implementation. The potential is a symmetric linear map on the charges."""
from functools import lru_cache
import numpy as np
import mlx.core as mx
from . import near,red,compact,schur,network
from .geometry import DET,TWO,DIRECT,RADII
from seal import ensure
from schur.runtime import fp
def fields(l):
    n=l.n
    ensure(n<=4160,'One-slab witness bound')
    y=mx.array(np.c_[l.xyz,l.k])
    ids=red.index(l.near,n)
    grid=tuple(map(mx.array,l.grid))
    levels=tuple(schur.pack(t,n,l.near) for t in l.levels)
    data=y,(mx.array(l.z),mx.array(l.q),ids,grid,levels)
    mx.eval(data)
    return data

def eta(k):
    return mx.exp(-(k[:,None]-.08)*mx.array(RADII)/6.)
def principal(p,r,h,w):
    mat=schur.kernel(p[None],p[None],r[None],r[None],h[None],h[None])[0,-1]
    return mx.sum(schur.inverse(mat,w),axis=1)
def component(x,p,v,z,h,i,r):
    d=x[:,None,:]-p
    rad=mx.sqrt(.16+mx.sum(d*d,axis=2))-.4
    a=(.96+.04*(z[:,None]==h))*mx.exp(rad*(-.02))+.01*(i[:,None]==r)
    b=mx.sum(a*v,axis=1,keepdims=True)
    return b*mx.rsqrt(0.0009+b*b)
def compact_action(y,grid,z,fixed,elements,level):
    row,block,_,_,inv,_,_=level[0]
    x=y[:,:3]
    r=row[0]
    p=red.take(x,block)[0]
    h=elements[r]
    v=principal(p,r,h,inv[0,-1])
    c=component(x,p,v,elements,h,mx.arange(len(y)),r)
    b=c*eta(y[:,3])
    return b*compact.api(fixed)[0](x,b*z,grid)
def assemble(y,z,s,v,u,r):
    h=mx.stack([mx.ones_like(y[:,3]),(y[:,3]-.08)*20.,z.astype(mx.float32)/16.],axis=1)
    return mx.concatenate([h,s,u],axis=1),mx.concatenate([v,r],axis=2)
def first(y,data,name,vector=False):
    z,q,ids,grid,levels=data
    fixed=name==DET;short=len(y)==16
    s,v,phi,cut=near.geometry(y,ids,short)
    a=near.symmetric(phi,ids,q[:,None])
    details=compact_action(y,grid,q[:,None],fixed,z,levels[0])
    far=[schur.operate(y,z,d,ids,cut,q[:,None],fixed) for d in levels]
    if name==TWO:
        u=.1*far[0][0]+.1*far[-1][0];r=.1*far[0][1]+.1*far[-1][1]
        m=far[0][2]
    else:
        u=.1*far[0][0]+.05*far[1][0]+.05*far[2][0]+.1*far[-1][0]
        r=.1*far[0][1]+.05*far[1][1]+.05*far[2][1]+.1*far[-1][1]
        m=.5*(far[1][2]+far[2][2])
    s,v=assemble(y,z,s,v,u,r)
    t=mx.concatenate([details,far[0][2],m,far[-1][2],a],axis=1)
    if vector:return s,v,t,near.force_basis(y,ids,phi,q)
    return s,v,t
def action(y,data,name,source):
    z,q,ids,grid,levels=data
    fixed=name==DET
    _,_,phi,cut=near.geometry(y,ids,len(y)==16)
    def sub(i,j):return schur.operate(y,z,levels[i],ids,cut,source[:,j:j+5],fixed,False)
    local=near.symmetric(phi,ids,source[:,23:])
    b=compact_action(y,grid,source[:,:8],fixed,z,levels[0])
    m=sub(0,13) if name==TWO else .5*(sub(1,13)+sub(2,13))
    return mx.concatenate([b,sub(0,8),m,sub(-1,18),local],axis=1)
def dot(a,b):return mx.sum(a*b)
def potential(y,data,name,t,coef):
    q=data[1]
    return .5*mx.sum(coef*t+action(y,data,name,coef*q[:,None]),axis=1)
def energy(w,y,data,name):
    s,v,t=first(y,data,name)
    a=network.scalar(w,s,v,name)
    u=potential(y,data,name,t,a)
    return .5*mx.sum(data[1]*u),u
def unpack(u,g,k):
    return mx.concatenate([u[:,None],-(g[:,:3]+g[:,3:4]*k)],axis=1)
def predict(w,y,data,name):
    if name==DIRECT:
        s,v,t,b=first(y,data,name,True)
        a,f=network.direct(w,s,v,b,data[1])
        u=potential(y,data,name,t,a)
        return mx.concatenate([u[:,None],f],axis=1)
    k=near.gradient(y,data[2],len(y)==16)
    (u,),(g,)=mx.vjp(lambda r:energy(w,r,data,name)[1],[y],[.5*data[1]])
    return unpack(u,g,k)
def loss(x,y):
    return mx.mean((x[:,0]-y[:,0])**2)+12.*mx.mean((x[:,1:]-y[:,1:])**2)
def second(w,y,data,name,target):
    return mx.value_and_grad(lambda a:loss(predict(a,y,data,name),target))(w)
def dual(w,s,v,t,q,name):
    def f(a,b):
        x=network.scalar(w,a,b,name)
        return .5*dot(x,t*q[:,None]),x
    (_,coef),(ds,dv)=mx.value_and_grad(f,(0,1))(s,v)
    return coef,ds,dv
def tangent_loss(w,s,v,ds,dv,bar,weight,name):
    (a,),(da,)=mx.jvp(lambda r,z:network.scalar(w,r,z,name),[s,v],[ds,dv])
    return dot(a,bar)+dot(da,weight)
def mixed(w,y,data,name,target=None):
    z,q,ids,grid,levels=data
    if name==DIRECT:
        if target is None:return predict(w,y,data,name)
        return second(w,y,data,name,target)
    (s,v,t)=first(y,data,name)
    coef,hs,hv=dual(w,s,v,t,q,name)
    u=potential(y,data,name,t,coef)
    (_,),(g,)=mx.vjp(lambda a:sum(dot(k,b) for k,b in zip(first(a,data,name),(hs,hv,.5*q[:,None]*coef))),
                     [y],[mx.array(1.,dtype=mx.float32)])
    dk=near.gradient(y,ids,len(y)==16)
    pred=unpack(u,g,dk)
    if target is None:return pred
    value,bar=mx.value_and_grad(loss)(pred,target)
    dy=-mx.concatenate([bar[:,1:],mx.sum(bar[:,1:]*dk,axis=1,keepdims=True)],axis=1)
    _,(ds,dv,dt)=mx.jvp(lambda a:first(a,data,name),[y],[dy])
    bu=bar[:,0:1]
    gain=16384. if name==DET else 1.
    b=action(y,data,name,mx.broadcast_to(bu*gain,t.shape))/gain
    force=mx.stop_gradient(.5*q[:,None]*t)
    a=mx.stop_gradient(.5*(t*bu+q[:,None]*(b+dt)))
    grads=mx.grad(lambda theta:tangent_loss(theta,s,v,ds,dv,a,force,name))(w)
    return value,grads
@lru_cache(None)
def compiled(name,n,mode):
    if mode=='pred':return mx.compile(lambda w,d:mixed(w,*d,name))
    if mode=='step':return mx.compile(lambda w,d,y:mixed(w,*d,name,y))
    if mode=='second':return mx.compile(lambda w,d,y:second(w,*d,name,y))
    if mode=='reference':return mx.compile(lambda w,d:predict(w,*d,name))
    raise ValueError('Computation')
