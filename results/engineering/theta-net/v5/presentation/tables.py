# (c) 2026 Vlad-Andrei Pomirleanu
"""Direct tabulation without interpolating exclusions or averaging unequal sets."""
import io,csv,statistics as stat
from functools import lru_cache
import numpy as np
from seal import ROOT,CREDIT,ensure,read,sha,require_test
from contract import STORE,REUSED,fit_path
from evaluate import (FAMILIES,REGISTRY,TEST,SCALE,SEEDS,group,preview,label,heldout,scaling,eligible,
                      VARIANTS,VOLUMES,FIGURES)
import train,fitting
KEYS=('potential','force_relative','force_mae','force_cosine','force_rmsd','conservation')
def csv_data():
    require_test()
    s=io.StringIO()
    out=csv.writer(s,lineterminator='\n')
    out.writerow(['author','model','system','sites','seed','test','scaling','status','validation','selected_step',
                  *KEYS,'preparation_ms','forward_ms','prep_plus_forward_ms','step_ms','forward_active_bytes',
                  'step_active_bytes','forward_combined_bytes','step_combined_bytes','prediction_sha256','selected_sha256'])
    for name in FAMILIES:
        for key,n in REGISTRY:
            record=read(group(name,key,n))
            for i,seed in enumerate(SEEDS):
                state=fit(name,seed)
                status='measured' if record['step_eligible'] else 'step exceeds heap' if record['eligible'] else 'exceeds heap'
                fields=[CREDIT,label(name),key,n,seed,int(record['test']),int(record['scaling']),status,
                        state['repeat_validation'],state['selected_step']]
                if not record['eligible']:
                    out.writerow(fields+['']*15+[state['selected']])
                    continue
                x=record['samples'][i];fw=x['forward'];step=x['step'] or {}
                out.writerow(fields+[x['scores'].get(k) for k in KEYS]+[record['preparation']['ms'],fw['ms'],
                    x['prep_plus_forward_ms'],step.get('ms'),fw['active'],step.get('active'),fw['combined'],
                    step.get('combined'),x['prediction'],x['selected']])
    return s.getvalue().encode()
@lru_cache(None)
def fit(name,seed):
    path=fit_path(name,seed) if name in REUSED else train.directory(name,seed)
    return read(path/'fit.json')
def bucket(x,k):
    if k in KEYS:return x['scores'][k]
    if k=='forward':return x['forward']['ms']
    if k=='step':return x['step']['ms'] if x['step'] else None
    if k=='pipeline':return x['prep_plus_forward_ms']
    if k=='prep':return x['prep_plus_forward_ms']-x['forward']['ms']
    if k in ('combined','active'):return max(x['forward'][k],(x['step'] or {}).get(k,0))/1.e6
    raise KeyError(k)
class Book:
    def __init__(self):
        require_test()
        self.cases={(name,k,n):read(group(name,k,n))['samples'] for name in FAMILIES for k,n in REGISTRY}
    def trace(self,name):
        return np.mean([[p['validation'] for p in fit(name,s)['trace']] for s in SEEDS],axis=0)
    def val(self,name):
        return stat.mean(fit(name,s)['repeat_validation'] for s in SEEDS)
    def by_seed(self,name,k,selected):
        groups=[self.cases[name,*key] for key in selected]
        if not groups or not all(groups):return []
        return [stat.mean(bucket(a[i],k) for a in groups) for i in range(3)]
    def error(self,name,k,n):
        values=self.by_seed(name,k,[p for p in TEST if p[1]==n] if n!=1048576 else [SCALE[-1]])
        return stat.mean(values) if values else None
    def system(self,name,k,n):
        key='scan' if n==1048576 else 'aSi'
        values=[bucket(x,k) for x in self.cases[name,key,n]]
        return stat.median(values) if values and values[0] is not None else None
    def region(self,name,key,n):
        if name in VARIANTS:
            row=self.cases[name,key,n][0]
        else:
            previous=read(ROOT/'results/retained_regions.json')
            row=next(x for x in previous['records'] if x['key']==key and x['sites']==n and x['model']==label(name))
        ensure(row['seed']==13,'Regional pairing')
        return row['regions']
    def specimen(self,key,n):
        e=heldout('N2',key,n) if (key,n) in TEST else scaling(n)
        values={}
        for name in FIGURES:
            with np.load(preview(name,key,n),allow_pickle=False) as t:values[name]=t['prediction']
        return e.obs.x,e.ref,values

def regions_csv():
    book=Book()
    s=io.StringIO()
    out=csv.writer(s,lineterminator='\n')
    out.writerow(['author','model','system','sites','seed','group','cut','count',*KEYS[:-1]])
    for key,n in VOLUMES:
        retained=read(ROOT/'results/retained_regions.json')
        sources=[r for r in retained['records'] if r['key']==key]
        for name in VARIANTS:
            for r in book.cases[name,key,n]:
                sources.append(dict(r,model=name))
        for r in sources:
            for group in ('below','above_or_equal'):
                q=r['regions'][group]
                out.writerow([CREDIT,r['model'],key,n,r['seed'],group,r['stat']['cut'],q['count'],*[q[k] for k in KEYS[:-1]]])
    return s.getvalue().encode()
