# (c) 2026 Vlad-Andrei Pomirleanu
"""Common scoring and synchronized timing from immutable selected weights."""
from time import perf_counter
from pathlib import Path
import math,gc
import numpy as np
import mlx.core as mx
import limits
from seal import ROOT,ORIGIN,BENCH,CREDIT,write,save,read,sha,ensure,require_test,digest
from contract import PREVIOUS,DISPLAY,fit_row
import fitting,train
from fitting import SEEDS,rate,checksum
from schur.datasets import atom_input,heldout,scaling,cases,ORDERS
from schur.observations import points,common,seed_id
from schur.metrics import physical_scores,energy
from schur.capacity import maximum,storage,HEAP
from schur.execute import DENSE,MIX,VECTOR,view,predict,gradient,AdamW,active
from schur.runtime import fp,ix,array_id,sync,lib
from schur import guards
from v2.geometry import prepare,VARIANTS,DET,MAIN,WIDE
from v2.operator import fields,full
from v2.stream import streamed
FAMILIES=PREVIOUS+VARIANTS
TEST=tuple(cases('N2'))
SCALE=tuple(('scan' if n==1048576 else 'aSi',n) for n in ORDERS)
REGISTRY=tuple(sorted(set(TEST+SCALE),key=lambda p:(p[1],p[0])))
FIGURES=('SchurOp-16',WIDE,VECTOR)
VOLUMES=(('7K00',142090),('scan',1048576))
OUT=ROOT/'results/evaluation'
PLOTS=ROOT/'results/predictions'
PASS=ROOT/'results/replay'
TOL=2.e-6
BANDS=((0,32768),(32768,142090),(142090,262144),(262144,1048576))
def label(name):return DISPLAY.get(name,name)
def group(name,key,n):return OUT/label(name)/(key+'_'+str(n)+'.json')
def preview(name,key,n):return PLOTS/label(name)/(key+'_'+str(n)+'.npz')
def partition(band):
    a,b=BANDS[band]
    return [(k,n) for k,n in REGISTRY if a<n<=b]
def capacity(name,n):
    if name not in (DENSE,MIX):return None
    return dict(author=CREDIT,policy=HEAP,precision='fp32',forward_limit=maximum(name,'fp32'),
                forward_bytes=storage(name,n,'fp32'),step_limit=maximum(name,'fp32',True),
                step_bytes=storage(name,n,'fp32',True))
def eligible(name,n,step=False):
    return name not in (DENSE,MIX) or n<=maximum(name,'fp32',step)
def load_models(name,lock):
    if name in PREVIOUS:
        return [fitting.load('N2',name,s,ORIGIN) for s in SEEDS]
    return [train.load_state(name,s,lock) for s in SEEDS]
def begin_measure():
    sync();mx.reset_peak_memory();guards.begin()
    return perf_counter()
def stop_measure(t):
    sync()
    elapsed=(perf_counter()-t)*1000.
    peak=active();device,combined=guards.current()
    return dict(author=CREDIT,ms=elapsed,active=peak,with_cache=device,combined=combined)
def geometry(name,o):
    ensure(eligible(name,len(o)),'Pair capacity')
    if name in PREVIOUS:return view(common(o),name),None
    z=prepare(o,name)
    return z,fields(z) if len(o)<=2048 else None
def forward(name,d,w):
    z,c=d
    if name in PREVIOUS:return fp(predict(z,w)).copy()
    if c is None:return streamed(z,w)
    return full(z,w,data=c)
def one_update(name,d,w,ref):
    # A single measured derivative and decoupled update on a disposable optimizer state.
    # No state is saved or used for any prediction.
    z,c=d
    opt=AdamW(w.copy())
    gold=mx.array(ref) if name in PREVIOUS else ref
    t=begin_measure()
    if name in PREVIOUS:value,g=gradient(z,w,(),gold)
    elif c is None:value,g=streamed(z,w,ref)
    else:value,g=full(z,w,ref,c)
    norm=opt.step(g,rate(1,4000))
    mx.eval(opt.w,opt.m,opt.v,norm)
    row=stop_measure(t)
    ensure(np.isfinite([float(value),float(norm)]).all() and float(norm)>0. and set(g)==set(w),'Live supervised step')
    return dict(row,loss=float(value),gradient_squared=float(norm),updated_scalars=sum(v.size for v in g.values()),
                retained=False)
