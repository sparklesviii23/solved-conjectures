"""© 2026 Vlad-Andrei Pomirleanu."""
import sys,json
from pathlib import Path
import numpy as np
base=Path(sys.argv[1])
tags=['10ZT','9YN7','9K9G','4V9D_1','4V9D_25']
targets={tag:json.loads((base/(tag+'.json')).read_text()) for tag in tags}
ranks=[4,8,12,16,24,32]
selected=[0,5,11,23,35,47]
meta=dict(ranks=ranks,pivots=[12,16,24],thresholds=[6,8,10],delta=[.5,1,2],top_k=[8,16,32,64],
          selected=selected,cycle=1,bounds_axes=['threshold','delta','case'],norm='relative Frobenius',
          spectra='Singular values of each horizontal stack of all far partners and channels per leaf',
          bias='exponent after subtracting one global maximum per head')
for t in targets.values():
    assert len(t['layers'])==48
    for i,layer in t['layers'].items():
        for key,g in t['grids'].items():
            if not g['far']:
                continue
            c=layer[key]
            for side in ['in','out']:
                assert len(c[side+'Y'])==6
                if g['m'] and key.endswith('_32'):
                    assert c[side+'Y'][-1]<1.e-5
            if int(i) in selected:
                for side in ['start','end']:
                    assert len(c[side+'Q'])==3
                    if key.startswith('dual_tree'):
                        a=c[side+'Bounds']
                        sums=np.array(a['counts']).sum(2)
                        assert sums.min()==sums.max() and sums.min()>0
                        assert min(np.diff(a['mass']))>=-1.e-8 and max(a['mass'])<1.00001
errors=np.array([[[t['layers'][str(i)]['dual_tree_32'][s+'Y'][2] for s in ('out','in')] for i in range(48)] for t in targets.values()])
profile=errors.mean(axis=(0,2))
# Cut after the last block in the upper quartile of the early half of the profile.
cut=int(np.where(profile[:24]>=np.quantile(profile[:24],.75))[0][-1])+1
meta.update(early=cut,profile=profile.tolist(),early_mean=float(profile[:cut].mean()),late_mean=float(profile[cut:].mean()))
Path('results/phase1_real_audit.json').write_text(json.dumps(dict(meta=meta,targets=targets)))
print(cut,meta['early_mean'],meta['late_mean'])
