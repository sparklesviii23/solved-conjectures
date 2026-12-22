# (c) 2026 Vlad-Andrei Pomirleanu
"""Whole-graph inference and full gradients using compiled row batches.

Fourier coefficients and linear attention statistics have one reduction
over all rows. Their adjoints have the same global scope. Neighbor gathers
are transposed with an indexed addition, including cross-batch edges.
"""
from functools import lru_cache
import numpy as np
from .models import *
from .runtime import lib,ptr,fp,ix,output
from .dense import chunks
from . import guards

def dot(a,b):
    return sum(mx.sum(x.astype(mx.float32)*y.astype(mx.float32)) for x,y in zip(a,b))
def plus(a,b):return tuple(x+y for x,y in zip(a,b))
def add(grad,values):
    for k,t in values.items():grad[k]=grad.get(k,0)+t.astype(mx.float32)
def piece(state,sl):return tuple(x[sl] for x in state)
def merge(items):
    result=[]
    for j in range(len(items[0])):
        a=mx.concatenate([y[j] for y in items],axis=0)
        mx.eval(a);result.append(a)
    items.clear()
    return tuple(result)
def wait(*x):mx.eval(*x)
def sub(w,key):return {k:t for k,t in w.items() if k.startswith(str(key))}
def cast(w,dt):return {k:v.astype(dt) for k,v in w.items()}

