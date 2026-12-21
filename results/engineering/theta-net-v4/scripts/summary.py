# (c) 2026 Vlad-Andrei Pomirleanu
"""Aggregate by structure and seed without treating allocation limits as predictions."""
from pathlib import Path
import math,statistics,collections
import numpy as np
from experiments import *
from checks import census
OUT=ROOT/'results/theta_v4_measurements.json'
def tag_key(name,ablation=None):return name if not ablation else name+' / '+ablation
def mean(values):return math.fsum(values)/len(values)
def aggregate(rows):
    if all(r['status']=='bounded allocation' for r in rows):
        return dict(author=CREDIT,status='bounded allocation',limit=rows[0]['ceiling'],requested_bytes=rows[0]['requested_bytes'])
    ensure(len(rows)==3 and all(a['status']=='complete' for a in rows),'Three complete seeds')
    def avg(table):
        names=set.intersection(*(set(d) for d in table))
        entries={k:[a[k]*1. for a in table] for k in sorted(names) if all(type(z[k]) in (int,float,bool) for z in table)}
        return {k:mean(v) for k,v in entries.items()},{k:statistics.stdev(v) for k,v in entries.items()}
    avg_score,sd=avg([a['metrics'] for a in rows])
    clock,sd_time=avg([a['clock'] for a in rows])
    data=dict(author=CREDIT,status='complete',mean=avg_score,sd=sd,time=clock,sd_time=sd_time)
    if 'g' in rows[0]['metrics']:
        data.update(g=np.mean([v['metrics']['g'] for v in rows],axis=0).tolist(),
                    reference_g=rows[0]['metrics']['reference_g'])
    return data
def collect():
    checks=validate_all()
    q=read(QUAL)
    cases0={};fits=[];guards0=[q['guard']];storage=[q['storage']]
    for tag in TASKS:
        for name in FAMILIES:
            for seed in SEEDS:
                v=read(folder(tag,name,seed)/'fit.json')
                fits.append(dict(author=CREDIT,**{k:v[k] for k in ['task','model','seed','steps','seconds','limit','seen_rows','selected_step','initial_validation','validation']}))
                guards0.append(v['guard']);storage.append(v['storage'])
        for slug,_ in cases(tag):
            d=read(TRIALS/tag/(slug+'.json'))
            guards0.append(d['guard']);storage.append(d['storage'])
            groups=defaultdict(list)
            for r in d['rows']:groups[tag_key(r['model'],r['ablation'])].append(r)
            case=tag+'/'+slug
            n=d.get('sites') or int(np.median(d['sizes']))
            cases0[case]=dict(author=CREDIT,task=tag,slug=slug,sites=n,geometric=d['geometric']['metrics'],coordinates=d['coordinates']['file'],models={key:aggregate(rows) for key,rows in groups.items()})
            if 'sizes' in d:cases0[case].update(records=d['records'],unique=d['unique_inputs'],orders=[min(d['sizes']),max(d['sizes'])])
    m=read(MEASURES/'million.json')
    guards0.append(m['guard']);storage.append(m['storage'])
    steps={}
    for name in (THETA,EQUI,VECTOR,GEO):
        items=[r for r in m['updates'] if r['model']==name]
        steps[name]=dict(author=CREDIT,seconds=mean([r['step_s'] for r in items]),sd=statistics.stdev([r['step_s'] for r in items]),
            max_active=max(r['active'] for r in items),max_combined=max(r['combined']['combined_peak'] for r in items),
            inclusive=mean([r['end_to_end_s'] for r in items]),minimum_live_blocks=min(r['live_blocks'] for r in items))
    series=read(TRIALS/'families.json')
    def metric(case,field):return cases0[case]['models'][THETA]['mean'][field]
    thresholds={}
    def gate(k,v,s,target):
        passed={'<':v<target,'>':v>target,'<=':v<=target,'>=':v>=target,'=':v==target}[s]
        thresholds[k]=dict(value=v,comparison=s,threshold=target,passed=bool(passed))
    gate('Sequence identity',series['maximum'],'<',.30)
    for k in ('M1-Polymer','M1-AllAtom'):
        gate(k+' reflection',mean([metric(key,'reflected') for key,v in cases0.items() if v['task']==k]),'<',.20)
    gate('R1 reflection',metric('R1/continuity','reflected'),'<',.20)
    gate('R1 grouped hits',metric('R1/continuity','hits'),'>',0.)
    gate('R2 bond MAE',metric('R2/continuity','bond_mae'),'<',.012)
    gate('Device bytes per real step',steps[THETA]['max_active'],'<=',2500000000)
    gate('Populated blocks',steps[THETA]['minimum_live_blocks'],'=',182)
    gate('Unit checks',q['unit_count'],'>=',2000)
    gate('Rejections',len(q['corruptions']),'>=',325)
    gate('Cross-system relative error',max([max(row['output'],row['gradient']) for row in q['parity']]+[max(v) for v in q['maxima'].values()]),'<',1.e-5)
    gate('Tile changes',q['tile_errors'],'=',0)
    gate('Reference changes',sum(val['changed'] for val in q['scramble'].values()),'=',0)
    gate('Independent tangent columns',q['rank']['sum'],'>',10048)
    gate('Budget overrun count',sum(v['seconds']>v['limit'] for v in fits),'=',0)
    gate('Combined peak bytes',max(v['combined_peak'] for v in guards0),'<=',9250000000)
    gate('Offline attempts',sum(v['denied'] for v in guards0),'=',0)
    return dict(author=CREDIT,lock=sha(LOCK),series=series,cases=cases0,tests=checks,fits=fits,steps=steps,thresholds=thresholds,
        minimum_free=min(a['free'] for a in storage),workspace_high=max(a['workspace'] for a in storage),
        controls=census(),phase1=sha(QUAL),heap={k:q['heaps'][k]['n'] for k in PAIRS})
def summarize(replay=False):
    a=collect()
    if replay:ensure(canonical(a)==canonical(read(OUT)),'Reported aggregates')
    else:record(OUT,a)
    print('Reported',len(a['fits']),'fits and',a['tests'],'case tables',flush=True)
    return a
