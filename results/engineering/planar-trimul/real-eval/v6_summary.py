"""© 2026 Vlad-Andrei Pomirleanu. Equal-target summaries and paired intervals."""
import json
from pathlib import Path
from decimal import Decimal
import numpy as np
from fold_summary import metrics,tags

base=Path('results')


def read(name):
    return json.loads((base/(name+'.json')).read_text())


def gather():
    ledger=read('modal_ledger')
    runs=[j for j in ledger['jobs'] if j['phase']==6]
    data={'audit':{},'fb':{},'fold':{},'bench':{}}
    for j in runs:
        folder=base/j['label']
        mode=json.loads((folder/'request.json').read_text())['spec']['mode']
        if mode not in data:
            continue
        for path in (folder/'out').glob('*.json'):
            d=json.loads(path.read_text())
            if mode=='bench':
                group=data[mode].setdefault(j['gpu'],[])
                if 'recover' in json.loads((folder/'request.json').read_text())['spec']:
                    for replay in d:
                        orig=next(x for x in group if x.get('method')==replay['method'] and x['n']==replay['n'])
                        assert orig['fp32_error']=='OOM'
                        if isinstance(replay.get('fp32_error'),float):
                            assert orig['seed']==replay['seed'] and replay['peel']['finite']
                            orig['fp32_error']=replay['fp32_error']
                            orig['streamed']=True
                else:
                    group.extend(d)
            elif mode=='fold':
                data[mode].setdefault(path.stem,{}).update(d)
            else:
                data[mode][path.stem]=d
    return data


def aggregate(data):
    out={}
    for b in (32,64):
        for r in (12,16,24):
            for name in ['g1','g8','hankel','w20_1','w20_2','w24_1','w24_2']:
                samples={}
                for tag,rec in data['audit'].items():
                    if not rec['far'][str(b)]:
                        continue
                    table={(i,s,t):err for i,s,bb,rr,t,err,_ in rec['rows'] if bb==b and rr==r}
                    if not all((47,s,name) in table for s in ('in','out')):
                        continue
                    vals=np.array([[table[i,s,'hankel' if name[0]=='w' and i<int(name[1:3]) else name]
                                    for s in ('in','out')] for i in range(48)])
                    samples[tag]=[vals[:24].mean(),vals[24:].mean(),vals.mean()]
                if samples:
                    out[f'{b}/{r}/{name}']=dict(per_target=samples,mean=np.mean(list(samples.values()),0).tolist())
    return out


def attention(data):
    out={}
    for tag,d in data['fb'].items():
        for i,side,row in d['rows']:
            for key,stats in row.items():
                group=out.setdefault(side+'_'+key,dict(errors=[],bad=0,invalid=0))
                group['bad']+=stats['nonpositive']
                if stats['error'] is None:
                    group['invalid']+=1
                else:
                    group['errors'].append(stats['error'])
    for row in out.values():
        vals=row.pop('errors')
        row.update(n=len(vals),mean=np.mean(vals) if vals else None,median=np.median(vals) if vals else None)
    return out


def folding(raw):
    stats={}
    names=sorted({v['arm'] for v in raw.values()})
    for arm in names:
        keys=[t for t in tags if all(f'{t}_{arm}_{i}' in raw for i in range(5))]
        if not keys:
            continue
        stats[arm]={}
        for field in metrics:
            def array(method):
                return np.array([[raw[f'{tag}_{method}_{draw}'][field] for draw in range(5)] for tag in keys],float)
            y,x=array(arm),array('stock_dense')
            keep=np.isfinite(y+x).all(1)
            if field!='helix':
                assert keep.all()
            if not keep.any():
                continue
            d=y[keep]-x[keep]
            rng=np.random.default_rng(20261217)
            idx=rng.integers(len(d),size=(20000,len(d),1))
            draw=rng.integers(5,size=(20000,len(d),5))
            boot=d[idx,draw].mean((1,2))
            stats[arm][field]=dict(mean=float(y[keep].mean()),delta=float(d.mean()),ci95=np.quantile(boot,[.025,.975]).tolist(),
                n=d.size,positive=int((d>0).sum()),total=float(y[keep].sum()),
                per_target={tag:float(v.mean()) for tag,v in zip(keys,y) if np.isfinite(v).all()})
    return stats


if __name__=='__main__':
    data=gather()
    raw=read('phase2_folding')['draws']
    if (base/'v6_scores.json').exists():
        raw.update(read('v6_scores'))
    out=dict(arms=folding(raw),audit=aggregate(data),attention=attention(data),bench=data['bench'])
    (base/'v6_summary.json').write_text(json.dumps(out,indent=2,allow_nan=False))
    print(len(out['audit']),len(out['attention']),list(out['arms']),list(out['bench']))
