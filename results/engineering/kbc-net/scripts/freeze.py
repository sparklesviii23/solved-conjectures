"""Experimental design. Vlad-Andrei Pomirleanu."""
import os,pickle,hashlib,json
import numpy as np
from pathlib import Path
from gmt import guard
guard.install()
from benchmarks.falsifier_bench import split
root=Path(os.environ['R'])
res=Path('results')
read=lambda key:json.loads((res/(key+'.json')).read_text())
ref=lambda key:json.loads((root/'results'/(key+'.json')).read_text())
sha=lambda b:hashlib.sha256(b).hexdigest()
gate=read('parity_cuda')
assert read('test_summary')['passed']==13
for r in gate.values():
 assert max(r['outputs'][k] for k in ('dP','dE'))<2e-4 and max(r['outputs'].values())<5e-3
 assert np.isfinite(list(r['gradients'].values())).all()
cfg=dict(models=['Dense','Pairmixer','EGNN','KBC-Net'],seeds=[0,1,2],precision='FP32',acceptance=dict(pair=2e-4,forward=5e-3,invariants=13,gradient='disclosure'),budgets=dict(A=600,D=300,R1=60,R2=60),splits={},metrics=dict(A='Kabsch incl reflection, agreement thresholds 0.5/1/2/4 below 15, centroid proxy below 8, overlap below 1 at separation >=2, latency N=256 in ms, peak training MiB',D='relative Frobenius distance and squared distance after coordinate recovery, compare each mean with fixed floors',R1='C4 prime, rigid Kabsch, distance agreement, TM normalized by length after rigid fit, long-range pair recall at 8 A and separation >=12, clash below 3 at separation >=2, latency ms',R2='rigid Kabsch, all unique distance MAE, bond MAE, nonbonded overlap below 1 A, latency ms'),sizes=[2**i for i in range(8,17)],fit_min=2048,seed_std_ddof=1,thresholds=dict(floors=ref('falsifier')['floors'],near=1.25,dense=ref('falsifier')['Dense']['test']['dist']))
for task in ('A','D'):
 cfg['splits'][task]={}
 d={}
 for s in ('train','val','test'):
  if task=='A':
   raw=(root/f'data/bench_a_{s}.pkl').read_bytes()
   assert sha(raw)==read('protocol')['splits'][s]
   rows=[e for e in pickle.loads(raw) if e['check']['valid']]
  else: rows=split(s)
  d[s]=[{k:v for k,v in e.items() if k in ['N','X','M','feats','chords','segs','contacts','seed']} for e in rows]
  cfg['splits'][task][s]=dict(count=len(rows),sha256=sha(pickle.dumps(d[s])))
 b=pickle.dumps(d)
 cfg[task]=sha(b)
 Path(f'data/jobs/{task}.pkl').write_bytes(b)
assert [v['count'] for v in cfg['splits']['A'].values()]==[190,48,72]
p=res/'design.json'
if p.exists(): assert json.loads(p.read_text())==cfg
else:p.write_text(json.dumps(cfg,indent=2,allow_nan=False))
