# (c) 2026 Vlad-Andrei Pomirleanu
"""Verification of enrollment, resource receipts and actual parameter states."""
from pathlib import Path
import math
import json
import sys
import hashlib
import numpy as np
from seal import ROOT,ensure,CREDIT,write,save,read,sha,require_test,digest,canonical,QUAL,LOCK,implementation
import limits
import fitting
import audit
from registration import check,controls,validate_contract,WIDTHS,PARITY_LIMIT
from schur.datasets import ORDERS,cases,development,SPLIT_FILE
from schur.observations import TASKS,pair_task
from schur.models import *
from schur.capacity import maximum,HEAP
from schur import guards

PHASE=QUAL.parent
PARTS=('heap','isolation','comparisons','projected','batches','audit')
def finances(x):
    ensure(x['author']==CREDIT and x['denied']==0 and x['offline'] and x['charge_usd']==0,'Local boundary')
    ensure(0<x['rss_peak']<=x['combined_peak']<x['stop']<=x['limit']==limits.RAM,'Memory charge')
    ensure(x['checks']>0 and x['active_with_cache_peak']<=x['combined_peak'],'Device accounting')
def footprint(x):
    ensure(x['author']==CREDIT and 0<x['workspace']<=limits.DISK and x['data']==0 and x['free']>=limits.FLOOR,'Disk charge')
def receipt(x):
    finances(x['guard'])
    if 'disk' in x:footprint(x['disk'])
def unit(key):
    ensure(key in PARTS and not LOCK.exists(),'Qualification closed')
    check()
    if key=='heap':
        from schur.capacity import probe_all
        result=probe_all()
    elif key=='audit':
        result=dict(author=CREDIT,static=audit.static_checks(),negative=audit.corruptions(),guard=guards.receipt())
    else:
        import numeric
        result={'comparisons':numeric.comparisons,'projected':numeric.projected,'batches':numeric.row_batches,
                'isolation':numeric.isolation}[key]()
    receipt(result)
    write(PHASE/(key+'.json'),dict(result,implementation=implementation()))
    print('Completed',key,result['guard']['combined_peak'],flush=True)
def summary():
    import numeric
    check()
    base=implementation()
    rows={};files={};peak=0
    for part in PARTS:
        path=PHASE/(part+'.json')
        x=read(path);receipt(x)
        ensure(x['author']==CREDIT and x['implementation']==base,'Changed qualification source')
        peak=max(peak,x['guard']['combined_peak']);rows[part]=x;files[part]=sha(path)
    a=rows['audit'];neg=a['negative'];labels=neg['labels']
    ensure(neg['rejected']==len(labels)==len(set(labels)) and len(labels)>=250,'Unique labels')
    ensure(neg==audit.corruptions() and a['static']==audit.static_checks(),'Static or corruption coverage')
    heap=rows['heap']['measurements']
    ensure(len(heap)==12,'Physical allocation coverage')
    for name in (DENSE,MIX):
        for dt in ('fp32','fp16','bf16'):
            end=maximum(name,dt)
            pair=[r for r in heap if r['name']==name and r['dtype']==dt]
            ensure([(r['n'],r['heap'],r['success']) for r in pair]==[(end,HEAP,True),(end+1,HEAP,False)],'Heap edge')
    z=rows['isolation']
    ensure(len(z['scramble'])==60 and not any(r['scramble_bits'] for r in z['scramble']),'Coordinates')
    ensure(z['metrics']['force']<1.e-8 and len(z['metrics']['rank'])==6,'Score operators')
    for task in TASKS:
        subset=[r for r in z['models'] if r['task']==task]
        ensure([r['model'] for r in subset]==list(families(task)),'Model coverage')
        ensure(len({r['batch'] for r in subset})==len({r['request'] for r in subset})==1,'Common data')
        for r in subset:
            audit.validate_number(task,r['model'],r['parameters'],r['controls'])
            ensure(r['raw_ppm']==0.,'Raw tensor')
    b=rows['comparisons'];count=0;worst=0.
    ensure([(r['task'],r['name'],r['n']) for r in b['rows']]==list(numeric.cases_cpu()),'Unit test grid')
    ensure(b['widths']==list(WIDTHS) and b['tile_bits']==b['inverse_bits']==0,'Width drift')
    for i,r in enumerate(b['rows']):
        ensure(r['index']==i and r['tile_bits']==r['inverse_bits']==0 and r['triangle']<4.,'Restricted product')
        ensure([t['backend'] for t in r['tests']]==['metal','mlx','torch'],'Backends')
        for t in r['tests']:
            worst=max(worst,t['output'],t['gradient']);count+=1
    ensure(count==b['count'] and count>=1200 and worst<PARITY_LIMIT,'Deterministic parity')
    proj=rows['projected']['rows']
    ensure(len(proj)==32 and len({(r['task'],r['backend'],r['updates'],r['linear']) for r in proj})==32,'Projection grid')
    other=max(max(r['output'],r['gradient']) for r in proj)
    ensure(other<PARITY_LIMIT and len(rows['projected']['repeated_fit'])==8,'Independent validation parity')
    slices=rows['batches']['rows']
    ensure(len(slices)==9 and max(max(r['output'],r['gradient']) for r in slices)<5.,'Row batches')
    return {'author':CREDIT,'implementation':base,'files':files,'pass':True,'unit_tests':count,
            'maximum_core_ppm':worst,'maximum_validation_ppm':other,'combined_peak':peak,'tile_bits':0,'coordinate_bits':0,
            'corruptions':len(labels),'unique':True,'dense_threshold':0,'base':0,'enrolled_cases':len(b['rows'])}