@lru_cache(None)
def layer(name,l,n):
    s=str(l)
    def prepare(w,state):
        h=state[0]
        if name==FNO:return (h,)
        if name==ATTN:return qkv(w,s,h)
        return message(w,s,h),state[1]
    def moments(w,pre,phase):
        if name==ATTN:
            m,z=statistics(pre[1],pre[2])
            return m.astype(mx.float32)/n,z.astype(mx.float32)/n
        x=pre[0]@w[s+'embed']
        c,d=phase
        a,b=spectral_coeff(w,s,c.T@x,-d.T@x)
        return a.astype(mx.float32)/math.sqrt(n),b.astype(mx.float32)/math.sqrt(n)
    def update(w,state,owned,read,summary,r,unit,phase):
        h=state[0]
        if name==FNO:
            c,d=phase
            u,v=summary
            field=(c@u.astype(c.dtype)-d@v.astype(c.dtype))*(1./math.sqrt(1728.))
            pool=mx.sum(mx.softmax(-r*.36,axis=-1)[:,:,None]*read[0],axis=1)
            y=h+.57*mx.tanh(field@w[s+'lift']+pool@w[s+'local']+h@w[s+'mix'])
            return (y,)
        if name==ATTN:
            q=owned[0];k,v=read
            t=features(q).swapaxes(0,1).astype(mx.float32)
            m,z=summary
            p=(t@m).swapaxes(0,1)/(mx.sum(t*z[:,None,:],axis=-1).T[:,:,None]+.0001/n)
            logits=mx.sum(q[:,None]*k,axis=-1)/math.sqrt(A//GROUPS)-.22*r[:,:,None]
            a=mx.sum(mx.softmax(logits,axis=1)[:,:,:,None]*v,axis=1)
            mix=mx.concatenate((p.astype(a.dtype),a),axis=2).reshape(len(h),2*A)
            y=h+mix@w[s+'fusion']
            return (y+gate(norm(y)@w[s+'up'])@w[s+'down'],)
        return vector_layer(w,s,h,state[1],read[0],read[1],radial(r),unit)
    def local_adjoint(w,state,owned,read,summary,r,unit,phase,dy):
        return dot(update(w,state,owned,read,summary,r,unit,phase),dy)
    def global_adjoint(w,state,pregrad,dm,phase):
        data=prepare(w,state)
        value=dot(data,pregrad)
        if name!=VECTOR:value=value+dot(moments(w,data,phase),dm)
        return value
    return (mx.compile(prepare),mx.compile(moments),mx.compile(update),
            mx.compile(mx.grad(local_adjoint,argnums=(0,1,2,3,4))),
            mx.compile(mx.grad(global_adjoint,argnums=(0,1))))

@lru_cache(None)
def ends(name,task):
    def begin(w,f):
        h=f@w['single']
        if name==FNO:h=mx.tanh(h)
        if name==VECTOR:return h,mx.zeros((len(f),3,D),dtype=f.dtype)
        return (h,)
    def reverse(w,f,dh):return dot(begin(w,f),dh)
    def last(w,state):
        h=state[0]
        h=finish(w,h if name==FNO else h@w['return'])
        if name==VECTOR:return h,(state[1]@w['vreturn'])*(1.+h[:,None,:])
        return (h,)
    def project_rows(w,state,direction):
        y=last(w,state)
        return point_readout(w,y[0],y[1] if name==VECTOR else direction,name,task).astype(mx.float32)
    def objective(w,state,direction,gold,scale):
        return scale*loss(task,project_rows(w,state,direction),gold)
    return (mx.compile(begin),mx.compile(last),mx.compile(project_rows),
            mx.compile(mx.value_and_grad(objective,argnums=(0,1))),mx.compile(mx.grad(reverse,argnums=0)))

@mx.compile
def phases(x,freq,t):
    b=x@freq
    return mx.cos(b).astype(t.dtype),mx.sin(b).astype(t.dtype)
def weights_final(w):return {k:t for k,t in w.items() if k!='single' and not k[0].isdigit()}
def shared(v,sl,dt):
    if v.name!=FNO:return ()
    return phases(v.fields[4][sl],v.fields[5],mx.zeros((),dtype=dt))
def args(v,sl,dt,pre):
    near=v.fields[1][sl]
    r=v.fields[2][sl].astype(dt)
    unit=v.fields[3][sl].astype(dt) if v.name==VECTOR else mx.zeros((),dtype=dt)
    obj=(pre[0][sl],) if v.name==ATTN else ()
    sources=pre[1:] if v.name==ATTN else pre
    return obj,tuple(x[near] for x in sources),r,unit,shared(v,sl,dt)

def assemble(v,weights,l,state,slabs,dt):
    project_part,stats,*_=layer(v.name,l,len(v))
    pre=project_part(weights,state);wait(pre)
    acc=()
    if v.name!=VECTOR:
        for sl in slabs:
            partial=stats(weights,piece(pre,sl),shared(v,sl,dt))
            acc=plus(acc,partial) if acc else partial
            wait(acc)
    return pre,acc
def one_layer(v,w,l,state,slabs,dt):
    pre,acc=assemble(v,w,l,state,slabs,dt)
    step=layer(v.name,l,len(v))[2]
    parts=[]
    for sl in slabs:
        own,read,r,unit,phase=args(v,sl,dt,pre)
        a=step(w,piece(state,sl),own,read,acc,r,unit,phase)
        wait(a);parts.append(a)
    del pre
    return merge(parts)

def backward_layer(v,w,l,state,slabs,dt,dy,grad):
    pre,acc=assemble(v,w,l,state,slabs,dt)
    local,global_=layer(v.name,l,len(v))[3:]
    ds=[];own_d=[];mom=()
    buffers=[np.zeros(x.shape,'f') for x in (pre[1:] if v.name==ATTN else pre)]
    for sl,t in zip(slabs,dy):
        own,read,r,unit,phase=args(v,sl,dt,pre)
        dw,dh,dq,dread,dacc=local(w,piece(state,sl),own,read,acc,r,unit,phase,t)
        add(grad,dw)
        ds.append(dh);own_d.append(dq)
        mom=plus(mom,dacc) if mom else dacc
        wait(grad,dh,dread,dq,mom)
        idx=v.batch.near[sl]
        for x,y in zip(buffers,dread):
            raw=output(y)
            ensure(lib().accumulate_edges(len(v),math.prod(x.shape[1:]),idx.size,ptr(idx),ptr(raw),ptr(x))==0,'Neighbor adjoint')
    del pre,acc
    dy.clear();out=[]
    for sl,own,t in zip(slabs,own_d,ds):
        derivatives=tuple(own)+tuple(mx.array(z[sl]).astype(dt) for z in buffers)
        dw,extra=global_(w,piece(state,sl),derivatives,mom,shared(v,sl,dt))
        add(grad,dw);out.append(plus(t,extra));wait(grad,out[-1])
    return out

@lru_cache(None)
def pair_end(name,task):
    from .execute import cast_query
    last=ends(name,task)[1]
    def objective(top,state,q,gold):
        z=last(top,state)
        p=project(name,task,top,z[0],z[1] if name==VECTOR else None,None,cast_query(q,z[0].dtype))
        return loss(task,p,gold)
    return mx.compile(mx.value_and_grad(objective,argnums=(0,1)))

def run(v,w,precision='fp32',gold=None,encode_only=False,span=None,questions=()):
    task=v.task;name=v.name;dt=PRECISION[precision]
    size=span or {FNO:4096,ATTN:8192,VECTOR:2048}[name]
    slabs=list(chunks(len(v),size))
    ws=cast(w,dt)
    top=weights_final(ws);start={'single':ws['single']}
    first,last,project_rows,objective,reverse=ends(name,task)
    state=first(start,v.fields[0].astype(dt));wait(state)
    levels=SPECTRAL if name==FNO else LAYERS
    saved=[]
    for l in range(levels):
        if gold is not None:saved.append(state)
        state=one_layer(v,sub(ws,l),l,state,slabs,dt)
    parts=[];grad={};cost=0
    pair=gold is not None and pair_task(task)
    if pair:
        cost,(dg,dh)=pair_end(name,task)(top,state,questions,gold)
        add(grad,dg);wait(cost,grad,dh)
        parts=[piece(dh,s) for s in slabs]
        del dh
    for sl in (() if pair else slabs):
        q=piece(state,sl);unit=v.fields[3][sl].astype(dt)
        if encode_only:
            out=last(top,q);wait(out);parts.append(out)
        elif gold is None:
            out=project_rows(top,q,unit);wait(out);parts.append((out,))
        else:
            val,(dw,dy)=objective(top,q,unit,gold[sl],mx.array(len(unit)/len(v),dtype=mx.float32))
            cost=cost+val;add(grad,dw)
            wait(cost,dy,grad);parts.append(dy)
    del state
    if gold is None:
        z=merge(parts)
        if not encode_only:return z[0]
        return (z[0],None) if len(z)==1 else z
    for l in range(levels-1,-1,-1):
        parts=backward_layer(v,sub(ws,l),l,saved.pop(),slabs,dt,parts,grad)
    for sl,t in zip(slabs,parts):
        add(grad,reverse(start,v.fields[0][sl].astype(dt),t))
        wait(grad)
    ensure(set(grad)==set(w),'Complete whole-graph gradient')
    return cost,grad

def standard(v,w,precision,gold=None,encode_only=False,span=2048):
    from .execute import kernel
    grad={};cost=0.;pieces=[]
    for sl in chunks(len(v),span):
        fields=tuple(x[sl] if x is not None else None for x in v.fields)
        if gold is not None:
            val,g=kernel(v.name,v.task,precision,'gradient')(w,fields,(),gold[sl])
            scale=len(fields[0])/len(v)
            cost=cost+val*scale;add(grad,{k:x*scale for k,x in g.items()});wait(grad,cost)
        else:
            if encode_only:p=kernel(v.name,v.task,precision,'encode')(w,fields)[0]
            else:p=kernel(v.name,v.task,precision,'forward')(w,fields,())
            wait(p);pieces.append(p)
    if gold is not None:return cost,grad
    y=mx.concatenate(pieces,axis=0);wait(y)
    return (y,None) if encode_only else y
