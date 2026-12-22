# (c) 2026 Vlad-Andrei Pomirleanu
"""Two row passes and their transpose with compact, host-resident layer boundaries."""
from functools import lru_cache
import math
import numpy as np
import mlx.core as mx
from schur.models import loss
from schur.runtime import fp,ix,lib,ptr
from schur import guards
from seal import ensure
from .geometry import DET,BF,GLOBAL,B
from .weights import walsh,block,head
from .operator import (tile,polar,moments,project_neighbors,grid_terms,lift,downward,read,GRID,dual)
LOSS_SCALE=2.**14
def windows(n,width):
    ensure(width%B==0 and 64<=width<=4096 and n%B==0,'Tile size')
    for a in range(0,n,width):yield a,min(n,a+width)
def state(n):
    return np.empty((n,64),'f'),np.empty((n,3,8),'f')
def get(s,a,b):return tuple(mx.array(x[a:b]) for x in s)
def put(s,a,b,values):
    mx.eval(values)
    for x,v in zip(s,values):x[a:b]=np.asarray(v)
def keygrad(w,j):
    return {str(j)+'_'+k:v for k,v in w.items()}
def inner(x,y):return mx.sum(x*y)
def pair(a,b):return inner(a[0],b[0])+inner(a[1],b[1])
def directed(f,*keys):
    return mx.grad(f,argnums=list(keys))
@lru_cache(None)
def jets(name):
    fixed=name==DET;local=name!=GLOBAL;bf=name==BF
    def initial(f,w):return (f@mx.array(walsh()))@w
    def up(w,q,x,ug):
        a,b=polar(w,*q)
        s=moments(x,a,b)
        edges=project_neighbors(w,*q)
        if fixed:
            bound=mx.max(mx.abs(s))*mx.max(mx.abs(ug))
            return edges,grid_terms(ug,s),bound
        return edges,lift(ug,s),mx.array(0.)
    def down(w,q,t,e,m,g,z):
        return downward(w,*q,t,e,m,None,z,local,bf)
    def final(w,q,frame):return read(w,*q,frame)
    def adj_head(w,q,frame,dy):
        return inner(final(w,q,frame),dy)
    def adj_down(w,q,t,e,m,g,z,dq):
        return pair(down(w,q,t,e,m,g,z),dq)
    def adj_up(w,q,x,ug,dm,de):
        a,b=polar(w,*q)
        s=moments(x,a,b)
        return inner(lift(ug,s),dm)+inner(project_neighbors(w,*q),de)
    def adj_input(w,f,dh):return inner(initial(f,w),dh)
    reverse=directed(adj_down,0,1,3,4)
    back=directed(adj_up,0,1)
    last=directed(adj_head,0,1)
    first=mx.grad(adj_input)
    if not fixed:return tuple(map(mx.compile,(initial,up,down,final,last,reverse,back,first)))
    # Map derivatives over complete leaves. Only integer partials cross leaf boundaries.
    def split(x):return x.reshape((-1,B)+x.shape[1:])
    def groups(q):return tuple(map(split,q))
    def flat(x):return x.reshape((-1,)+x.shape[2:])
    def rows(q):return tuple(map(flat,q))
    def total(x):
        # Bound each component by the sum of absolute values over all contributing leaves.
        magnitude=mx.max(mx.sum(mx.abs(x),axis=0))
        return mx.sum(mx.round(x*GRID).astype(mx.int64),axis=0),magnitude
    def totals(w):return {k:total(x) for k,x in w.items()}
    def rev_leaf(w,q,t,e,m,g,z,dq):
        def one(state,x,u,l,rad,unit,local_edges,cot):
            return reverse(w,state,(x,u[None],l[None],rad,unit),local_edges,m,g,z,cot)
        x,u,l,r,y=t
        # A final solitary leaf still uses the batched matrix instruction path. The second lane is inactive.
        if len(x)==B:
            twice=lambda t:mx.stack((t,t))
            d2=tuple(mx.stack((t,mx.zeros_like(t))) for t in dq)
            p,tq,de,dm=mx.vmap(one)(tuple(map(twice,q)),twice(x),twice(u[0]),twice(l[0]),twice(r),twice(y),twice(e),d2)
            return totals(p),tuple(t[0] for t in tq),de[0],total(dm)
        p,tq,de,dm=mx.vmap(one)(groups(q),split(x),u,l,split(r),split(y),split(e),groups(dq))
        return totals(p),rows(tq),flat(de),total(dm)
    def back_leaf(w,q,x,u,dm,de):
        def one(state,y,v,edges):return back(w,state,y,v[None],dm,edges)
        p,tq=mx.vmap(one)(groups(q),split(x),u,split(de))
        return totals(p),rows(tq)
    def last_leaf(w,q,frame,dy):
        p,tq=mx.vmap(lambda s,d:last(w,s,frame,d))(groups(q),split(dy))
        return totals(p),rows(tq)
    def first_leaf(w,f,dh):
        return total(mx.vmap(lambda x,d:first(w,x,d))(split(f),split(dh)))
    return tuple(map(mx.compile,(initial,up,down,final,last_leaf,rev_leaf,back_leaf,first_leaf)))
