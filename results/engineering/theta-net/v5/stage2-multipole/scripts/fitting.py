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
from schur.observations import TASKS,common,pair_raw,pair_task,pair_labels
from schur import guards
from schur.execute import *
from schur.runtime import array_id
from seal import BENCH,ORIGIN

SEEDS=(13,29,53)
STEPS={'N1':3000,'N2':4000,'N3a':4000,'N3b':3000}
INTERVAL=250
QUERIES=4096
FITS=BENCH/'results/fits'
def rate(step,count):
    if step<=100:return .00028*step/100
    return .00028*(.05+.95*.5*(1+math.cos(math.pi*(step-100)/(count-100))))
def directory(task,name,seed):return FITS/task/name/str(seed)
def checksum(weights):
    return digest({k:array_id(fp(v)) for k,v in sorted(weights.items())})
def load(task,name,seed,lock=None):
    if lock is None:lock=ORIGIN
    d=directory(task,name,seed)
    data=read(d/'fit.json')
    ensure(data['lock']==lock and data['model']==name and data['task']==task and data['seed']==seed,'Fitted state identity')
    ensure(sha(d/'weights.npz')==data['archive'],'State checksum')
    with np.load(d/'weights.npz',allow_pickle=False) as t:raw={k:t[k] for k in t.files}
    spec=metadata(name,task)
    ensure(set(raw)==set(spec) and all(v.dtype==np.float32 and v.shape==spec[k][0] and np.isfinite(v).all() for k,v in raw.items()),'Coefficient fields')
    ensure(checksum(raw)==data['selected'],'Selected value')
    return variables(raw)

def bucket(o):
    if o.task=='N1':return 'short' if o.name.startswith(('R1','Scratch')) else 'pdb'
    if o.task=='N3a':return 'small' if o.name.startswith('R2') else 'solid'
    return str(len(o))
PATTERNS={'N1':('pdb','pdb','short','pdb'),'N2':('512','1024','512','2048'),
          'N3a':('small','small','solid','small'),'N3b':('512','2048')}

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

def validate(data,w,precision):
    result=[]
    for v,q,y in data:
        p=predict(v,w,q,precision)
        value=loss(v.task,p,y)
        result.append(float(value))
    ensure(np.isfinite(result).all(),'Finite validation')
    return math.fsum(result)/len(result)
