# (c) 2026 Vlad-Andrei Pomirleanu
"""Two-pass global contraction and its transpose, including moving pivots."""
from functools import lru_cache
import numpy as np
import mlx.core as mx
from . import schur
from .windows import arr,read,scatter,spans,add_fields,inner
from schur.runtime import fp
from seal import ensure

def panel(x,p,ids,z,pids,pz):
    return schur.kernel(x[None],p[None],ids[None],pids[None],z[None],pz[None])[0]
def gather(x,p,info,q,fixed):
    ids,z,pids,pz=info
    u=panel(x,p,ids,z,pids,pz)
    if q.shape[1]==1:
        a=mx.concatenate([schur.moments(x[None])[0],q],axis=1)
        v=mx.broadcast_to(a[None],(5,len(x),6))
    else:v=q.T[:,:,None]
    if fixed:
        return mx.sum(mx.round((u[:,:,:,None]*v[:,:,None,:])*1073741824.).astype(mx.int64),axis=1)
    return u.swapaxes(1,2)@v
def real_gather(x,p,info,q):
    return gather(x,p,info,q,False)
def core(x,p,info,xn,meta,mask):
    ids,z,pids,pz=info
    idx,zn,w0=meta
    k=panel(x,p,ids,z,pids,pz)
    w=schur.inverse(panel(p,p,pids,pz,pids,pz),w0)
    v=k@w
    t=panel(xn.reshape(-1,3),p,idx.reshape(-1),zn.reshape(-1),pids,pz)
    t=t.reshape(5,len(x),16,-1)
    diag=mx.sum(v*k,axis=2).T
    overlap=mx.sum(v[:,:,None,:]*t,axis=3).transpose(1,2,0)*mask[:,:,None]
    return v,diag,overlap
def primal(x,p,m,c,q,xn,info,meta):
    v,diag,overlap=core(x,p,info,xn,meta,c)
    field=(v@(m[:,:,:5]/(1.+m[:,:,:1]))).transpose(1,0,2)
    s,b=schur.relative_fields(x,field)
    values=(v@m[:,:,5:])[:,:,0].T-diag*q
    return s,b,values,overlap
def subtract(z,e,q,qn):
    return z-.5*mx.sum(e*qn,axis=1),-.5*e*q[:,None,:]
@lru_cache(None)
def kernels(fixed):
    @mx.compile
    def up(x,p,info,q):return gather(x,p,info,q,fixed)
    @mx.compile
    def upd(x,p,info,q,dx,dp,dq):
        return mx.jvp(lambda r,t,a:real_gather(r,t,info,a),[x,p,q],[dx,dp,dq])[1][0]
    @mx.compile
    def pull(x,p,info,q,dm):
        return mx.grad(lambda r,t:inner(real_gather(r,t,info,q),dm),(0,1))(x,p)
    @mx.compile
    def fwd(x,p,m,c,q,xn,info,meta,qn):
        a,b,v,e=primal(x,p,m,c,q,xn,info,meta)
        z,h=subtract(v,e,q,qn)
        return a,b,z,h
    @mx.compile
    def jvp(x,p,m,c,q,xn,info,meta,qn,dx,dp,dm,dc,dq,dn,dqn):
        def fn(x,p,m,c,q,xn,qn):
            a,b,v,e=primal(x,p,m,c,q,xn,info,meta)
            z,h=subtract(v,e,q,qn)
            return a,b,z,h
        return mx.jvp(fn,[x,p,m,c,q,xn,qn],[dx,dp,dm,dc,dq,dn,dqn])[1]
    def act(v,diag,e,b,t,u):
        z,h=subtract((v@b)[:,:,0].T-diag*t,e,t,u)
        return z,h
    @mx.compile
    def action(x,p,c,xn,info,meta,b,t,u):
        v,diag,e=core(x,p,info,xn,meta,c)
        return act(v,diag,e,b,t,u)
    @mx.compile
    def down(x,p,m,c,q,xn,info,meta,qn,b,t,u,sbar,vbar):
        def scalar(x,p,m,c,xn):
            v,diag,e=core(x,p,info,xn,meta,c)
            field=(v@(m[:,:,:5]/(1.+m[:,:,:1]))).transpose(1,0,2)
            a,r=schur.relative_fields(x,field)
            z=(v@m[:,:,5:])[:,:,0].T-diag*q
            cost=inner(a,sbar)+inner(r,vbar)+.5*inner(z,t)
            cost=cost-.25*inner(e,qn*t[:,None,:]+u*q[:,None,:])
            return (cost,*act(v,diag,e,b,t,u))
        (_,z,h),grads=mx.value_and_grad(scalar,(0,1,2,3,4))(x,p,m,c,xn)
        return (*grads,z,h)
    return up,upd,pull,fwd,jvp,down,action