def summarize(layout,w,q,width,up):
    n=layout.rows;fixed=layout.name==DET
    d=40 if 'vsource' in w else 16
    edges=np.empty((n,d),'f')
    ug=layout.ug
    if fixed:
        values=np.zeros((5,ug.shape[-1],8 if d==40 else 5),'int64');upper=0
    else:
        values=np.empty((n//B,5,ug.shape[-1],8 if d==40 else 5),'f')
    for a,b in windows(n,width):
        i,j=a//B,b//B
        p,t,limit=up(w,get(q,a,b),mx.array(layout.xyz[a:b]),mx.array(ug[i:j]))
        mx.eval(p,t,limit)
        edges[a:b]=np.asarray(p)
        if fixed:
            upper+=(math.ceil(float(limit)*GRID)+1)*(b-a)
            ensure(upper<2**63,'Moment grid range')
            values+=np.asarray(t)
        else:values[i:j]=np.asarray(t)
    raw=mx.array(values.astype('f')/GRID) if fixed else mx.sum(mx.array(values),axis=0)
    mx.eval(raw)
    return edges,raw
@mx.compile
def scatter(gram,raw,gg,mg):
    return mx.concatenate([dual(dict(gram=gram),raw,gg),mg],axis=-1)
@mx.compile
def transpose(gram,raw,gg,mg,dz):
    return mx.grad(lambda g,t:inner(scatter(g,t,gg,mg),dz),argnums=[0,1])(gram,raw)
def push(layout,w,width,back):
    initial,up,down,final,*_=jets(layout.name)
    n=layout.rows
    gg,mg,frame=map(mx.array,(layout.gg,layout.mg,layout.frame))
    q=state(n)
    q[1].fill(0)
    for a,b in windows(n,width):
        q[0][a:b]=np.asarray(initial(mx.array(layout.f[a:b]),w['embed']))
    saved=[]
    for j in range(4):
        z=block(w,j)
        edges,raw=summarize(layout,z,q,width,up)
        if back:saved.append((q,raw))
        projected=scatter(z['gram'],raw,gg,mg)
        mx.eval(projected)
        out=state(n)
        for a,b in windows(n,width):
            e=mx.array(edges[layout.near[a:b]])
            y=down(z,get(q,a,b),tile(layout,a,b),e,projected,gg,mg)
            put(out,a,b,y)
        del edges
        q=out
    pred=np.empty((n,4),'f')
    for a,b in windows(n,width):
        pred[a:b]=np.asarray(final(head(w),get(q,a,b),frame))
    return pred,saved,q
class Accumulate:
    def __init__(self,fixed):
        self.fixed=fixed;self.sums={};self.bound=0.
    def add(self,grad):
        bounds=[]
        for k,x in grad.items():
            if self.fixed:
                value,peak=x
                bounds.append(peak)
                ensure(value.dtype==mx.int64,'Grid partial type')
            else:value=x
            self.sums[k]=value if k not in self.sums else self.sums[k]+value
        if bounds:
            peak=mx.max(mx.stack(bounds))
            mx.eval(self.sums,peak)
            self.bound+=float(peak)*GRID+64.
            ensure(self.bound<2.**62,'Gradient grid range')
        else:mx.eval(self.sums)
    def value(self):
        if self.fixed:return {k:x.astype(mx.float32)/GRID for k,x in self.sums.items()}
        return self.sums
def pull(layout,w,width,target,pred,saved,q):
    fixed=layout.name==DET;n=layout.rows
    scale=LOSS_SCALE if fixed else 1.
    _,_,_,_,last,reverse,adj_up,adj_input=jets(layout.name)
    gg,mg,frame=map(mx.array,(layout.gg,layout.mg,layout.frame))
    value,dy=mx.compile(mx.value_and_grad(lambda p,t:loss('N2',p,t)))(
        mx.array(pred[:len(layout)]),mx.array(layout.target(target)[:len(layout)]))
    value=float(value)
    diff=np.zeros_like(pred)
    diff[:len(layout)]=fp(dy)*scale
    del dy
    dq=state(n);head_sum=Accumulate(fixed)
    for a,b in windows(n,width):
        g,y=last(head(w),get(q,a,b),frame,mx.array(diff[a:b]))
        head_sum.add(g)
        put(dq,a,b,y)
    grads=head_sum.value()
    del q,diff
    project=mx.compile(project_neighbors)
    for j in reversed(range(4)):
        z=block(w,j);q,raw=saved.pop()
        d=40 if j else 16
        edges=np.empty((n,d),'f')
        for a,b in windows(n,width):
            edges[a:b]=np.asarray(project(z,*get(q,a,b)))
        de=np.zeros_like(edges);prior=state(n);adj=Accumulate(fixed)
        projected=scatter(z['gram'],raw,gg,mg)
        mx.eval(projected)
        if not fixed:leaf_cot=np.empty((n//B,)+projected.shape,'f')
        for a,b in windows(n,width):
            idx=layout.near[a:b]
            e=mx.array(edges[idx])
            pieces=projected if fixed else mx.broadcast_to(projected,((b-a)//B,)+projected.shape)
            par,delta,edge,dm=reverse(z,get(q,a,b),tile(layout,a,b),e,pieces,gg,mg,get(dq,a,b))
            if fixed:adj.add(dict(par,moments=dm))
            else:
                adj.add(par)
                leaf_cot[a//B:b//B]=np.asarray(dm)
            put(prior,a,b,delta)
            de_batch=fp(edge)
            ensure(lib().transpose_rows(b-a,n,d,ptr(idx),ptr(de_batch),ptr(de))==0,'Reverse edges')
        del dq,edges
        total=adj.value()['moments'] if fixed else mx.sum(mx.array(leaf_cot),axis=0)
        dg,dm=transpose(z['gram'],raw,gg,mg,total)
        for a,b in windows(n,width):
            par,y=adj_up(z,get(q,a,b),mx.array(layout.xyz[a:b]),mx.array(layout.ug[a//B:b//B]),dm,
                         mx.array(de[a:b]))
            adj.add(par)
            mx.eval(y)
            for x,t in zip(prior,y):x[a:b]+=np.asarray(t)
        g=adj.value();g.pop('moments',None)
        g['gram']=dg
        grads.update(keygrad(g,j))
        dq=prior
        del de
    first=Accumulate(fixed)
    for a,b in windows(n,width):
        first.add(dict(embed=adj_input(w['embed'],mx.array(layout.f[a:b]),mx.array(dq[0][a:b]))))
    grads.update(first.value())
    ensure(grads.keys()==w.keys(),'Complete reverse stream')
    grads={k:grads[k]/scale for k in w}
    mx.eval(grads)
    return value,grads
def streamed(layout,w,target=None,width=4096):
    guards.reserve(layout.rows*(2400 if target is not None else 920)+160000000)
    p,states,q=push(layout,w,width,target is not None)
    if target is None:return layout.restore(p)
    return pull(layout,w,width,target,p,states,q)
