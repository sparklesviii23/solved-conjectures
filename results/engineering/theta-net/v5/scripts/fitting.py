# (c) 2026 Vlad-Andrei Pomirleanu
"""Matched minibatches, a fixed number of updates and common loss selection."""
import hashlib,math,gc,sys,time
from time import perf_counter
from pathlib import Path
import numpy as np
import mlx.core as mx
import limits
from seal import ROOT,ensure,CREDIT,write,save,read,sha,canonical,require_test,digest
from schur.datasets import Example,development,seed_id
from seal import BENCH
from schur.runtime import fp
def active():return int(mx.get_peak_memory())
from schur.runtime import array_id
SEEDS=(13,29,53)
STEPS={'N2':4000}
FITS=BENCH/'results/fits'
def rate(step,count):
    if step<=100:return .00028*step/100
    return .00028*(.05+.95*.5*(1+math.cos(math.pi*(step-100)/(count-100))))
def directory(task,name,seed):return FITS/task/name/str(seed)
def checksum(weights):
    return digest({k:array_id(fp(v)) for k,v in sorted(weights.items())})
def bucket(o):return str(len(o))
PATTERNS={'N2':('512','1024','512','2048')}
def sequence(task,examples,seed):
    pools={}
    for i,e in enumerate(examples):pools.setdefault(bucket(e.obs),[]).append(i)
    order={k:[] for k in pools}
    rng=np.random.default_rng(seed_id(['batches',task,seed]))
    pattern=tuple(x for x in PATTERNS[task] if x in pools)
    ensure(len(pattern)>0 and set(pattern)==set(pools),'Training strata')
    result=[]
    for step in range(STEPS[task]):
        k=pattern[step%len(pattern)]
        if not order[k]:order[k]=rng.permutation(pools[k]).tolist()
        result.append((order[k].pop(),int(rng.integers(1<<32))))
    return result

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