def total(a,fixed):
    if fixed:
        ensure(max(abs(a.min()),abs(a.max()))<2**62,'Global grid range')
        return arr((a.astype('d')/1073741824.).astype('f'))
    return arr(a.astype('f'))
def global_pass(s,mode):
    g=s.l.levels[0]
    pid=g.pivot[0];p=arr(s.l.xyz[pid]);dp=arr(s.dy[pid,:3]) if mode=='tangent' else None
    wp=arr(g.iw[0].astype('f'))
    c0=arr(pid);c1=arr(s.l.z[pid])
    up,upd,pull,fwd,jvp,down,action=kernels(s.fixed)
    def batch(b):
        return arr(s.l.xyz[b]),(mx.arange(b.start,b.stop,dtype=mx.int32),arr(s.l.z[b]),c0,c1),arr(s.q[b])
    if mode=='adjoint':
        aa=s.a[:,8:13]
        if s.name=='TwoLevelNoMeso-v3-16':aa=aa+s.a[:,13:18]
        t=aa*s.q
    size=(5,len(pid),1 if mode=='adjoint' else 6)
    sums=np.zeros(size,'int64' if s.fixed and mode!='tangent' else 'd')
    for b in spans(s.n,s.width):
        x,info,q=batch(b)
        if mode=='tangent':
            a=upd(x,p,info,q,arr(s.dy[b,:3]),dp,arr(s.bu[b]))
        else:
            a=up(x,p,info,q if mode=='base' else arr(t[b]))
        sums+=np.asarray(a)
    if mode=='base':s.m=total(sums,s.fixed)
    elif mode=='adjoint':source=total(sums,s.fixed)
    else:dm=total(sums,False)
    extra=np.zeros((s.n,5),'f')
    grad=mode=='adjoint' and not s.direct
    if grad:
        gx=np.zeros((s.n,3),'f');gp=np.zeros((len(pid),3),'d');gm=np.zeros(s.m.shape,'d')
    # The moving-pivot pullback has a fixed order separate from tile scheduling.
    for b in spans(s.n,min(2048,1024 if s.fixed else s.width)):
        j=s.l.near[b]
        x,info,q=batch(b)
        xn=arr(s.l.xyz[j]);qn=arr(s.q[j]);c=arr(s.cut[b])
        meta=(arr(j),arr(s.l.z[j]),wp)
        args=(x,p,s.m,c,q,xn,info,meta,qn)
        if mode=='base':
            h,v,z,e=read(*fwd(*args))
            s.t[b,8:13]=z;add_fields(s.d,b,h,v,1.)
        elif mode=='adjoint':
            tb=arr(t[b]);tn=arr(t[j])
            if s.direct:z,e=read(*action(x,p,c,xn,info,meta,source,tb,tn))
            else:
                r,a,h,gc,gn,z,e=read(*down(*args,source,tb,tn,.1*arr(s.h[b,27:37]),.1*arr(s.h[b,49:].reshape(-1,3,5))))
                s.g[b,:3]+=r;scatter(gx,j,gn)
                s.gc[b]+=gc;gp+=a;gm+=h
            s.other[b,8:13]=z
        else:
            h,v,z,e=read(*jvp(*args,arr(s.dy[b,:3]),dp,dm,arr(s.dcut[b]),arr(s.bu[b]),arr(s.dy[j,:3]),arr(s.bu[j])))
            s.dt[b,8:13]=z;add_fields(s.dd,b,h,v,1.)
        scatter(extra,j,e)
    if grad:
        s.g[:,:3]+=gx
        gmx=arr(gm.astype('f'))
        for b in spans(s.n,1024 if s.fixed else s.width):
            x,info,q=batch(b)
            r,a=read(*pull(x,p,info,q,gmx))
            s.g[b,:3]+=r;gp+=a
        s.g[pid,:3]+=gp.astype('f')
    if mode=='adjoint':s.other[:,8:13]+=extra
    else:
        dst=s.t if mode=='base' else s.dt
        dst[:,8:13]+=extra
        if s.name=='TwoLevelNoMeso-v3-16':dst[:,13:18]=dst[:,8:13]
