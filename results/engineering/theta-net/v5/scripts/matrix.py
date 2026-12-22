# (c) 2026 Vlad-Andrei Pomirleanu
"""Check the entire Cartesian product, including negative capacity records."""
from pathlib import Path
import math
from seal import ROOT,QUAL,CREDIT,ensure,read,sha,require_test,digest
from audit import resource
from evaluate import (FAMILIES,REGISTRY,PREVIOUS,PASS,BANDS,TEST,SCALE,SEEDS,VARIANTS,DET,TOL,
                      group,partition,label,eligible,validate_result,compare_scores)
from contract import fit_path,prior,STORE,V2_LOCK,REUSED
from custody import previous
import train
def results(replay=False):
    lock=require_test()
    old=read(QUAL.parent/'contract.json')
    previous()
    retained={(r['model'],r['seed']):r for r in old['reused']}
    ensure(len(retained)==39,'Previous fit coverage')
    spot=read(ROOT/'results/spot_check.json')
    ensure(spot['lock']==lock and len(spot['records'])==1,'Post-lock score')
    record=spot['records'][0]
    x=read(group('SchurOp-v2-32','aSi',512))['samples'][0]
    ensure(record['prediction']==x['prediction'] and record['selected']==x['selected'] and
           all(record['scores'][k]==x['scores'][k] for k in record['scores']),'Previous prediction')
    previous_regions=read(ROOT/'results/retained_regions.json')
    ensure(previous_regions['lock']==lock and len(previous_regions['records'])==6,'Previous volumes')
    for d in previous_regions['records']:
        ensure(d['prediction']==read(group(d['model'],d['key'],d['sites']))['samples'][0]['prediction']
               if d['model'] in REUSED else d['model']=='SchurOp-v1-16' and
               d['prediction']==read(group('SchurOp-16',d['key'],d['sites']))['samples'][0]['prediction'],'Previous region selection')
        ensure(sum(d['regions'][k]['count'] for k in ('below','above_or_equal'))==d['sites'],'Previous region size')
    for d in [spot,previous_regions]:resource(d['guard'],d['disk'])
    registry=read(ROOT/'results/target_inputs.json')
    ensure(registry['input_reconstructions']==53 and registry['lock']==lock and
           registry['identities']==old['archives']['identities'] and registry['registry']==sha(STORE/'targets/index.json'),
           'All reference identities')
    resource(registry['guard'],registry['disk'])
    manifest=[];ntrain=nsteps=nscore=ntest=nsystem=exclusions=0
    worst=0.;det_changed=changes=0
    for name in FAMILIES:
        selected={}
        for seed in SEEDS:
            if name in PREVIOUS:
                state,_=prior(name,seed)
                row=retained[label(name),seed]
                ensure(row['fit']==sha(fit_path(name,seed)/'fit.json') and
                       state['archive']==row['archive'] and row['selected']==state['selected'],'Retained state hash')
                selected[seed]=row['selected']
                manifest.append(row['fit'])
            else:
                train.load_state(name,seed,lock)
                file=train.directory(name,seed)/'fit.json'
                r=read(file)
                resource(r['guard'],r['disk'])
                selected[seed]=r['selected'];ntrain+=1
                manifest.append(sha(file))
        for band in range(len(BANDS)):
            if replay and name in VARIANTS:
                rep=read(PASS/label(name)/(str(band)+'.json'))
                ensure(rep['lock']==lock and rep['model']==label(name) and rep['band']==band,'Replay identity')
                resource(rep['guard'],rep['disk'])
                expected=[(k,n,s) for k,n in partition(band) if eligible(name,n) for s in SEEDS]
                ensure([(r['key'],r['sites'],r['seed']) for r in rep['results']]==expected,'Complete replay')
                verify=iter(rep['results'])
            for k,n in partition(band):
                p=group(name,k,n);x=read(p)
                if name in VARIANTS:resource(x['guard'],x['disk'])
                validate_result(name,k,n,lock if name in VARIANTS else V2_LOCK,x)
                manifest.append(sha(p))
                if not x['eligible']:
                    exclusions+=len(SEEDS)
                    continue
                meta=read(STORE/'targets/N2'/f'{k}_{n}_0.json')
                ensure(meta['input']==x['input'] and meta['target']==x['target'],'Scoring input')
                for t in x['samples']:
                    ensure(t['selected']==selected[t['seed']],'Selected coefficient hash')
                    nscore+=1;nsteps+=int(t['step'] is not None)
                    ntest+=int(x['test']);nsystem+=int(x['scaling'])
                    if replay and name in VARIANTS:
                        z=next(verify)
                        change=z['prediction']!=t['prediction']
                        err=compare_scores(z['scores'],t['scores'])
                        ensure(change==z['changed'] and err==z['max_relative'],'Recomputed score identity')
                        worst=max(err,worst)
                        changes+=int(change)
                        if name==DET:det_changed+=int(change)
    ensure((ntrain,nscore,nsteps,exclusions)==(18,1227,1221,84),'Locked matrix coverage')
    ensure(worst<TOL and det_changed==0,'Prediction agreement')
    info=dict(fits=ntrain,reused=39,prior_predictions=813,new_predictions=414,families=len(FAMILIES),test_predictions=ntest,scaling_predictions=nsystem,
              predictions=nscore,steps=nsteps,exclusions=exclusions,matrix=digest(manifest))
    if replay:info.update(replayed=414,det_replayed=69,det_changed=det_changed,digest_changes=changes,max_relative=worst)
    return info
