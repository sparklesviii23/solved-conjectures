"""© 2026 Vlad-Andrei Pomirleanu."""
import sys,json
from pathlib import Path
import numpy as np

tags=['10ZT','11EH','9G4Q','9G4R','9YN7','9K9G']
arms=['stock_dense','h2_r16','h2_r12','h2_r8','h2_adaptive','h2_exact']
metrics=['tm','lddt','rmsd','stock_tm','stock_rmsd','helix','clashes','breaks','crossings']


def summarize(folders):
    raw=json.load(open('results/fold_scores.json'))
    phases={}
    for folder in folders:
        for path in Path(folder).glob('*.json'):
            if path.stem in tags:
                phases.setdefault(path.stem,{}).update(json.loads(path.read_text()))
    stats={}
    for arm in arms:
        keys=['10ZT'] if arm=='h2_exact' else tags
        for t in keys:
            a=phases[t][arm]
            assert a['initial_noise']==phases[t]['stock_dense']['initial_noise'] and a['initial_noise']
            assert a['steps']==200 and a['cycles']==10
            if arm!='stock_dense':
                assert len(a['drift'])==48
        stats[arm]={}
        for field in metrics:
            def array(method):
                return np.array([[raw[f'{tag}_{method}_{draw}'][field] for draw in range(5)] for tag in keys],float)
            y,x=array(arm),array('stock_dense')
            keep=np.isfinite(y+x).all(1)
            if field!='helix':
                assert keep.all(),(arm,field)
            if not keep.any():
                continue
            d=y[keep]-x[keep]
            rng=np.random.default_rng(20261217)
            n=len(d)
            idx=rng.integers(n,size=(20000,n,1))
            draw=rng.integers(5,size=(20000,n,5))
            boot=d[idx,draw].mean((1,2))
            stats[arm][field]=dict(mean=float(y[keep].mean()),delta=float(d.mean()),ci95=np.quantile(boot,[.025,.975]).tolist(),
                n=d.size,positive=int((d>0).sum()),negative=int((d<0).sum()),total=float(y[keep].sum()),
                per_target={tag:float(v.mean()) for tag,v in zip(keys,y) if np.isfinite(v).all()})
    out=dict(arms=stats,runs=phases,draws=raw)
    Path('results/phase2_folding.json').write_text(json.dumps(out,indent=2))
    return out


def tables(result):
    stats=result['arms']
    runs=result['runs']
    text='''## Q3 · Matched 3D predictions

Five raw draws per target and arm, without ranking. The exact control uses 10ZT alone. Native TM and lDDT use the benchmark scoring package. RMSD values are in Å. The two agreement columns compare the draw to stock at the same index.

| Arm | Draws | Native TM | Native lDDT | Native C1′ RMSD | Stock TM | Stock C1′ RMSD | Inter-helix MAE |
|---|---:|---:|---:|---:|---:|---:|---:|
'''
    for arm in arms:
        s=stats[arm]
        text+=f"| {arm} | {s['tm']['n']} | "+' | '.join(f"{s[k]['mean']:.6f}" if k in s else '—' for k in metrics[:6])+' |\n'
    text+='\n### Paired differences\n\nArm minus stock, with 95% percentile intervals from 20,000 paired resamples of targets and then draws within target, seed 20261217. With six targets these intervals are descriptive. The exact control only reflects draw variability on 10ZT.\n\n'
    text+='| Arm | Metric | Draws | Difference | Lower | Upper |\n|---|---|---:|---:|---:|---:|\n'
    for arm in arms[1:]:
        for k,r in stats[arm].items():
            lo,hi=r['ci95']
            text+=f"| {arm} | {k} | {r['n']} | {r['delta']:+.6f} | {lo:+.6f} | {hi:+.6f} |\n"
    text+='\n### Geometry\n\nEach cell gives the total number of events and the count of paired draws with more events than stock.\n\n| Arm | Clashes | Breaks | Ring crossings |\n|---|---:|---:|---:|\n'
    for arm in arms:
        text+='| '+arm+' | '+' | '.join(f"{stats[arm][k]['total']:.0f} / {stats[arm][k]['positive']}" for k in metrics[-3:])+' |\n'
    text+="""
Clashes count heavy-atom pairs closer than 2 Å with at least one intervening residue. Chain breaks count adjacent O3′–P distances over 2.2 Å. Ring crossings count nonincident bond segments intersecting centroid-triangulated sugar or base rings. These geometric screens use the predicted coordinates before relaxation. They are separate from OpenStructure stereochecks.

Inter-helix MAE uses uninterrupted predicted stems of at least two base pairs. For each stem with at least four matched C1′ positions, compare its centroid distances to the other stems against the corresponding native distances. Inputs without two such stems have no score. The per-metric denominators are in the paired table.

### Per-target stock agreement and final drift

Each cell gives mean TM-score against stock and the relative Z₄₈ drift in the final recycle. The number of directed far tiles matters. The 47- and 52-nt inputs have no far tiles at b = 32 and are controls for numerical variation.

| Target | Far tiles | Rank 16 | Rank 12 | Rank 8 | Adaptive |
|---|---:|---:|---:|---:|---:|
"""
    for t in tags:
        text+=f"| {t} | {runs[t]['stock_dense']['far']} | "+' | '.join(f"{stats[a]['stock_tm']['per_target'][t]:.5f} / {100*runs[t][a]['drift'][-1]:.3f}%" for a in arms[1:5])+' |\n'
    Path('results/q3.md').write_text(text)


if __name__=='__main__':
    tables(summarize(sys.argv[1:]))
