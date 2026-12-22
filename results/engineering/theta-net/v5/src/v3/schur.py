# (c) 2026 Vlad-Andrei Pomirleanu
"""Differentiable conditional cross kernels, masses and relative moments."""
import numpy as np
import mlx.core as mx
from .red import take,accum,index,column
from .geometry import LENGTHS
from .near import symmetric

def inverse(k,w0):
    w=2.*w0-(w0@k)@w0
    w=2.*w-(w@k)@w
    return .5*(w+mx.swapaxes(w,-1,-2))
def kernel(a,b,ia,ib,za,zb):
    dx=a[:,:,None,:]-b[:,None,:,:]
    d=mx.sqrt(.16+mx.sum(dx*dx,axis=-1))-.4
    s=.96+.04*(za[:,:,None]==zb[:,None,:]).astype(mx.float32)
    same=(ia[:,:,None]==ib[:,None,:])
    live=(ia[:,:,None]>=0)&(ib[:,None,:]>=0)
    exponent=-1./mx.array(LENGTHS)
    return (s[:,None]*mx.exp(d[:,None]*exponent[None,:,None,None])+.01*same[:,None])*live[:,None]
def diagonal(k,p):
    return k+(p<0)[:,None,:,None]*mx.eye(p.shape[1])
def pivots(y,z,d,halo=None):
    ids,packed,source,sel,inv0,cinv0,inside=d
    c=cinv0.shape[-1]
    if halo is None:
        q=take(y[:,:3],packed);h=z[packed[0]]
    else:q,h=halo
    j=ids[:,c:]
    p=q[:,c:]
    b=h[:,c:]
    kp=kernel(p,p,j,j,b,b)
    if c:
        r=ids[:,:c];u=q[:,:c];a=h[:,:c]
        kc=kernel(u,u,r,r,a,a)
        cs=kernel(u,p,r,j,a,b)
        e=inverse(diagonal(kc,r),cinv0)@cs
        kp=kp-mx.swapaxes(cs,-1,-2)@e
    else:e=None
    return q,h,e,inverse(diagonal(kp,j),inv0)
def panels(y,z,d,halo=None):
    ids,packed,source,sel,inv0,cinv0,inside=d
    c=cinv0.shape[-1]
    p,h,e,w=pivots(y,z,d,halo)
    i=source[0]
    x=take(y[:,:3],source)
    active=inside[:,None,:,None]
    raw=kernel(x,p,i,ids,z[i],h)*active
    k=raw[:,:,:,c:]
    u=k-raw[:,:,:,:c]@e if c else k
    v=u@w
    return x,k,u,v
def moments(x):
    a=x/32.
    return mx.concatenate([mx.ones_like(a[:,:,:1]),a,mx.sum(a*a,axis=-1,keepdims=True)],axis=-1)
def relative_fields(x,res):
    y=x/32.
    s=res[:,:,0]
    a=res[:,:,1:4].transpose(0,2,1)
    v=y[:,:,None]*s[:,None,:]-a
    t=mx.sum(y*y,axis=-1,keepdims=True)*s-2.*mx.sum(y[:,:,None]*a,axis=1)+res[:,:,4]
    return mx.concatenate([s,t],axis=-1),v
def sums(a,fixed):
    return column(a.swapaxes(0,2)).swapaxes(0,1) if fixed else mx.sum(a,axis=2)
def contract(u,h,fixed):
    # h has one source bank or one bank per physical length.
    if not fixed:return u.swapaxes(-1,-2)@h
    a=u[:,:,:,:,None]*h[:,:,:,None,:]
    return sums(a,True)
def sources(q,source):
    a=take(q,source)
    return a.swapaxes(1,2)[:,:,:,None]
def unpad(a,sel):
    return a.transpose(0,2,1,3).reshape(-1,a.shape[1],a.shape[3])[sel]
def scatter(v,b,sel):return unpad(v@b,sel)
def edges(u,v,sel,ids,cut,same):
    p=unpad(u,sel)
    t=unpad(v,sel)
    diag=mx.sum(p*t,axis=-1)
    nbr=take(p,ids)
    overlap=mx.sum(t[:,None,:,:]*nbr,axis=-1)*(cut*same)[:,:,None]
    return diag,overlap
def subtract(z,diag,overlap,q,ids):
    return z-diag*q-.5*mx.sum(overlap*take(q,ids),axis=1)-.5*accum(overlap*q[:,None],ids)
def operate(y,z,d,ids,cut,q,fixed,context=True,halo=None):
    data,same=d
    _,_,source,sel,_,_,_=data
    x,k,u,v=panels(y,z,data,halo)
    b=sources(q,source)
    if context:
        r=moments(x)[:,None]
        agg=contract(u,r,fixed)
        partition=1.+sums(k,fixed)
        res=scatter(v,agg/partition[:,:,:,None],sel)
        h,vector=relative_fields(y[:,:3],res)
    a=contract(u,b,fixed)
    values=scatter(v,a,sel)[:,:,0]
    diag,overlap=edges(u,v,sel,ids,cut,same)
    # At sixteen sites the other fifteen charges are all in the untapered list.
    action=mx.zeros_like(values) if len(y)==16 and halo is None else subtract(values,diag,overlap,q,ids)
    if context:return h,vector,action
    return action

def pack(t,n,near,offset=0,halo=False):
    # Local rows are contiguous in one partition. The two boundary groups may be partial.
    labels=(np.arange(n)+offset+t.shift)//t.block
    left=labels[0];right=labels[-1]+1
    counts=np.bincount(labels-left);m=len(counts)
    b=int(max(counts))
    positions=np.arange(b)[None,:]
    active=positions<counts[:,None]
    r=np.where(active,positions+(np.cumsum(counts)-counts)[:,None],0)
    sel=np.flatnonzero(active)
    c,p,cw,iw=t.take(left,right)
    a=np.concatenate([c,p],axis=1)
    # Pivots outside a local tile are supplied as a separate halo in the large path.
    ok=a>=0
    if halo:
        raw=np.maximum(a,0)
        a=np.where(ok,np.where(a>=offset,a-offset,a+1048576),-1)
        packed=()
    else:
        a=np.where(ok,a-offset,-1)
        if np.any((a[ok]<0)|(a[ok]>=n)):raise ValueError('Missing pivot coordinates')
        packed=index(np.maximum(a,0),n)
    data=(mx.array(a,dtype=mx.int32),packed,index(r,n),mx.array(sel,dtype=mx.int32),
          mx.array(iw.astype('f')),mx.array(cw.astype('f')),mx.array(active))
    if halo:
        return data,raw
    return data,mx.array(labels[near]==labels[:,None])
