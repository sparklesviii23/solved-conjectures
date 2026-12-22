# (c) 2026 Vlad-Andrei Pomirleanu
"""Time the forward and the complete update separately, using one state per seed."""
from pathlib import Path
from time import perf_counter
import gc
import numpy as np
import mlx.core as mx
import limits
import fitting
from seal import ROOT,ensure,CREDIT,write,save,read,sha,require_test,digest
from schur.datasets import ORDERS,scaling,atom_input
from schur.execute import *
from schur.capacity import maximum,storage
from schur.runtime import relative,array_id
from schur.observations import common,seed_id
from schur.parity import flatten,metal,reference,delta

SYSTEM=ROOT/'results/systems'
SCRATCH=ROOT/'.work/paired'
GROUPS4=(*BASE,S16,S32)
def plans(group):
    if group==S16:
        return [(STANDARD,'fp32'),(S16,'fp32'),(FAST,'fp32'),(LOW,'bf16')]
    if group==S32:return [(S32,'fp32')]
    return [(group,dt) for dt in ('fp32','bf16','fp16')]
def label(name,dt):return name+'_'+dt
def path_for(name,dt,n):return SYSTEM/str(n)/(label(name,dt)+'.json')
def anchor(seed):return SCRATCH/(str(seed)+'.npz')
def reset_anchor():
    for s in fitting.SEEDS:
        path=anchor(s)
        if path.exists():path.unlink()

def expected(group):
    for n in ORDERS:
        for name,dt in plans(group):yield (n,name,dt)
    if group in (DENSE,MIX):
        for name,dt in plans(group):yield (maximum(name,dt),name,dt)
def mode(name):
    if name==S16:return 'two-slice FP16, 30 fractional bits'
    if name==FAST:return 'one-slice FP16, FP32 reductions'
    if name==S32:return 'two-slice FP16, 30 fractional bits'
    return 'floating point'
def run_forward(v,w,dt):
    reset();guards.begin();start=perf_counter()
    p=predict(v,w,precision=dt);mx.eval(p)
    wall=perf_counter()-start
    peak=active();device,combined=guards.current()
    return dict(author=CREDIT,seconds=wall,active=peak,device=device,combined=combined),p

def run_step(v,w,y,dt):
    opt=AdamW(w);mx.eval(y);reset();guards.begin()
    start=perf_counter()
    value,g=gradient(v,w,(),y,dt)
    normsq=opt.step(g,.0001)
    mx.eval(value,opt.w,opt.m,opt.v,normsq)
    wall=perf_counter()-start
    peak=active();device,combined=guards.current()
    return dict(author=CREDIT,seconds=wall,active=peak,device=device,combined=combined),g,float(value),float(normsq)

def summarize(rows):
    return dict(author=CREDIT,seconds=float(np.median([r['seconds'] for r in rows])),
                active=max(r['active'] for r in rows),device=max(r['device'] for r in rows),
                combined=max(r['combined'] for r in rows),samples=[r['seconds'] for r in rows])
def pair_with_reference(group,name,dt,n,seed,p,g,base):
    record={}
    path=anchor(seed)
    if base:
        if path.exists():path.unlink()
        arrays=dict(p=p) if g is None else dict(p=p,g=g)
        save(path,order=np.asarray(n),group=np.asarray(group),**arrays)
        record['output_ppm']=0.
        if g is not None:record['gradient_ppm']=0.
    elif path.is_file():
        with np.load(path,allow_pickle=False) as t:
            ensure(int(t['order'])==n and str(t['group'])==group,'Comparison state')
            record['output_ppm']=relative(p,t['p'])*1.e6
            if g is not None and 'g' in t:record['gradient_ppm']=relative(g,t['g'])*1.e6
    return record

def fitted_cpu(v,w,gold,p,g,n,seed):
    import torch
    torch.set_num_threads(3)
    rng=np.random.default_rng(seed_id(['projection',seed,n]))
    cot=mx.array(fp(rng.normal(size=p.shape)/n))
    linear=metal(v,w,(),cot,True)
    result={}
    for backend in ('mlx','torch'):
        ref=reference(v,w,(),gold,backend)
        check=reference(v,w,(),cot,backend,True)
        result[backend]=dict(author=CREDIT,loss_output=relative(p,ref[0])*1.e6,
                  loss_gradient=relative(g,ref[1])*1.e6,directional=delta(linear,check))
    return dict(author=CREDIT,**result)

def measure(group,name,dt,n,rebuild=False):
    lock=require_test()
    ensure((n,name,dt) in expected(group),'Registered systems row')
    path=path_for(name,dt,n)
    fallback=group in (MIX,DENSE)
    endpoint=n not in ORDERS
    descriptor=dict(author=CREDIT,lock=lock,group=group,name=name,dtype=dt,arithmetic=mode(name),n=n,endpoint=endpoint)
    if path.exists() and not rebuild:
        ensure(read(path)['lock']==lock,'Timing enrollment')
        return
    if fallback and n>maximum(name,dt):
        if not path.exists():write(path,dict(descriptor,limit=maximum(name,dt),requested=storage(name,n,dt),status='heap',rows=[]))
        return
    step=not endpoint and (not fallback or n<=maximum(name,dt,True))
    if endpoint:o=atom_input('N2','aSi',n);gold=None
    else:
        e=scaling(n);o=e.obs;gold=mx.array(e.ref);mx.eval(gold)
    batch=common(o);v=view(batch,name)
    ident=batch.fingerprint()
    descriptor.update(raw=o.fingerprint(),input=ident,common=batch.seconds,construction=v.seconds,source=o.name,
                      step=step,reference=group if group!=S16 else STANDARD)
    rows=[]
    for seed in fitting.SEEDS:
        w=fitting.load('N2',group,seed,lock);state=fitting.checksum(w)
        r=dict(author=CREDIT,seed=seed,state=state)
        if seed==fitting.SEEDS[0] and not rebuild:
            run_forward(v,w,dt)
            if step:run_step(v,w,gold,dt)
        repeats=1 if rebuild or n>2048 or (fallback and n>512) else 3
        times=[]
        for _ in range(repeats):
            entry,out=run_forward(v,w,dt);times.append(entry)
            p=fp(out);del out
        r.update(forward=summarize(times),prediction=array_id(p),finite=bool(np.isfinite(p).all()))
        g=None
        if step:
            timings=[]
            for _ in range(repeats):
                entry,grad,value,normsq=run_step(v,w,gold,dt);timings.append(entry)
                g=flatten(grad);del grad
            ok=bool(np.isfinite(g).all() and np.isfinite(value) and np.isfinite(normsq))
            r.update(update=summarize(timings),gradient=array_id(g),finite_gradient=ok)
            if ok:r.update(value=value,norm=math.sqrt(normsq))
            else:g=None
        base=(name,dt)==plans(group)[0]
        if not endpoint and r['finite'] and (not fallback or n<=maximum(group,'fp32')):
            r.update(pair_with_reference(group,name,dt,n,seed,p,g,base))
        if name==S16 and n<=4096:
            r.update(cpu=fitted_cpu(v,w,gold,p,g,n,seed))
        ensure(state==fitting.checksum(w),'Unchanged timing state')
        rows.append(r);limits.space()
        print('Timing',name,dt,n,seed,round(r['forward']['seconds']*1000,3),
              round(r['update']['seconds']*1000,3) if step else 'forward',round(guards.high_water/1.e6),flush=True)
        del w,g,p
    ensure(ident==batch.fingerprint(),'Unchanged timed input')
    if not rebuild:write(path,dict(descriptor,status='measured',rows=rows,guard=guards.receipt(),disk=limits.record()))
