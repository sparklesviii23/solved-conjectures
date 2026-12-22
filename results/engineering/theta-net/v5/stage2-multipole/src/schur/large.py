# (c) 2026 Vlad-Andrei Pomirleanu
"""Large-order compiled local batches and exact global reductions.

Local vector prediction needs only the inclusive four-hop neighborhood
of each output tile. Global operators store the hidden rows on the host
and apply both the moment adjoint and the neighborhood adjoint.
"""
from functools import lru_cache
import numpy as np
from .models import *
from .runtime import lib,ptr,fp,ix,output
from .factor import morton
from .stream import ends,sub,cast,weights_final,add,wait,layer,dot,plus,shared,chunks
from . import guards

def round_rows(m,unit=512):return ((m+unit-1)//unit)*unit

def domains(near,order,span,layers,limit):
    # Prefixes of 'ids' contain exactly the dependencies at each depth.
    lookup=np.full(len(order),-1,'i')
    def cover(r):
        ids=r
        lookup[ids]=np.arange(len(ids))
        counts=[len(ids)]
        for l in range(layers):
            z=near[ids[counts[-2] if l else 0:]].reshape(-1)
            new=np.unique(z[lookup[z]<0])
            if len(new):
                lookup[new]=np.arange(len(ids),len(ids)+len(new))
                ids=np.r_[ids,new]
            counts.append(len(ids))
            if len(ids)>limit:break
        if len(ids)>limit:
            lookup[ids]=-1
            ensure(len(r)>1,'Single neighborhood too large')
            middle=len(r)//2
            yield from cover(r[:middle])
            yield from cover(r[middle:])
            return
        edges=lookup[near[ids[:counts[-2]]]]
        lookup[ids]=-1
        ensure(edges.min()>=0,'Incomplete dependency set')
        yield ids,edges,counts
    for sl in chunks(len(order),span):yield from cover(order[sl])

def padded(values,n):
    if len(values)==n:return values
    return np.pad(values,[(0,n-len(values))]+[(0,0)]*(values.ndim-1))

@lru_cache(None)
def update_vectors(l):
    s=str(l)
    def forward(w,state,neighbors,r,u):
        h,v=state;m=len(r)
        return vector_layer(w,s,h[:m],v[:m],message(w,s,h)[neighbors],v[neighbors],radial(r),u)
    def f(w,h,i,r,u,d):return dot(forward(w,h,i,r,u),d)
    return mx.compile(forward),mx.compile(mx.grad(f,argnums=(0,1)))

def spatial(v,w,precision='fp32',gold=None,span=None):
    ensure(v.name==VECTOR and v.task=='N2','Vector pass')
    dt=PRECISION[precision];b=v.batch;n=len(b)
    size=span or (3072 if gold is None else 1536)
    size=min(size,n)
    first,_,predict,objective,reverse=ends(VECTOR,v.task)
    ws=cast(w,dt);start={'single':ws['single']};top=weights_final(ws)
    output_rows=np.empty((n,4),'f') if gold is None else None
    target=None if gold is None else fp(gold)
    cost=0.;grad={}
    for ids,index,counts in domains(b.near,morton(b.obs.x),size,LAYERS,6144):
        widths=[round_rows(m) for m in counts]
        x=mx.array(padded(b.f[ids],widths[-1])).astype(dt)
        state=first(start,x);wait(state)
        keep=[];args=[]
        for l in range(LAYERS):
            count=counts[-2-l];rows=widths[-2-l];at=ids[:count]
            args.append((mx.array(padded(index[:count],rows)),
                         mx.array(padded(b.radius[at],rows)).astype(dt),
                         mx.array(padded(b.unit[at],rows)).astype(dt)))
            if gold is not None:keep.append(state)
            state=update_vectors(l)[0](sub(ws,l),state,*args[l]);wait(state)
        centers=ids[:counts[0]]
        state=tuple(t[:len(centers)] for t in state)
        dummy=mx.zeros((),dtype=dt)
        if gold is None:
            output_rows[centers]=output(predict(top,state,dummy))
            continue
        val,(dg,dy)=objective(top,state,dummy,mx.array(target[centers]),mx.array(len(centers)/n,dtype=mx.float32))
        add(grad,dg);cost+=val;wait(cost,grad,dy)
        if len(centers)<widths[0]:
            dy=tuple(mx.pad(a,[(0,widths[0]-len(centers))]+[(0,0)]*(a.ndim-1)) for a in dy)
        for l in range(LAYERS-1,-1,-1):
            dg,dy=update_vectors(l)[1](sub(ws,l),keep.pop(),*args[l],dy)
            add(grad,dg);wait(dy,grad)
        add(grad,reverse(start,x,dy));wait(grad)
    if gold is None:return mx.array(output_rows)
    ensure(set(grad)==set(w),'Complete vector gradient')
    return cost,grad

@lru_cache(None)
def products(name,l,n):
    pre,mom,update,_,_=layer(name,l,n)
    def summarize(w,h,ph):return mom(w,pre(w,(h,)),ph)
    def apply(w,h,rows,near,acc,r,ph):
        if name==ATTN:
            q,k,t=pre(w,(rows,))
            own=(q[:len(h)],);read=k[near],t[near]
        else:
            own=();read=(rows[near],)
        return update(w,(h,),own,read,acc,r,mx.zeros((),dtype=h.dtype),ph)[0]
    def local_adjoint(w,h,rows,near,acc,r,ph,dy):
        return dot((apply(w,h,rows,near,acc,r,ph),),(dy,))
    def summary_adjoint(w,h,ph,dy):
        return dot(summarize(w,h,ph),dy)
    return (mx.compile(summarize),mx.compile(apply),mx.compile(mx.grad(local_adjoint,argnums=(0,1,2,4))),
            mx.compile(mx.grad(summary_adjoint,argnums=(0,1))))

def whole(v,w,precision='fp32',gold=None,span=4096):
    name=v.name
    ensure(name in (ATTN,FNO) and v.task=='N2','Moment pass')
    dt=PRECISION[precision];b=v.batch;n=len(b)
    first,_,predict,objective,reverse=ends(name,v.task)
    ws=cast(w,dt);start={'single':ws['single']};top=weights_final(ws)
    steps=SPECTRAL if name==FNO else LAYERS
    slabs=list(chunks(n,span))
    width=64 if name==FNO else A
    guards.reserve(n*width*4*(steps+2 if gold is not None else 2))
    state=np.empty((n,width),'f')
    for sl in slabs:state[sl]=output(first(start,v.fields[0][sl].astype(dt))[0])
    def groups(h):
        for ids,edges,counts in domains(b.near,morton(b.obs.x),span,1,32768):
            r=ids[:counts[0]]
            ph=()
            if name==FNO:
                from .stream import phases
                ph=phases(v.fields[4][mx.array(r)],v.fields[5],mx.zeros((),dtype=dt))
            yield (r,ids,(mx.array(h[r]).astype(dt),mx.array(padded(h[ids],round_rows(len(ids),2048))).astype(dt),
                          mx.array(edges)),mx.array(b.radius[r]).astype(dt),ph)
    stages=[]
    for l in range(steps):
        group=sub(ws,l)
        summary,apply,*_=products(name,l,n)
        acc=()
        for sl in slabs:
            partial=summary(group,mx.array(state[sl]).astype(dt),shared(v,sl,dt))
            acc=plus(acc,partial) if acc else partial;wait(acc)
        next_rows=np.empty_like(state)
        for center,_,inputs,r,phase in groups(state):
            next_rows[center]=output(apply(group,*inputs,acc,r,phase))
        if gold is not None:stages.append((state,acc))
        state=next_rows
    if gold is None:
        out=np.empty((n,4),'f')
        for sl in slabs:
            out[sl]=output(predict(top,(mx.array(state[sl]).astype(dt),),v.fields[3][sl].astype(dt)))
        return mx.array(out)
    grad={};cost=0.
    dy=np.empty_like(state)
    for sl in slabs:
        val,(dw,dh)=objective(top,(mx.array(state[sl]).astype(dt),),v.fields[3][sl].astype(dt),
                             gold[sl],mx.array(len(state[sl])/n,dtype=mx.float32))
        add(grad,dw);cost+=val;dy[sl]=output(dh[0]);wait(grad,cost)
    del next_rows,state
    for l in range(steps-1,-1,-1):
        state,acc=stages.pop();group=sub(ws,l)
        local,reduce=products(name,l,n)[2:]
        dh=np.zeros_like(dy);ds=()
        for center,idx,inputs,r,phase in groups(state):
            dw,di,dj,dacc=local(group,*inputs,acc,r,phase,mx.array(dy[center]).astype(dt))
            add(grad,dw);ds=plus(ds,dacc) if ds else dacc;wait(grad,ds,di,dj)
            dh[center]+=output(di)
            dh[idx]+=output(dj[:len(idx)])
        for sl in slabs:
            dw,delta=reduce(group,mx.array(state[sl]).astype(dt),shared(v,sl,dt),ds)
            add(grad,dw);dh[sl]+=output(delta);wait(grad)
        dy=dh
    for sl in slabs:
        add(grad,reverse(start,v.fields[0][sl].astype(dt),(mx.array(dy[sl]).astype(dt),)));wait(grad)
    ensure(set(grad)==set(w),'Complete moment gradient')
    return cost,grad
