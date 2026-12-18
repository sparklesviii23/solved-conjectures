"""Aggregate complete runs. Vlad-Andrei Pomirleanu."""
import os,json,re
from pathlib import Path
import numpy as np
from itertools import product
root=Path(os.environ['R'])/'results'
res=Path('results')
def read(key,folder=res):
 return json.loads((folder/(key+'.json')).read_text())
def write(key,value):
 (res/(key+'.json')).write_text(json.dumps(value,indent=2,allow_nan=False))
spec=read('design')
seedlist=spec['seeds']
names=spec['models']
frozen={}
for key,old,new,seeds in [('bench_ab','GMT-Full','GMT-v1',[0]),('bmh_ab','BMH-Full','BMH-Net',seedlist),('kbc_ab','KBC-Full','KBC-Net',seedlist)]:
 for seed in seeds:
  entry=read(key,root)[old if new=='GMT-v1' else f'{old}/seed{seed}']
  frozen[f'M4_A_{new}_{seed}']=dict(rows=entry['rows'],params=entry['params'],peak_mib=entry['train']['peak_train_mb'],steps=entry['train']['steps'],seconds=entry['train']['train_seconds'],source=key+'.json')
for key,old,new in [('falsifier','GMT-Full','GMT-v1'),('bmh_falsifier','BMH-Full','BMH-Net'),('kbc_falsifier','KBC-Full','KBC-Net')]:
 entry=read(key,root)[old]
 frozen[f'M4_D_{new}_0']=dict(rows=[{k:entry['test'][k] for k in ('dist','sq')}],params=entry.get('params'),seconds=entry['train']['train_seconds'],steps=entry['train']['steps'],peak_mib=entry['train']['peak_train_mb'],source=key+'.json')
write('frozen',frozen)
def stats(a):
 return dict(values=a,mean=float(np.mean(a)),sd=float(np.std(a,ddof=1)) if len(a)>1 else None)
def collect():
 out={}
 for chip,task in product(('M4','L4'),('A','D','R1','R2')):
  if chip=='M4' and task.startswith('R'):continue
  group={}
  for model in names+(['GMT-v1','BMH-Net'] if chip=='M4' else []):
   entries=[]
   for seed in seedlist:
    k=f'{chip}_{task}_{model}_{seed}'
    if k in frozen:d=frozen[k]
    elif (res/(k+'.json')).exists():d=read(k)
    else:continue
    rows=d['rows']
    assert d.get('seconds',spec['budgets'][task])>=spec['budgets'][task]
    if 'source' not in d:
     count=spec['splits'][task]['test']['count'] if task in ('A','D') else read('public')['splits'][task]['counts']['test']
     assert len(rows)==count
    entry={key:d[key] for key in ['peak_mib','steps','seconds'] if key in d}
    for metric in ('rmsd','agreement','contacts','overlap','mae','bond','tm','latency_ms','dist','sq'):
     if metric not in rows[0] or task=='D' and metric not in ('dist','sq'):continue
     value=[r[metric] for r in rows if metric!='latency_ms' or task!='A' or r['N']==256]
     entry[metric]=float(np.mean(value))*(100 if metric=='overlap' else 1)
    if task=='R1':entry['contacts']=sum(r['hits'] for r in rows)/sum(r['pairs'] for r in rows)
    entries.append((seed,entry,d.get('source',k+'.json'),d.get('params')))
   if not entries:continue
   g=dict(seeds=[e[0] for e in entries],sources=[e[2] for e in entries],params=entries[0][-1])
   g.update({key:stats([e[1][key] for e in entries]) for key in set.intersection(*(set(e[1]) for e in entries))})
   group[model]=g
  if task=='D' and 'Dense' in group:
   floors=spec['thresholds']['floors']
   for k,g in group.items():
    g['verdicts']=[bool(g['sq']['mean']>=floors['rigorous_sq_floor']),bool(g['dist']['mean']<=spec['thresholds']['near']*floors['smacof_dist']),None if k=='Dense' else bool(g['dist']['mean']<group['Dense']['dist']['mean'])]
  out[chip+'_'+task]=group
 write('benchmarks',out)
def scale():
 allrows={}
 for chip,key in [('M4','scaleM4'),('L4','scaleL4'),('A100','scale80')]:
  for model in names:
   for n in spec['sizes']:
    stem=f'{key}_{model}_{n}'
    p=res/(stem+'.json')
    if not p.exists():continue
    for r in read(stem):
     r['source']=p.name
     if r['status']=='interrupted':
      text=(res/(stem+'.log')).read_text()
      r.update(status='watchdog' if 'MEMGUARD' in text or 'RSSGUARD' in text else 'failed',error=text[-260:])
     allrows.setdefault(chip+'/'+model+'/'+r['precision'],[]).append(r)
 fit={}
 for k,rows in allrows.items():
  fit[k]={}
  for metric in ('ms','prep_ms','peak_bytes'):
   valid=[r for r in rows if r['N']>=spec['fit_min'] and r.get(metric,0)>0]
   fit[k][metric]=dict(sizes=[r['N'] for r in valid],exponent=float(np.polyfit(np.log([r['N'] for r in valid]),np.log([r[metric] for r in valid]),1)[0]) if len(valid)>1 else None)
 comparisons=[]
 for chip,model in product(('M4','L4','A100'),('Dense','Pairmixer')):
  def lookup(m):return {r['N']:r for r in allrows.get(chip+'/'+m+'/FP32',[]) if 'peak_bytes' in r}
  a,b=lookup(model),lookup('KBC-Net')
  for n in spec['sizes'][3:8]:
   row=dict(chip=chip,model=model,N=n)
   if chip=='A100' and model=='Dense' and n==4096 and (res/'pair80_KBC-Net_4096.json').exists():
    fr,kr=[read('pair80_'+k+'_4096')[0] for k in ('Dense','KBC-Net')]
    assert fr['device']==kr['device']
    a[n],b[n]=fr,kr
    row.update(paired=[fr,kr])
   if n in a and n in b:row.update(speedup=a[n]['ms']/b[n]['ms'],saved_pct=100*(1-b[n]['peak_bytes']/a[n]['peak_bytes']))
   comparisons.append(row)
 write('scaling',dict(rows=allrows,fits=fit,comparisons=comparisons,locked_m4=read('kbc_scaling',root)))
if __name__=='__main__':collect();scale()
