# (c) 2026 Vlad-Andrei Pomirleanu
"""Independent coverage checks. Pool seeds within each case before comparing models."""
from pathlib import Path
import math
import numpy as np
from seal import ROOT,read,sha,write,ensure,CREDIT,require_test,digest
from schur.models import *
from schur.datasets import cases,ORDERS,SPLIT_FILE
from schur.observations import TASKS
from schur.capacity import maximum,storage
from schur import guards
from fitting import SEEDS,STEPS,directory
from checks import receipt,finances,footprint,validate_fit,hexadecimal
import limits
import evaluate
import systems
from targets import TARGETS

TOTAL=ROOT/'results/summary.json'
def mean(values):return math.fsum(values)/len(values)
def sd(values):return float(np.std(values,ddof=1))
def average_rows(rows,keys):
    ensure(len(rows)>0 and all(math.isfinite(r[k]) for r in rows for k in keys),'Metric cells')
    return {k:mean([u[k] for u in rows]) for k in keys}
def measures(task):
    return {'N1':('nll','auprc','trapezoid','top_l','top_fifth','violation_rate'),
            'N2':('potential','force_mae','force_cosine','force_relative','force_rmsd','residual'),
            'N3a':('relative','mae','cosine','rmsd','uncorrected'),
            'N3b':('relative','rmse','mae')}[task]
