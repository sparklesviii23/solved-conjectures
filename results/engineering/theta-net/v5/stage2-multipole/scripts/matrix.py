# (c) 2026 Vlad-Andrei Pomirleanu
"""Check the entire Cartesian product, including negative capacity records."""
from pathlib import Path
import math
from seal import ROOT,QUAL,CREDIT,ensure,read,sha,require_test,digest
from audit import resource
from evaluate import (FAMILIES,REGISTRY,PREVIOUS,PASS,BANDS,TEST,SCALE,SEEDS,VARIANTS,DET,TOL,
                      group,partition,label,eligible,validate_result,compare_scores)
from contract import fit_row,STORE,archives,PRIMARY
import train
def results(replay=False):
    lock=require_test()
    old=read(QUAL.parent/'contract.json')
    for row in old['reused']:
        check=fit_row(row['model'],row['seed'])
        ensure(all(v==row[k] for k,v in check.items()),'Retained state hash')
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
                selected[seed]=fit_row(name,seed)['selected']
            else:
                train.load_state(name,seed,lock)
                file=train.directory(name,seed)/'fit.json'
                r=read(file)
                resource(r['guard'],r['disk'])
                selected[seed]=r['selected'];ntrain+=1
                manifest.append(sha(file))
        for band in range(len(BANDS)):
            if replay:
                rep=read(PASS/label(name)/(str(band)+'.json'))
                ensure(rep['lock']==lock and rep['model']==label(name) and rep['band']==band,'Replay identity')
                resource(rep['guard'],rep['disk'])
                expected=[(k,n,s) for k,n in partition(band) if eligible(name,n) for s in SEEDS]
                ensure([(r['key'],r['sites'],r['seed']) for r in rep['results']]==expected,'Complete replay')
                verify=iter(rep['results'])
            for k,n in partition(band):
                p=group(name,k,n);x=read(p)
                resource(x['guard'],x['disk'])
                validate_result(name,k,n,lock,x)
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
                    if replay:
                        z=next(verify)
                        change=z['prediction']!=t['prediction']
                        err=compare_scores(z['scores'],t['scores'])
                        ensure(change==z['changed'] and err==z['max_relative'],'Recomputed score identity')
                        worst=max(err,worst)
                        changes+=int(change)
                        if name==DET:det_changed+=int(change)
    ensure((ntrain,nscore,nsteps,exclusions)==(18,813,807,84),'Locked matrix coverage')
    ensure(worst<TOL and det_changed==0,'Prediction agreement')
    info=dict(fits=ntrain,reused=36,families=len(FAMILIES),test_predictions=ntest,scaling_predictions=nsystem,
              predictions=nscore,steps=nsteps,exclusions=exclusions,matrix=digest(manifest))
    if replay:info.update(det_changed=det_changed,digest_changes=changes,max_relative=worst)
    return info
