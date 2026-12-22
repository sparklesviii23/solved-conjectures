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
from targets import uniform_pairs

SEEDS=(13,29,53)
STEPS={'N1':3000,'N2':4000,'N3a':4000,'N3b':3000}
INTERVAL=250
QUERIES=4096
FITS=ROOT/'results/fits'
def rate(step,count):
    if step<=100:return .00028*step/100
    return .00028*(.05+.95*.5*(1+math.cos(math.pi*(step-100)/(count-100))))
def directory(task,name,seed):return FITS/task/name/str(seed)
def checksum(weights):
    return digest({k:array_id(fp(v)) for k,v in sorted(weights.items())})
def load(task,name,seed,lock=None):
    if lock is None:lock=require_test()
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

def requests(e,v,seed=None):
    n=len(e.obs)
    if e.obs.task=='N1':
        k=min(n*(n-1)//2,QUERIES if seed is not None else 8192)
        p=uniform_pairs(n,k,seed if seed is not None else seed_id(['validation',e.obs.name]))
        i,j=p.T;gold=fp(np.column_stack(pair_labels(e.ref,i,j,e.obs.chain,e.obs.index)))
    elif e.obs.task=='N3b':
        if seed is not None:
            rows=np.random.default_rng(seed).choice(len(e.pairs),QUERIES,replace=False)
            p=e.pairs[rows];gold=e.ref[rows]
        else:p=e.pairs;gold=e.ref
        i,j=p.T
    else:return (),mx.array(e.ref),b''
    return query(v,i,j),mx.array(gold),memoryview(p).cast('B')

def prepare(task,name,examples):
    out=[]
    for e in examples:
        batch=common(e.obs)
        v=view(batch,name)
        out.append(v)
    return out

def validate(data,w,precision):
    result=[]
    for v,q,y in data:
        p=predict(v,w,q,precision)
        value=loss(v.task,p,y)
        result.append(float(value))
    ensure(np.isfinite(result).all(),'Finite validation')
    return math.fsum(result)/len(result)
def assess(task,name,seed,train,validation,train_v,val,marks,lock):
    from registration import contract,validate_contract
    protocol=contract(task,name);validate_contract(protocol,task,name)
    count=STEPS[task];schedule=sequence(task,train,seed)
    path=directory(task,name,seed)
    typ=precision_for(name)
    w0=start(name,task,seed)
    opt=AdamW(variables(w0))
    validate0=validate(val,opt.w,typ)
    initial=checksum(opt.w)
    best=validate0;selected=0;state=w0
    trace=[dict(author=CREDIT,step=0,validation=validate0)]
    samples=[];total_wall=0.;peak=0;per_order={}
    observations=hashlib.sha256();observations.update(canonical([task,marks,seed,schedule]).encode())
    losses=[];gn=[];windows=[]
    print('Fitting',task,name,seed,'initial',round(best,7),flush=True)
    for step,(j,s) in enumerate(schedule,1):
        e=train[j];v=train_v[j]
        q,y,b=requests(e,v,s)
        observations.update(b)
        lr=rate(step,count);observations.update(np.float64(lr).tobytes())
        mx.eval(q,y)
        mx.reset_peak_memory()
        begin=perf_counter()
        value,normsq=train_step(v,opt,q,y,lr,typ)
        dt=perf_counter()-begin
        ensure(math.isfinite(value) and math.isfinite(normsq),'Finite gradient and loss')
        total_wall+=dt;losses.append(value);gn.append(math.sqrt(normsq))
        mem=active();peak=max(peak,mem)
        tag=bucket(e.obs)
        key=str(len(v)) if task in ('N2','N3b') else tag
        per_order.setdefault(key,[]).append(dt)
        if step%INTERVAL==0:
            current=validate(val,opt.w,typ)
            if current<best:
                best=current;selected=step;state={k:fp(v).copy() for k,v in opt.w.items()}
            row=dict(author=CREDIT,step=step,learning_rate=lr,training=math.fsum(losses)/len(losses),
                     validation=current,gradient_rms=math.sqrt(np.mean(np.square(gn))),seconds=total_wall)
            trace.append(row);losses.clear();gn.clear()
            print('Checkpoint',task,name,seed,step,round(current,7),selected,round(total_wall,2),flush=True)
            limits.space()
    ensure(opt.t==count and len(trace)==1+count//INTERVAL,'Matched updates')
    chosen=variables(state)
    repeat=validate(val,chosen,typ)
    ensure(abs(repeat-best)<5.e-6*max(1.,best),'Repeat validation')
    times={key:dict(author=CREDIT,count=len(u),median_ms=float(np.median(u))*1000,
             mean_ms=math.fsum(u)*1000/len(u),p90_ms=float(np.quantile(u,.9))*1000) for key,u in per_order.items()}
    desc=dict(lock=lock,task=task,model=name,seed=seed,precision=typ,trainable=total(task),contract=protocol,
              steps=opt.t,initial=initial,selected=checksum(state),final=checksum(opt.w),
              selected_step=selected,validation=best,repeat_validation=repeat,trace=trace,
              schedule=digest(schedule),exposures=observations.hexdigest(),inputs=marks,
              seconds=total_wall,mean_step_ms=1000*total_wall/count,active_peak=peak,groups=times,
              guard=guards.receipt(),disk=limits.record())
    ensure(desc['initial']!=desc['final'],'Training displacement')
    folder=path/'weights.npz'
    if folder.exists() and not (path/'fit.json').exists():folder.unlink()
    save(folder,**state)
    write(path/'fit.json',dict(desc,archive=sha(folder)))
    print('Saved',task,name,seed,selected,round(best,6),round(total_wall,3),flush=True)

def fit(task,name):
    lock=require_test()
    ensure(name in families(task),'Model')
    pending=[]
    for seed in SEEDS:
        file=directory(task,name,seed)/'fit.json'
        if file.exists():load(task,name,seed,lock)
        else:pending.append(seed)
    if not pending:return
    train=list(development(task,'train'));validation=list(development(task,'val'))
    marks=dict(author=CREDIT,train=digest([e.mark() for e in train]),validation=digest([e.mark() for e in validation]),
               examples=len(train),checks=len(validation))
    train_v=prepare(task,name,train)
    check_v=prepare(task,name,validation)
    val=[(v,*requests(e,v)[:2]) for e,v in zip(validation,check_v)]
    print('Prepared',task,name,len(train),len(validation),flush=True)
    for seed in pending:
        assess(task,name,seed,train,validation,train_v,val,marks,lock)
        load(task,name,seed,lock)
        mx.clear_cache();gc.collect()
