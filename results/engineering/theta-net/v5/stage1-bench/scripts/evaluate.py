# (c) 2026 Vlad-Andrei Pomirleanu
"""Read the selected state. Timing probes are discarded after synchronization."""
import hashlib
import gc
import math
import time
from time import perf_counter
import numpy as np
import mlx.core as mx
import limits
import fitting
from seal import ROOT,ensure,CREDIT,write,save,read,sha,canonical,require_test,digest
from schur.datasets import cases,heldout,Example
from schur.metrics import *
from schur.capacity import maximum,storage
from targets import teacher,uniform_pairs

TESTS=ROOT/'results/evaluation'
MAPS=ROOT/'results/fields'
MAP_NAMES=(S16,FNO,VECTOR,ATTN)
MAP_CASES=(('7K00',142090),('aSi',65536))
def location(task,key,n):
    return TESTS/task/(key+'_'+str(n)+'.json')
def mapfile(key,n):return MAPS/(key+'_'+str(n)+'.npz')
def allowed(name,n,dt,step=False):
    return name not in (DENSE,MIX) or n<=maximum(name,dt,step)
def public_record(data):return dict(data,author=CREDIT)
def warm(v,w,q,dt):
    p=predict(v,w,q,dt);mx.eval(p)
    ensure(bool(mx.all(mx.isfinite(p))),'Finite warmup')
def once(v,w,q,y,dt,lr=.0001):
    opt=AdamW(w);mx.eval(q,y);reset()
    begin=perf_counter()
    value,g2=train_step(v,opt,q,y,lr,dt)
    elapsed=perf_counter()-begin
    mem=active();ensure(np.isfinite(value) and np.isfinite(g2),'Finite timed update')
    del opt
    return dict(author=CREDIT,seconds=elapsed,active=mem,loss=value,grad_norm=math.sqrt(g2))

def measure_update(v,w,q,y,dt,replay):
    if replay or not allowed(v.name,len(v),dt,True):return None
    once(v,w,q,y,dt)
    return once(v,w,q,y,dt)

def score_one(e,v,w,seed,ref,replay=False):
    task=v.task;n=len(v);dt=precision_for(v.name)
    key=seed_id([e.obs.name,'timing',seed])
    if task=='N3b':
        p=uniform_pairs(n,4096,key)
        i,j=p.T
        pos=i*(2*n-1-i)//2+j-i-1
        e=Example(e.obs,ref[pos],p)
        q,y,_=fitting.requests(e,v)
    else:q,y,_=fitting.requests(e,v,key)
    mx.eval(y,q)
    if not replay:warm(v,w,q,dt)
    reset();out=None
    if task=='N1':
        scores,stamp,dt_fwd,mem=distribution(v,w,e,dt)
    elif task=='N3b':
        scores,stamp,dt_fwd,mem=operator(v,w,ref,dt)
    else:
        begin=perf_counter()
        p=predict(v,w,precision=dt);mx.eval(p)
        dt_fwd=perf_counter()-begin;mem=active()
        out=fp(p);stamp=array_id(out)
        ensure(out.shape==e.ref.shape and np.isfinite(out).all(),'Final projection')
        if task=='N2':
            scores=physical_scores(out,e.ref)
            scores['residual'],scores['work']=conservation(v,w,out,dt)
        else:scores=vector_metrics(out,e.ref)
    step=measure_update(v,w,q,y,dt,replay)
    return dict(scores=public_record(scores),prediction=stamp,forward=dt_fwd,forward_active=mem,step=step),out

def score_molecules(examples,views,w,replay):
    y=[];z=[];forward=[];peak=0;steps=[];seen=set()
    dt=precision_for(views[0].name)
    for k,(e,v) in enumerate(zip(examples,views)):
        first=len(v) not in seen;seen.add(len(v))
        if first and not replay:warm(v,w,(),dt)
        reset();now=perf_counter()
        p=predict(v,w,precision=dt);mx.eval(p)
        forward.append(perf_counter()-now);peak=max(peak,active())
        z.append(fp(p));y.append(e.ref)
        if first and not replay:steps.append(measure_update(v,w,(),mx.array(e.ref),dt,False))
    target,pred=np.concatenate(y),np.concatenate(z)
    ensure(pred.shape==target.shape and np.isfinite(pred).all(),'Molecular output')
    scores=vector_metrics(pred,target);scores.update(graphs=len(examples),sites=len(target))
    step=None
    if steps:
        step=dict(author=CREDIT,seconds=float(np.median([s['seconds'] for s in steps])),
                  active=max(s['active'] for s in steps),orders=sorted(seen))
    return dict(scores=public_record(scores),prediction=array_id(pred),forward=float(np.median(forward)),forward_active=peak,step=step)