def qualification(x):ensure(x==summary(),'Qualification binding')
def complete():
    ensure(not LOCK.exists() and not QUAL.exists(),'Prior enrollment')
    value=summary();write(QUAL,value);qualification(read(QUAL))
    print('Precheck passed',canonical(value),flush=True)

def hexadecimal(x):return isinstance(x,str) and len(x)==64 and all(t in '0123456789abcdef' for t in x)
def validate_fit(data,task,name,seed,lock):
    receipt(data)
    validate_contract(data['contract'],task,name)
    ensure(data['task']==task and data['model']==name and data['seed']==seed and data['lock']==lock,'Fit identity')
    count=fitting.STEPS[task];interval=fitting.INTERVAL
    ensure(data['steps']==count and data['precision']==precision_for(name),'Update count')
    audit.validate_number(task,name,data['trainable'],data['contract']['controls'])
    for key in ('initial','selected','final','schedule','exposures','archive'):ensure(hexadecimal(data[key]),'State identifier')
    ensure(data['initial']!=data['final'] and data['seconds']>0 and 0<data['active_peak']<limits.RAM,'Training extent')
    trace=data['trace']
    ensure([r['step'] for r in trace]==list(range(0,count+1,interval)),'Validation intervals')
    for r in trace:
        ensure(math.isfinite(r['validation']) and r['author']==CREDIT,'Validation loss')
        if r['step']:
            ensure(r['learning_rate']==fitting.rate(r['step'],count) and math.isfinite(r['training']) and r['gradient_rms']>0,
                   'Schedule and gradients')
    ensure(sum(u['count'] for u in data['groups'].values())==count,'Update coverage')
    pick=min(trace,key=lambda t:t['validation'])
    ensure(data['selected_step']==pick['step'] and data['validation']==pick['validation'],'Validation selection')
    ensure(abs(data['repeat_validation']-pick['validation'])<=5.e-6*max(1.,pick['validation']),'Restored loss')
def exposures(task,seed,train,marks):
    from schur.observations import seed_id
    from targets import uniform_pairs
    schedule=fitting.sequence(task,train,seed)
    h=hashlib.sha256(canonical([task,marks,seed,schedule]).encode())
    for i,(j,draw) in enumerate(schedule,1):
        e=train[j];n=len(e.obs)
        if task=='N1':
            p=uniform_pairs(n,min(n*(n-1)//2,fitting.QUERIES),draw);h.update(memoryview(p).cast('B'))
        if task=='N3b':
            q=np.random.default_rng(draw).choice(len(e.pairs),fitting.QUERIES,replace=False)
            h.update(memoryview(e.pairs[q]).cast('B'))
        h.update(np.float64(fitting.rate(i,len(schedule))).tobytes())
    return digest(schedule),h.hexdigest()
def matched(task,restore=True):
    lock=require_test()
    train=list(development(task,'train'));validation=list(development(task,'val'))
    marks=dict(author=CREDIT,train=digest([e.mark() for e in train]),validation=digest([e.mark() for e in validation]),
               examples=len(train),checks=len(validation))
    schedules={s:exposures(task,s,train,marks) for s in fitting.SEEDS}
    n=0
    for name in families(task):
        if restore:
            views=fitting.prepare(task,name,validation)
            val=[(v,*fitting.requests(e,v)[:2]) for e,v in zip(validation,views)]
        for seed in fitting.SEEDS:
            data=read(fitting.directory(task,name,seed)/'fit.json')
            validate_fit(data,task,name,seed,lock)
            ensure(data['inputs']==marks and (data['schedule'],data['exposures'])==schedules[seed],'Identical minibatches and rates')
            ensure(data['initial']==fitting.checksum(start(name,task,seed)),'Initial state')
            weights=fitting.load(task,name,seed,lock)
            if restore:
                loss=fitting.validate(val,weights,precision_for(name))
                ensure(abs(loss-data['validation'])<=5.e-6*max(1.,loss),'Validation replay')
            n+=data['steps']
            del weights
        if restore:del val,views
        mx.clear_cache()
    print('Matched updates',task,n,flush=True)
    return dict(author=CREDIT,task=task,count=n,examples=marks,matched=schedules)
