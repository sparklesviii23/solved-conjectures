"""© 2026 Vlad-Andrei Pomirleanu. Restrict retention estimates to targets with far tiles."""
import json
from pathlib import Path
import numpy as np
from fold_summary import tags,arms,metrics

data=json.load(open('results/phase2_folding.json'))
d=data['draws']
active=[t for t in tags if data['runs'][t]['stock_dense']['far']]
text='''### Sensitivity to the two all-near controls

These estimates use the four RNAs with admissible far tiles. Each row has 20 matched draws. The bootstrap resamples targets then draws with a common paired index. The minimum stock agreement is the worst individual draw.

| Arm | Native TM change [95% CI] | Native lDDT change [95% CI] | Stock TM mean | Stock TM min | Stock C1′ RMSD mean | Maximum |
|---|---|---|---:|---:|---:|---:|
'''
summary={}
for arm in arms[1:5]:
    rng=np.random.default_rng(20261217)
    key=rng.integers(len(active),size=(20000,len(active),1))
    idx=rng.integers(5,size=(20000,len(active),5))
    summary[arm]={}
    for metric in metrics:
        def array(a):
            return np.array([[d[f'{t}_{a}_{draw}'][metric] for draw in range(5)] for t in active],float)
        a,b=array(arm),array('stock_dense')
        if not np.isfinite(a+b).all():
            continue
        diff=a-b
        boot=diff[key,idx].mean((1,2))
        summary[arm][metric]=dict(mean=float(a.mean()),minimum=float(a.min()),maximum=float(a.max()),
            change=float(diff.mean()),ci95=np.quantile(boot,[.025,.975]).tolist(),worst=list(np.unravel_index(a.argmin(),a.shape)))
    s=summary[arm]
    text+=f'| {arm} | '
    for k in ('tm','lddt'):
        v=s[k]
        lo,hi=v['ci95']
        text+=f"{v['change']:+.5f} [{lo:+.5f}, {hi:+.5f}] | "
    text+=f"{s['stock_tm']['mean']:.5f} | {s['stock_tm']['minimum']:.5f} | {s['stock_rmsd']['mean']:.5f} | {s['stock_rmsd']['maximum']:.5f} |\n"
Path('results/active_targets.json').write_text(json.dumps(dict(targets=active,metrics=summary),default=int,indent=2))
Path('results/sensitivity.md').write_text(text)