def compare(saved,actual):
    for k in ('task','source','size','lock','inputs','target','shared','excluded'):
        ensure(saved[k]==actual[k],'Case binding '+k)
    ensure(len(saved['rows'])==len(actual['rows']),'Evaluation coverage')
    changes=0;worst=0.
    for a,b in zip(saved['rows'],actual['rows']):
        for k in ('name','seed','state','precision'):
            ensure(a[k]==b[k],'Prediction binding '+k)
        if a['prediction']!=b['prediction']:changes+=1
        ensure(set(a['scores'])==set(b['scores']),'Score fields')
        for k,x in a['scores'].items():
            y=b['scores'][k]
            if isinstance(x,str):ensure(x==y,'Ownership');continue
            u=np.asarray(x);v=np.asarray(y)
            err=np.max(abs(u-v)/(1.+np.abs(u)))
            worst=max(worst,float(err))
            ensure(err<=2.e-6,'Replayed score '+str(k))
    return dict(author=CREDIT,case=[actual['task'],actual['source'],actual['size']],rows=len(saved['rows']),
                changed=changes,maximum=worst)

def score(task,key,n,replay=False):
    lock=require_test()
    path=location(task,key,n)
    if not replay and path.is_file():
        ensure(read(path)['lock']==lock,'Case source')
        return
    e=heldout(task,key,n);group=key=='R2'
    examples=e if group else [e]
    batches=[common(u.obs) for u in examples]
    raw=digest([u.obs.fingerprint() for u in examples])
    shared=digest([u.fingerprint() for u in batches])
    ref=teacher_matrix(teacher(e.obs)) if task=='N3b' else None
    target=array_id(ref) if ref is not None else digest([array_id(u.ref) for u in examples])
    actual=max(map(len,batches));rows=[];excluded=[];maps={}
    order=sorted(families(task),key=native)
    for name in order:
        typ=precision_for(name)
        if not allowed(name,actual,typ):
            excluded.append(dict(author=CREDIT,name=name,requested=actual,limit=maximum(name,typ),
                                 bytes=storage(name,actual,typ)))
            continue
        views=[view(b,name) for b in batches]
        for seed in fitting.SEEDS:
            w=fitting.load(task,name,seed,lock);initial=fitting.checksum(w)
            if group:r=score_molecules(e,views,w,replay)
            else:
                r,out=score_one(e,views[0],w,seed,ref,replay)
                if task=='N2' and (key,n) in MAP_CASES and name in MAP_NAMES and seed==fitting.SEEDS[0]:
                    maps[name]=out
            ensure(initial==fitting.checksum(w),'Selection changed')
            rows.append(dict(r,author=CREDIT,name=name,seed=seed,precision=typ,state=initial,
                             common_seconds=float(np.median([b.seconds for b in batches])),
                             build_seconds=float(np.median([v.seconds for v in views])),
                             guard=guards.receipt()))
            del w
        print('Score',task,key,n,name,len(rows),flush=True)
        del views;gc.collect();mx.clear_cache();limits.space()
    ensure(shared==digest([u.fingerprint() for u in batches]),'Common features changed')
    bundle=dict(author=CREDIT,task=task,source=key,size=n,lock=lock,inputs=raw,target=target,shared=shared,
                excluded=excluded,rows=rows,guard=guards.receipt(),disk=limits.record())
    if maps:
        ensure(set(maps)==set(MAP_NAMES),'Spatial predictions')
        a=mapfile(key,n)
        if not replay and not a.exists():save(a,**maps)
        with np.load(a,allow_pickle=False) as t:
            for name in maps:
                ensure(relative(t[name],maps[name])<2.e-6,'Replayed field '+name)
        bundle.update(fields=sha(a))
    if replay:return compare(read(path),bundle)
    write(path,bundle)
