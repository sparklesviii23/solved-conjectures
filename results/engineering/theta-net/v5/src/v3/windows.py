# (c) 2026 Vlad-Andrei Pomirleanu
"""Bounded row sweeps over the compact state and per-edge pullbacks."""
from functools import lru_cache
import numpy as np
import mlx.core as mx
from schur.runtime import fp,ix,ptr,lib
from schur import guards
from seal import ensure
import ctypes as ct
from .geometry import DET,TWO,BF,MAIN,DIRECT,WIDE
from . import near,red,network,operator,compact,schur

def spans(n,width):
    for i in range(0,n,width):yield slice(i,min(n,i+width))
def arr(x):return mx.array(np.ascontiguousarray(x))
def scatter(out,keys,value):
    a=ix(keys).reshape(-1);v=fp(value).reshape(len(a),-1)
    ensure(out.dtype==np.float32 and out.ndim==2 and out.strides[1]==4 and out.shape[1]==v.shape[1],'Transpose layout')
    ensure(lib().accumulate_edges(len(out),len(a),v.shape[1],out.strides[0]//4,ptr(a),ptr(v),ct.c_void_p(out.ctypes.data))==0,
           'Transpose bounds')
def read(*a):
    mx.eval(*a)
    return tuple(np.asarray(x) for x in a)
def ranges(n,block,shift,width):
    count=max(1,width//block)
    for start in range(0,n+shift,count*block):
        yield slice(max(0,start-shift),min(start+count*block-shift,n))
def inner(x,y):return mx.sum(x*y)

def local(y,v,short):
    ab=v-y[:,None]
    d=ab[:,:,:3];d2=mx.sum(d*d,axis=2)
    cut=near.cutoff(d2,short)
    phi=near.basis(d2,y[:,3:4]+.5*ab[:,:,3],cut)
    vec=(d.swapaxes(1,2)@phi[:,:,4:20:5])/16.
    return mx.sum(phi,axis=1)/16.,vec,phi,cut
def pairterms(phi,q,nq):return .5*mx.sum(phi*nq,axis=1),.5*(phi*q[:,None,:])
@lru_cache(None)
def neighbors(short,direct):
    @mx.compile
    def forward(y,v,q,nq):
        h,b,p,c=local(y,v,short)
        ab=v-y[:,None,:]
        mask=mx.ones_like(c)
        if short:mask=mask*(mx.arange(16)<15)[None,:]
        dk=near.fit_gradient(ab[:,:,:3],ab[:,:,3],mask)
        T,E=pairterms(p,q,nq)
        if direct:
            V=(-ab[:,:,:3].swapaxes(1,2))@(p*nq)
            return h,b,T,E,c,dk,V
        return h,b,T,E,c,dk
    @mx.compile
    def backward(y,v,q,nq,a,na,hs,hv,gc):
        def fn(r,t):
            s,b,p,c=local(r,t,short)
            bar=.25*(q[:,None,:]*nq)*(a[:,None,:]+na)
            return inner(hs,s)+inner(hv,b)+inner(gc,c)+inner(bar,p),p
        (_,phi),(g,h)=mx.value_and_grad(fn,(0,1))(y,v)
        z,e=pairterms(phi,q*a,nq*na)
        return z,e,g,h
    @mx.compile
    def action(y,v,a,na):
        _,_,p,_=local(y,v,short)
        z,e=pairterms(p,a,na)
        return z,e
    @mx.compile
    def tangent(y,v,q,nq,dy,dv,b,nb):
        (_,_,p,_),(ds,vec,dp,dc)=mx.jvp(lambda r,t:local(r,t,short),[y,v],[dy,dv])
        a,e=pairterms(dp,q,nq)
        u,f=pairterms(p,b,nb)
        return ds,vec,a+u,e+f,dc
    return forward,backward,tangent,action

def near_pass(s,mode):
    f=neighbors(s.n==16,s.direct)
    if mode=='base':
        dst=s.t[:,23:];D=s.d;cut=s.cut
    elif mode=='tangent':
        dst=s.dt[:,23:];D=s.dd;cut=s.dcut
    else:
        dst=s.other[:,23:]
    extra=np.zeros_like(dst,order='C')
    chain=np.zeros_like(s.y) if mode=='adjoint' and not s.direct else None
    for b in spans(s.n,s.width):
        j=s.l.near[b]
        v=arr(s.y[j]);y=arr(s.y[b]);q=arr(s.q[b]);nq=arr(s.q[j])
        if mode=='base':
            h,r,w,e,c,dk,*u=read(*f[0](y,v,q,nq))
            dst[b]=w;D[b,3:27]=h;D[b,37:49]=r.reshape(len(h),12)
            cut[b]=c;s.dk[b]=dk
            if u:s.basis[b]=u[0]
        elif mode=='adjoint':
            a=arr(s.a[b,23:]);na=arr(s.a[j,23:])
            if not s.direct:
                z,e,g,h=read(*f[1](y,v,q,nq,a,na,arr(s.h[b,3:27]),arr(s.h[b,37:49].reshape(-1,3,4)),arr(s.gc[b])))
                s.g[b]+=g;scatter(chain,j,h)
            else:z,e=read(*f[3](y,v,q*a,nq*na))
            dst[b]=z
        else:
            h,r,w,e,c=read(*f[2](y,v,q,nq,arr(s.dy[b]),arr(s.dy[j]),arr(s.bu[b]),arr(s.bu[j])))
            dst[b]=w;D[b,3:27]=h;D[b,37:49]=r.reshape(len(h),12);cut[b]=c
        scatter(extra,j,e)
    dst+=extra
    if chain is not None:s.g+=chain


@mx.compile
def mode_value(x,p,v,z,h,i,r):
    return operator.component(x,p,v,z,h,i,r)
@mx.compile
def mode_dir(x,p,v,z,h,i,r,u,t,d):
    return mx.jvp(lambda a,b,c:operator.component(a,b,c,z,h,i,r),[x,p,v],[u,t,d])[1][0]
@mx.compile
def mode_pull(x,p,v,z,h,i,r,c):
    def fn(a,b,t):return inner(operator.component(a,b,t,z,h,i,r),c)
    a=mx.broadcast_to(p,(len(x),)+p.shape)
    b=mx.broadcast_to(v,(len(x),len(v)))
    return mx.grad(fn,(0,1,2))(x,a,b)

def localization(s,bar=None):
    """The constant pivot vector is projected with the live global inverse."""
    tier=s.l.levels[0]
    piv=tier.pivot[0];r=arr(piv);h=arr(s.l.z[piv])
    w=arr(tier.iw[0,-1].astype('f'))
    p=arr(s.l.xyz[piv])
    fn=lambda a:operator.principal(a,r,h,w)
    v=fn(p)
    if bar is not None:
        dt=np.int64 if s.fixed else np.float64
        dp=np.zeros(p.shape,dt);dv=np.zeros(v.shape,dt)
        scale=2.**42
    else:
        if not hasattr(s,'dy'):s.window=np.empty((s.n,1),'f')
        if hasattr(s,'dy'):
            t=arr(s.dy[piv,:3]);d=mx.jvp(fn,[p],[t])[1][0]
            s.dwindow=np.empty_like(s.window)
    for b in spans(s.n,s.width):
        x=arr(s.l.xyz[b])
        params=x,p,v,arr(s.l.z[b]),h,mx.arange(b.start,b.stop),r
        if bar is not None:
            dx,u,j=read(*mode_pull(*params,arr(bar[b])))
            s.g[b,:3]+=dx
            if s.fixed:
                dp+=np.rint(u.astype('d')*scale).astype(dt).sum(0)
                dv+=np.rint(j.astype('d')*scale).astype(dt).sum(0)
            else:
                dp+=u.sum(0,dtype=dt);dv+=j.sum(0,dtype=dt)
        elif hasattr(s,'dy'):
            s.dwindow[b]=fp(mode_dir(*params,arr(s.dy[b,:3]),t,d))
        else:s.window[b]=fp(mode_value(*params))
    if bar is not None:
        if s.fixed:dp=dp/scale;dv=dv/scale
        q=mx.vjp(fn,[p],[arr(fp(dv))])[1][0]
        s.g[piv,:3]+=fp(dp)+fp(q)

def compact_pass(s,mode):
    fixed=s.fixed
    x=arr(s.l.xyz);q=arr(s.q);k=arr(s.l.k)
    grid=tuple(map(arr,s.l.grid))
    if mode=='base':
        s.short=np.empty((s.n,8),'f')
        localization(s)
    eta=operator.eta(k)
    multiplier=eta*arr(s.window)
    val=multiplier*q
    if mode=='adjoint':
        co=multiplier*(q*arr(s.a[:,:8]))
        mx.eval(co)
        if not s.direct:bar=np.empty_like(s.window)
    elif mode=='tangent':
        localization(s)
        v=arr(s.dy[:,:3]);d=arr(s.dy[:,3:])
        tangent=eta*arr(s.dwindow)-multiplier*(mx.array(operator.RADII)/6.)*d
        co=multiplier*arr(s.bu)+q*tangent
        mx.eval(v,co,tangent)
    mx.eval(x,eta,multiplier,val,grid)
    for b in spans(s.n,s.width):
        def apply(op,y,z):
            return compact.run(op,x,y,z,grid,fixed,b.start,b.stop-b.start)
        if mode=='base':
            f=apply('act',val,x)
            s.short[b],s.t[b,:8]=read(f,multiplier[b]*f)
        elif mode=='adjoint':
            f=apply('act',co,x)
            s.other[b,:8]=fp(f*multiplier[b])
            if not s.direct:
                s.g[b,:3]+=.5*fp(apply('pull',val,co))
                factor=-mx.array(operator.RADII)/6.
                grad=.5*q[b]*(arr(s.a[b,:8])*arr(s.short[b])+f)
                dk,dl=read(mx.sum(factor*grad*multiplier[b],axis=1),mx.sum(grad*eta[b],axis=1,keepdims=True))
                s.g[b,3]+=dk
                bar[b]=dl
        else:
            z=multiplier[b]*(apply('push',val,v)+apply('act',co,x))
            s.dt[b,:8]=fp(z+tangent[b]*arr(s.short[b]))
    if mode=='adjoint' and not s.direct:localization(s,bar)

def descriptors(d):
    return d[:,:37],mx.concatenate([d[:,37:49].reshape(-1,3,4),d[:,49:].reshape(-1,3,5)],axis=2)
def cat(h,r):
    return mx.concatenate([h,r[:,:,:4].reshape(-1,12),r[:,:,4:].reshape(-1,15)],axis=1)
@lru_cache(None)
def statefn(name):
    @mx.compile
    def primal(w,d,t,q):
        s,v=descriptors(d)
        a,h,b=operator.dual(w,s,v,t,q[:,0],name)
        return a,cat(h,b)
    @mx.compile
    def direct(w,d,basis,q):
        s,v=descriptors(d)
        return network.direct(w,s,v,basis,q[:,0])
    @mx.compile
    def hessian(w,d,t,q,dd,a):
        s,v=descriptors(d)
        ds,dv=descriptors(dd)
        return mx.grad(lambda theta:operator.tangent_loss(theta,s,v,ds,dv,a,.5*t*q,name))(w)
    @mx.compile
    def polar(w,d,basis,q,a,bf):
        s,v=descriptors(d)
        def fn(w):
            z,f=network.direct(w,s,v,basis,q[:,0])
            return inner(z,a)+inner(f,bf)
        return mx.grad(fn)(w)
    return primal,direct,hessian,polar

@lru_cache(None)
def level_ops(fixed):
    @mx.compile
    def base(y,p,z,h,d,idx,c,q):
        return schur.operate(y,z,d,idx,c,q,fixed,True,(p,h))
    @mx.compile
    def adj(y,p,z,h,d,idx,c,q,a,s,v):
        def fn(r,t,w):
            j,b,k=schur.operate(r,z,d,idx,w,q,fixed,True,(t,h))
            return inner(j,s)+inner(b,v)+inner(k,.5*q*a)
        g,gp,gc=mx.grad(fn,(0,1,2))(y,p,c)
        other=schur.operate(y,z,d,idx,c,q*a,fixed,False,(p,h))
        return g,gp,gc,other
    @mx.compile
    def action(y,p,z,h,d,idx,c,q,a):
        return schur.operate(y,z,d,idx,c,q*a,fixed,False,(p,h))
    @mx.compile
    def tangent(y,p,z,h,d,idx,c,q,dy,dp,dc,dq):
        fn=lambda r,t,w,u:schur.operate(r,z,d,idx,w,u,fixed,True,(t,h))
        return mx.jvp(fn,[y,p,c,q],[dy,dp,dc,dq])[1]
    return base,adj,tangent,action

def add_fields(d,b,j,v,weight):
    d[b,27:37]+=(.1*weight)*j
    d[b,49:]+=(.1*weight)*v.reshape(len(j),15)
def subdomains(s,mode):
    f=level_ops(s.fixed)
    for t in s.l.levels[1:]:
        factor=t.scale
        ix0=18 if t.label=='leaf' else 13
        m=slice(ix0,ix0+5)
        anchor=np.zeros((s.n,3),'f') if mode=='adjoint' and not s.direct else None
        # A local inverse is shared by a full partition cell, even at narrow row widths.
        for b in ranges(s.n,t.block,t.shift,1024 if s.fixed else min(2048,s.width)):
            n=b.stop-b.start
            k=s.l.near[b]
            data,pa=schur.pack(t,n,k,b.start,True)
            same=((np.arange(b.start,b.stop)[:,None]+t.shift)//t.block)==((k+t.shift)//t.block)
            ids=red.index(np.where(same,k-b.start,0),n)
            params=(arr(s.y[b]),arr(s.l.xyz[pa]),arr(s.l.z[b]),arr(s.l.z[pa]),(data,arr(same)),ids,arr(s.cut[b]),arr(s.q[b]))
            if mode=='base':
                j,v,a=read(*f[0](*params))
                add_fields(s.d,b,j,v,factor);s.t[b,m]+=factor*a
            elif mode=='adjoint':
                a=arr(s.a[b,m])
                if s.direct:z=fp(f[3](*params,a))
                else:
                    g,p,c,z=read(*f[1](*params,a,.1*arr(s.h[b,27:37]),.1*arr(s.h[b,49:].reshape(-1,3,5))))
                    s.g[b]+=factor*g;s.gc[b]+=factor*c
                    scatter(anchor,pa,factor*p)
                s.other[b,m]+=factor*z
            else:
                j,v,u=read(*f[2](*params,arr(s.dy[b]),arr(s.dy[pa,:3]),arr(s.dcut[b]),arr(s.bu[b])))
                add_fields(s.dd,b,j,v,factor);s.dt[b,m]+=factor*u
        if anchor is not None:s.g[:,:3]+=anchor
