# (c) 2026 Vlad-Andrei Pomirleanu
"""Compiled model dispatch, minibatch assembly and AdamW."""
from dataclasses import dataclass
from functools import lru_cache
from time import perf_counter
import math
import numpy as np
import mlx.core as mx
from .models import *
from . import guards,coupling
from .factor import build
from .observations import pair_raw,pair_labels
from .runtime import sync,output

@dataclass
class View:
    batch:object
    name:str
    chart:object
    fields:tuple
    seconds:float
    def __len__(self):return len(self.batch)
    @property
    def task(self):return self.batch.obs.task

def dense_features(o):
    n=len(o)
    guards.reserve(n*n*68+32768*160)
    features=np.empty((n,n,16),'f')
    span=max(1,65536//n)
    for begin in range(0,n,span):
        end=min(n,begin+span)
        i=np.repeat(np.arange(begin,end,dtype='i'),n)
        j=np.tile(np.arange(n,dtype='i'),end-begin)
        features[begin:end]=pair_raw(o,i,j).reshape(end-begin,n,16)
    return features

def view(batch,name,chart=None,dense_input=None):
    begin=perf_counter();o=batch.obs;n=len(batch)
    a=b=None
    if name in MODES:
        if chart is None:chart=build(batch,name)
        if not native(name):a,b=chart.a[:n],chart.t[:n]
    if name==FNO:a,b=fourier_positions(o),frequencies()
    if name in (DENSE,MIX) and n<=512:a=dense_features(o) if dense_input is None else dense_input
    values=batch.f,batch.near,batch.radius,batch.unit,a,b
    if native(name):values=(None,None,None,batch.unit,None,None)
    fields=tuple(None if t is None else mx.array(t) for t in values)
    mx.eval([u for u in fields if u is not None])
    return View(batch,name,chart,fields,perf_counter()-begin)

def query(v,i,j,pair=None):
    ensure(len(i)==len(j) and len(i)>0,'Query length')
    signal=v.chart.pair_signal(i,j) if v.chart is not None else np.zeros(len(i),'f')
    return tuple(mx.array(x) for x in (ix(i),ix(j),fp(pair_raw(v.batch.obs,i,j) if pair is None else pair),signal))

def cast_fields(name,fields,dtype):
    return tuple(t if t is None or t.dtype==mx.int32 or (name==FNO and j>=4) else t.astype(dtype)
                 for j,t in enumerate(fields))
def cast_weights(w,dtype):return {k:t.astype(dtype) for k,t in w.items()}
def cast_query(q,dtype):
    if not q:return ()
    i,j,e,s=q
    return i,j,e.astype(dtype),s.astype(dtype)

@lru_cache(None)
def kernel(name,task,precision,action):
    dtype=PRECISION[precision]
    def features(w,fields):
        return encode(name,cast_weights(w,dtype),cast_fields(name,fields,dtype))
    def predict(w,h,aux,direction,q):
        direction=None if direction is None else direction.astype(dtype)
        return project(name,task,cast_weights(w,dtype),h,aux,direction,cast_query(q,dtype)).astype(mx.float32)
    def forward(w,fields,q):
        h,aux=features(w,fields)
        return predict(w,h,aux,fields[3],q)
    def objective(w,fields,q,y):
        return loss(task,forward(w,fields,q),y)
    def read(w,h,unit,q,y):
        return loss(task,predict(w,h,None,unit,q),y)
    if action=='encode':op=features
    elif action=='forward':op=forward
    elif action=='read':op=predict
    elif action=='head':op=mx.value_and_grad(read,argnums=(0,1))
    elif action=='gradient':op=mx.value_and_grad(objective)
    else:raise ValueError('Operation')
    return mx.compile(op)

def split_state(w):return {k:t for k,t in w.items() if k!='weights'}
def native_features(v,w,width=4096):
    y=coupling.run(v.batch,v.chart,fp(w['weights']),width=width,fast=v.name==FAST)[0]
    return mx.array(y),None
def encoded(v,w,precision='fp32',width=4096):
    if len(v)>2048 and v.name in (FNO,VECTOR,ATTN,STANDARD,LOW):
        from . import stream
        fn=stream.standard if v.name in (STANDARD,LOW) else stream.run
        return fn(v,w,precision,encode_only=True)
    if v.name in (DENSE,MIX) and len(v)>512:
        from .dense import forward
        h,z=forward(v,w,precision)
    elif native(v.name):h,z=native_features(v,w,width)
    else:h,z=kernel(v.name,v.task,precision,'encode')(w,v.fields)
    mx.eval(h) if z is None else mx.eval(h,z)
    return h,z
def predict(v,w,questions=(),precision='fp32',states=None,width=4096):
    if states is None and len(v)>262144 and v.name in (FNO,VECTOR,ATTN):
        from . import large
        fn=large.spatial if v.name==VECTOR else large.whole
        return fn(v,w,precision)
    if states is None and len(v)>2048 and v.name in (FNO,VECTOR,ATTN,STANDARD,LOW) and not pair_task(v.task):
        from . import stream
        fn=stream.standard if v.name in (STANDARD,LOW) else stream.run
        return fn(v,w,precision)
    if states is None and ((v.name in (DENSE,MIX) and len(v)>512) or
                           (len(v)>2048 and pair_task(v.task) and v.name in (FNO,VECTOR,ATTN,STANDARD,LOW))):
        states=encoded(v,w,precision)
    if states is not None or native(v.name):
        if states is None:states=native_features(v,w,width)
        weights=split_state(w) if native(v.name) else w
        p=kernel(v.name,v.task,precision,'read')(weights,*states,v.fields[3],questions)
    else:
        p=kernel(v.name,v.task,precision,'forward')(w,v.fields,questions)
    return p

def gradient(v,w,questions,y,precision='fp32',width=4096):
    name=v.name
    if len(v)>262144 and name in (FNO,VECTOR,ATTN):
        from . import large
        fn=large.spatial if name==VECTOR else large.whole
        return fn(v,w,precision,y)
    if len(v)>2048 and name in (FNO,VECTOR,ATTN):
        from . import stream
        return stream.run(v,w,precision,y,questions=questions)
    if len(v)>2048 and name in (STANDARD,LOW) and not pair_task(v.task):
        from . import stream
        return stream.standard(v,w,precision,y)
    if name in (DENSE,MIX) and len(v)>512:
        from .dense import training
        return training(v,w,questions,y,precision)
    if native(name):
        h,_=native_features(v,w,width)
        if name==FAST:
            value,(g,d)=kernel(name,v.task,'fp32','head')(split_state(w),h,v.fields[3],questions,y)
            mx.eval(value,g,d)
        else:
            from .readout import adjoint
            value,g,d=adjoint(v.task,split_state(w),h,v.fields[3],questions,y)
        native_grad=coupling.run(v.batch,v.chart,fp(w['weights']),fp(d),width=width,fast=name==FAST)[1]
        g['weights']=mx.array(native_grad)
    else:
        value,g=kernel(name,v.task,precision,'gradient')(w,v.fields,questions,y)
    return value,g

@mx.compile
def update(w,grad,m,v,rate,bc1,bc2):
    # Decoupled decay, beta1 = 0.9 and beta2 = 0.99.
    squared=sum(mx.sum(a*a) for a in grad.values())
    scale=mx.minimum(1.,1./mx.sqrt(squared+1.e-16))
    first={};second={};out={}
    for k in w:
        g=scale*grad[k]
        first[k]=.9*m[k]+.1*g
        second[k]=.99*v[k]+.01*g*g
        out[k]=(1.-rate*.01)*w[k]-(rate*bc1)*first[k]/(mx.sqrt(second[k]*bc2)+1.e-8)
    return out,first,second,squared

class AdamW:
    def __init__(self,w):
        self.w=w;self.m={k:mx.zeros_like(v) for k,v in w.items()};self.v=self.m.copy()
        self.t=0
        mx.eval(w,self.m,self.v)
    def step(self,g,lr):
        self.t+=1
        args=(float(lr),1./(1.-.9**self.t),1./(1.-.99**self.t))
        self.w,self.m,self.v,norm2=update(self.w,g,self.m,self.v,*(mx.array(a,dtype=mx.float32) for a in args))
        return norm2

def train_step(v,opt,q,gold,lr,precision='fp32'):
    value,g=gradient(v,opt.w,q,gold,precision)
    sq=opt.step(g,lr)
    mx.eval(value,opt.w,opt.m,opt.v,sq)
    return float(value),float(sq)
def active():
    from .runtime import lib
    guards.charge()
    return int(mx.get_peak_memory()+lib().reserved_bytes())
def reset():
    sync();mx.reset_peak_memory()