def table(task,key,n,lock,states):
    path=evaluate.location(task,key,n)
    data=read(path);receipt(data)
    ensure((data['task'],data['source'],data['size'],data['lock'])==(task,key,n,lock),'Scoring manifest')
    ensure(all(hexadecimal(data[k]) for k in ('target','shared','inputs')),'Observation binding')
    if task=='N2' and (key,n) in evaluate.MAP_CASES:
        ensure(data['fields']==sha(evaluate.mapfile(key,n)),'Field binding')
    metrics=measures(task);order=n if key!='R2' else 22
    expected=[name for name in families(task) if evaluate.allowed(name,order,precision_for(name))]
    ensure(sorted(d['name'] for d in data['excluded'])==sorted(set(families(task))-set(expected)),'Memory exclusions')
    ensure(len(data['rows'])==len(expected)*len(SEEDS),'Scored states')
    rows=[]
    for name in expected:
        subset=[r for r in data['rows'] if r['name']==name]
        ensure([r['seed'] for r in subset]==list(SEEDS),'Scored seeds')
        for r in subset:
            ensure(r['state']==states[task,name,r['seed']] and hexadecimal(r['prediction']),'Selected state')
            ensure(r['precision']==precision_for(name),'Prediction precision')
            finances(r['guard'])
            ensure(0<r['forward_active']<limits.RAM and r['forward']>0,'Prediction cost')
            if evaluate.allowed(name,order,r['precision'],True):
                ensure(0<r['step']['active']<limits.RAM and r['step']['seconds']>0,'Update cost')
            scores=r['scores']
            if task in ('N1','N3b'):ensure(scores['pairs']==n*(n-1)//2,'Every unordered pair')
            if task=='N1':
                ensure(scores['triples']==math.comb(n,3) and scores['eligible']>=scores['contacts'],'Triple coverage')
                for k in metrics[1:]:ensure(0<=scores[k]<=1.,'Contact or inequality rate')
            if task=='N2':ensure(0<=scores['residual']<=1.000001 and len(scores['work'][0])==3,'Directional work')
            if task=='N3a' and key=='R2':ensure(n=='all' and scores['graphs']>0 and scores['sites']>=16*scores['graphs'],'Molecular test set')
            if task=='N3b':ensure(scores['channels']==64 and scores['squared_norm']>0,'Full teacher')
        m=[r['scores'] for r in subset]
        summary=average_rows(m,metrics)
        d=dict(author=CREDIT,task=task,source=key,n=m[0]['graphs'] if key=='R2' else n,name=name,scores=summary,
               sd={k:sd([r[k] for r in m]) for k in metrics},forward_ms=mean([r['forward']*1000 for r in subset]),
               active=max(r['forward_active'] for r in subset),preparation_ms=mean([(r['common_seconds']+r['build_seconds'])*1000 for r in subset]))
        if subset[0]['step'] is not None:
            d['step_ms']=mean([r['step']['seconds']*1000 for r in subset])
            d['step_active']=max(r['step']['active'] for r in subset)
        rows.append(d)
    return rows,len(data['rows']),data['guard']['combined_peak']
def read_systems(lock,states):
    out=[];count=0;peak=0;ident={};anchor={}
    for group in systems.GROUPS4:
        for n,name,dt in systems.expected(group):
            p=systems.path_for(name,dt,n)
            t=read(p)
            ensure((t['lock'],t['group'],t['name'],t['dtype'],t['n'])==(lock,group,name,dt,n),'System identity')
            part=dict(author=CREDIT,name=name,n=n,dtype=dt,group=group,status=t['status'],endpoint=t['endpoint'])
            quadratic=name in (DENSE,MIX)
            if quadratic and n>maximum(name,dt):
                ensure(t['status']=='heap' and not t['rows'] and t['limit']==maximum(name,dt) and
                       t['requested']==storage(name,n,dt),'Guarded pair limit')
                out.append(dict(part,limit=t['limit']));continue
            receipt(t);peak=max(peak,t['guard']['combined_peak'])
            same=ident.setdefault(n,t['input'])
            ensure(t['input']==same and t['status']=='measured' and [r['seed'] for r in t['rows']]==list(SEEDS),'Systems rows')
            rows=t['rows'];step=n in ORDERS and (not quadratic or n<=maximum(name,dt,True))
            ensure(step==t['step'],'Timed step coverage')
            for r in rows:
                ensure(r['state']==states['N2',group,r['seed']] and hexadecimal(r['prediction']),'Timed checkpoint')
                for key in (('forward','update') if step else ('forward',)):
                    f=r[key];ensure(f['seconds']>0 and 0<f['active']<limits.RAM and 0<f['combined']<limits.RAM,'Cost record')
                if step:ensure(hexadecimal(r['gradient']),'Gradient digest')
                if name==S16 and n<=4096:ensure(all(k in r['cpu'] for k in ('mlx','torch')),'Fitted parity coverage')
                count+=1
            part.update(samples=len(rows),finite=all(r['finite'] for r in rows),
                        preparation_ms=1000*(t['common']+t['construction']),shared_ms=1000*t['common'],build_ms=1000*t['construction'],
                        forward_ms=mean([r['forward']['seconds']*1000 for r in rows]),
                        forward_sd=sd([r['forward']['seconds']*1000 for r in rows]),
                        active=max(r['forward']['active'] for r in rows),combined=max(r['forward']['combined'] for r in rows))
            if step:
                part.update(finite_gradient=all(r['finite_gradient'] for r in rows),
                    step_ms=mean([r['update']['seconds']*1000 for r in rows]),
                    step_sd=sd([r['update']['seconds']*1000 for r in rows]),
                    step_active=max(r['update']['active'] for r in rows),step_combined=max(r['update']['combined'] for r in rows))
            for k in ('output_ppm','gradient_ppm'):
                if all(k in r for r in rows):part[k]=max(r[k] for r in rows)
            if name==S16 and n<=4096:
                part['parity']={k:max(max(r['cpu'][b][k] for b in ('mlx','torch')) for r in rows)
                                for k in ('loss_output','loss_gradient')}
                part['parity']['projection']=max(r['cpu'][b]['directional']['gradient'] for r in rows for b in ('mlx','torch'))
            out.append(part)
    return out,count,peak
def verify_targets(lock):
    split=read(SPLIT_FILE)
    ensure(split['maximum']<.25 and split['lock']==lock and len(split['groups'])==3,'Chain partitions')
    idx=read(TARGETS/'index.json');receipt(idx)
    ensure(idx['lock']==lock and len(idx['files'])>40,'Target list')
    total=0;entries=set()
    for r in idx['files']:
        p=ROOT/r['path'];v=read(p)
        ensure(sha(p)==r['sha256'] and v['archive']==sha(p.with_suffix('.npz')) and v['lock']==lock,'Reference binding')
        ensure(p not in entries,'Duplicate target');entries.add(p)
        with np.load(p.with_suffix('.npz'),allow_pickle=False) as t:
            from schur.runtime import array_id
            ensure(array_id(t['reference'])==v['target'] and t['input'].item().decode()==v['input'],'Reference value')
            if v['task']=='N2':
                ensure(v['summation']=='binary64' and v['ordered_terms']==v['sites']*(v['sites']-1),'Direct summation')
                total+=v['ordered_terms']
            else:ensure(array_id(t['pairs'])==v['pairs'] and v['teacher']==91027,'Teacher sample')
    ensure(total==idx['ordered_terms'],'Direct term count')
    return total,idx['guard']['combined_peak']
def collect():
    lock=require_test()
    states={};fits=[];data=[];rows=0
    terms,peak=verify_targets(lock)
    for task in TASKS:
        for seed in SEEDS:
            ids=[]
            for name in families(task):
                x=read(directory(task,name,seed)/'fit.json')
                validate_fit(x,task,name,seed,lock)
                ensure(x['archive']==sha(directory(task,name,seed)/'weights.npz'),'Checkpoint integrity')
                states[task,name,seed]=x['selected']
                ids.append((x['exposures'],x['schedule'],digest(x['inputs'])))
                fits.append({k:x[k] for k in ('author','task','model','seed','steps','trainable','validation','selected_step',
                                               'seconds','mean_step_ms','active_peak','precision')})
                peak=max(peak,x['guard']['combined_peak'])
            ensure(len(set(ids))==1,'Matched batches')
        for key,n in cases(task):
            scores,count,mem=table(task,key,n,lock,states)
            data.extend(scores);rows+=count;peak=max(peak,mem)
    costs,measurements,high=read_systems(lock,states)
    peak=max(peak,high)
    steps=sum(r['steps'] for r in fits)
    ensure(len(states)==144 and steps==504000,'Full experiment')
    return dict(author=CREDIT,lock=lock,fits=fits,scores=data,systems=costs,measured_peak=peak,terms=terms,
                updates=steps,selected=len(states),evaluations=rows,timings=measurements)
def finish():
    content=collect()
    if not TOTAL.exists():write(TOTAL,content)
    ensure(content==read(TOTAL),'Frozen summary')
    print('Evidence',content['selected'],content['updates'],content['evaluations'],content['timings'],content['measured_peak'],flush=True)
    return sha(TOTAL)