def conservation(name,o,values,weights):
    rng=np.random.default_rng(seed_id(['conservation',o.name]))
    eps=1./128
    d=[];f=[]
    for _ in range(3):
        direction=rng.normal(size=o.x.shape)
        direction/=np.linalg.norm(direction,axis=1)[:,None]
        coords=[fp(o.x+eps*sign*direction) for sign in (-1,1)]
        energies=[]
        for z in coords:
            displaced=points('N2',o.name,z,o.z,o.q)
            sub=geometry(name,displaced)
            energies.append([energy(displaced,forward(name,sub,w)) for w in weights])
            del sub,displaced
        d.append((np.asarray(energies[1])-energies[0])/(2*eps))
        f.append([float(np.sum((coords[1].astype('d')-coords[0])*(x[:,1:].astype('d')/(2*eps)))) for x in values])
    result=[]
    for a,b in zip(np.array(d).T,np.array(f).T):
        value=np.linalg.norm(a+b)/(np.linalg.norm(a)+np.linalg.norm(b)+1.e-15)
        result.append(dict(author=CREDIT,energy=a.tolist(),force=b.tolist(),residual=float(value)))
    return result
def run_case(name,e,weights,test,profile):
    lib();mx.clear_cache();gc.collect()
    o=e.obs;n=len(o)
    t=begin_measure();d=geometry(name,o)
    prep=stop_measure(t)
    if name in VARIANTS:prep['host_layout']=d[0].bytes()
    rows=[];values=[]
    for seed,w in zip(SEEDS,weights):
        key=checksum(w)
        t=begin_measure()
        result=forward(name,d,w)
        fw=stop_measure(t)
        ensure(result.shape==(n,4) and np.isfinite(result).all(),'Raw readout')
        scores=physical_scores(result,e.ref)
        values.append(result)
        step=one_update(name,d,w,e.ref) if profile and eligible(name,n,True) else None
        ensure(checksum(w)==key,'State remained unchanged')
        rows.append(dict(author=CREDIT,seed=seed,selected=key,prediction=array_id(result),forward=fw,step=step,
                         scores=dict(author=CREDIT,**scores),prep_plus_forward_ms=prep['ms']+fw['ms']))
    del d;mx.clear_cache();gc.collect()
    if test:
        for record,c in zip(rows,conservation(name,o,values,weights)):
            record['scores']['conservation']=c['residual']
            record['probes']=c
    return prep,rows,values[0]
def holder(name,key,n,lock):
    return dict(author=CREDIT,lock=lock,model=label(name),source_model=name,key=key,sites=n,test=(key,n) in TEST,
             scaling=(key,n) in SCALE,capacity=capacity(name,n),eligible=eligible(name,n),step_eligible=eligible(name,n,True))
def compare_scores(a,b):
    ensure(a.keys()==b.keys(),'Score coverage')
    errors={k:abs(a[k]-v)/max(1.e-30,abs(v)) for k,v in b.items() if k!='author'}
    ensure(max(errors.values())<TOL,'Score replay '+str(errors))
    return max(errors.values())
