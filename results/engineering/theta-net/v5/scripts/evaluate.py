# (c) 2026 Vlad-Andrei Pomirleanu
"""Synchronized forward scores and disposable supervised steps for the six new variants."""
from time import perf_counter
import math,gc,functools
import numpy as np
from scipy.spatial import cKDTree
import mlx.core as mx
import limits,train
from custody import V2
from seal import ROOT,CREDIT,write,save,read,sha,ensure,require_test,digest
from contract import REUSED,DISPLAY,label,V2_LOCK
from fitting import SEEDS,rate,checksum,AdamW,active
from schur.datasets import heldout,scaling,cases,ORDERS
from schur.metrics import physical_scores
from schur.runtime import fp,ix,array_id,sync,lib
from schur import guards
from v3.geometry import VARIANTS,DET,MAIN,WIDE
from v3.operator import compiled
from v3.stream import streamed
from probe import geometry,forward,conservation
DENSE,MIX,VECTOR='Dense-TriMul','Pairmixer','PaiNN'
PRIOR_WIDE='SchurOp-v2-32'
FAMILIES=REUSED+VARIANTS
PREVIOUS=REUSED
TEST=tuple(cases('N2'))
SCALE=tuple(('scan' if n==1048576 else 'aSi',n) for n in ORDERS)
REGISTRY=tuple(sorted(set(TEST+SCALE),key=lambda p:(p[1],p[0])))
FIGURES=('SchurOp-16',PRIOR_WIDE,VECTOR,WIDE)
VOLUMES=(('7K00',142090),('scan',1048576))
OUT=ROOT/'results/evaluation'
PLOTS=ROOT/'results/predictions'
PASS=ROOT/'results/replay'
TOL=2.e-6
BANDS=((0,32768),(32768,142090),(142090,262144),(262144,1048576))

def folder(name,kind):return (V2 if name in REUSED else ROOT)/'results'/kind/label(name)
def group(name,key,n):return folder(name,'evaluation')/(key+'_'+str(n)+'.json')
def preview(name,key,n):return folder(name,'predictions')/(key+'_'+str(n)+'.npz')
HEAP=8_000_000_000//16384*16384
def storage(name,n,precision,step=False):
    row=(n+7)//8*8
    units=4 if precision=='fp32' else 2
    count=8 if step else 3 if name==DENSE else 2
    page=lambda value:(value+16383)//16384*16384
    return count*page(row*row*32*units)+page(row*128*32*8*units)
@functools.lru_cache(None)
def maximum(name,precision,step=False):
    n=16
    while storage(name,n+8,precision,step)<=HEAP:n+=8
    return n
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
    ensure(name in VARIANTS,'No prior fits in the worker')
    return [train.load_state(name,s,lock) for s in SEEDS]
def begin_measure():
    sync();mx.reset_peak_memory();guards.begin()
    return perf_counter()
def stop_measure(t):
    sync()
    elapsed=(perf_counter()-t)*1000.
    peak=active();device,combined=guards.current()
    return dict(author=CREDIT,ms=elapsed,active=peak,with_cache=device,combined=combined)

def one_update(name,d,w,ref):
    z,c=d
    opt=AdamW(w.copy())
    gold=mx.array(z.target(ref)) if c is not None else None
    t=begin_measure()
    if c is None:value,g=streamed(z,w,ref)
    else:value,g=compiled(name,z.n,'step')(w,c,gold)
    norm=opt.step(g,rate(1,4000))
    mx.eval(opt.w,opt.m,opt.v,norm,value)
    row=stop_measure(t)
    ensure(np.isfinite([float(value),float(norm)]).all() and float(norm)>0. and set(g)==set(w),'Live supervised step')
    ensure(checksum(opt.w)!=checksum(w),'Actual parameter change')
    return dict(row,loss=float(value),gradient_squared=float(norm),updated_scalars=sum(v.size for v in g.values()),
                retained=False,updated=checksum(opt.w))
def masks(o):
    x=o.x.astype('d')
    if o.name.startswith('scan_'):
        r=cKDTree(x).query(x,2,workers=6)[0][:,1]
        cut=.4
    else:
        r=np.linalg.norm(x-x.mean(0),axis=1)
        cut=float(np.quantile(r,.75))
    return r<cut,dict(author=CREDIT,minimum=float(r.min()),median=float(np.median(r)),maximum=float(r.max()),cut=cut)
def by_region(p,ref,mask):
    def part(b):
        return dict(author=CREDIT,count=int(b.sum()),**physical_scores(p[b],ref[b]))
    return dict(author=CREDIT,below=part(mask),above_or_equal=part(~mask))
def archived_regions():
    lock=require_test()
    rows=[]
    for key,n in VOLUMES:
        e=heldout('N2',key,n) if (key,n) in TEST else scaling(n)
        mask,stat=masks(e.obs)
        for name in FIGURES:
            if name not in REUSED:continue
            path=preview(name,key,n);h=read(group(name,key,n))
            ensure(sha(path)==h['field_archive'] and h['samples'][0]['seed']==13,'Retained volume')
            with np.load(path,allow_pickle=False) as t:p=t['prediction']
            ensure(array_id(p)==h['samples'][0]['prediction'],'Retained volume checksum')
            rows.append(dict(author=CREDIT,model=label(name),key=key,sites=n,seed=13,stat=stat,
                             regions=by_region(p,e.ref,mask),prediction=array_id(p)))
    return dict(lock=lock,records=rows)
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
    if (o.name.split('_')[0],n) in VOLUMES:
        mask,stat=masks(o)
        for row,v in zip(rows,values):
            row['stat']=stat
            row['regions']=by_region(v,e.ref,mask)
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
        if (key,n) in VOLUMES and name in VARIANTS:
            ensure(sum(r['regions'][k]['count'] for k in ('below','above_or_equal'))==n,'Resolved volumes')
        for d in (r['forward'],r['step']):
            if d is not None:ensure(0<d['active']<guards.STOP and 0<d['combined']<guards.STOP,'Memory accounting')
    if (key,n) in VOLUMES and name in FIGURES:
        path=preview(name,key,n)
        ensure(sha(path)==x['field_archive'],'Field selection')
        with np.load(path,allow_pickle=False) as t:
            ensure(set(t.files)=={'prediction'} and array_id(t['prediction'])==x['samples'][0]['prediction'],'Field data')
def case(name,key,n,weights,lock,replay):
    ensure(name in VARIANTS and (key,n) in REGISTRY,'Selected evaluation')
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
            if 'regions' in y:
                ensure(x['stat']==y['stat'],'Regional grouping')
                for k in ('below','above_or_equal'):
                    compare_scores(x['regions'][k],y['regions'][k])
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
    ensure(name in VARIANTS and 0<=band<len(BANDS),'Registered worker')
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