def validate_result(name,key,n,lock,x,weights=None):
    ensure(all(x[k]==v for k,v in holder(name,key,n,lock).items()),'Evaluation identity')
    if not eligible(name,n):
        ensure(x['samples']==[] and x['capacity']['forward_bytes']>HEAP and x['excluded']=='pair heap','Capacity exclusion')
        return
    ensure([r['seed'] for r in x['samples']]==list(SEEDS),'Evaluation seeds')
    ensure(0<x['preparation']['ms'] and x['preparation']['combined']<guards.STOP,'Preparation accounting')
    for i,r in enumerate(x['samples']):
        if weights is not None:ensure(r['selected']==checksum(weights[i]),'Evaluation weights')
        ensure(len(bytes.fromhex(r['prediction']))==32 and r['forward']['active']>0 and r['forward']['ms']>0,'Prediction digest')
        fields={'potential','force_mae','force_cosine','force_relative','force_rmsd'}
        if x['test']:
            fields.add('conservation')
            c=r['probes']
            ensure(c['residual']==r['scores']['conservation'] and len(c['energy'])==len(c['force'])==3,'Energy probes')
        ensure(set(r['scores'])==fields|{'author'} and all(math.isfinite(r['scores'][s]) for s in fields),'Metric coverage')
        if x['step_eligible']:
            u=r['step']
            ensure(u['gradient_squared']>0. and u['updated_scalars']==750657 and not u['retained'] and u['ms']>0.,'Update coverage')
        else:ensure(r['step'] is None and x['capacity']['step_bytes']>HEAP,'Update exclusion')
        for d in (r['forward'],r['step']):
            if d is not None:ensure(0<d['active']<guards.STOP and 0<d['combined']<guards.STOP,'Memory accounting')
    if (key,n) in VOLUMES and name in FIGURES:
        path=preview(name,key,n)
        ensure(sha(path)==x['field_archive'],'Field selection')
        with np.load(path,allow_pickle=False) as t:
            ensure(set(t.files)=={'prediction'} and array_id(t['prediction'])==x['samples'][0]['prediction'],'Field data')
def case(name,key,n,weights,lock,replay):
    path=group(name,key,n);h=holder(name,key,n,lock)
    base=read(path) if path.exists() else None
    if base:
        validate_result(name,key,n,lock,base,weights)
        if not replay:return None
    if replay:ensure(base is not None,'Missing original result')
    if not h['eligible']:
        if not replay:
            write(path,dict(h,samples=[],excluded='pair heap',guard=guards.receipt(),disk=limits.record()))
        return None
    e=heldout('N2',key,n) if h['test'] else scaling(n)
    prep,rows,p=run_case(name,e,weights,h['test'],not replay)
    if replay:
        result=[]
        for x,y in zip(rows,base['samples']):
            changed=x['prediction']!=y['prediction']
            ensure(not changed or name!=DET,'Det16 digest')
            err=compare_scores(x['scores'],y['scores'])
            result.append(dict(author=CREDIT,seed=x['seed'],sites=n,key=key,prediction=x['prediction'],
                               changed=changed,max_relative=err,scores=x['scores']))
        return result
    h.update(input=e.obs.fingerprint(),target=array_id(e.ref),preparation=prep,samples=rows)
    if (key,n) in VOLUMES and name in FIGURES:
        export=preview(name,key,n)
        if not export.exists():save(export,prediction=p)
        h['field_archive']=sha(export)
    validate_result(name,key,n,lock,h,weights)
    write(path,dict(h,guard=guards.receipt(),disk=limits.record()))
    return rows
def evaluate(name,band,replay=False,store=True):
    lock=require_test()
    ensure(name in FAMILIES and 0<=band<len(BANDS),'Registered worker')
    weights=load_models(name,lock);rows=[]
    for k,n in partition(band):
        print('Replay' if replay else 'Evaluation',label(name),k,n,flush=True)
        measured=case(name,k,n,weights,lock,replay)
        if measured is not None:rows.extend(measured)
        gc.collect();mx.clear_cache();limits.space()
    if replay and store:
        write(PASS/label(name)/(str(band)+'.json'),dict(lock=lock,model=label(name),band=band,results=rows,
                                                     guard=guards.receipt(),disk=limits.record()))
    if replay:
        print('Replicated',label(name),band,len(rows),max((r['max_relative'] for r in rows),default=0.),flush=True)
