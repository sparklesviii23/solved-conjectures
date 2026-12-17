"""© 2026 Vlad-Andrei Pomirleanu."""
from pathlib import Path
import json,sys
import numpy as np
raw = json.loads(Path('results/phase1_real_audit.json').read_text())
meta, targets = raw['meta'], raw['targets']

folder=Path(sys.argv[1])
errs=[]
delta=[]
for tag,t in targets.items():
    probe=json.loads((folder/(tag+'_flash.json')).read_text())
    for i in meta['selected']:
        for side in ['start','end']:
            check=probe[str(i)][side]
            errs.append(check['flash_relative'])
            for k,cell in t['layers'][str(i)].items():
                q=side+'Q'
                delta.extend(abs(np.array(cell[q])-np.array(check[k])))
                cell[side+'QFlash']=check[k]
            t.setdefault('flash',{}).setdefault(str(i),{})[side]=check['flash_relative']
assert len(errs)==60
info=dict(max_relative=max(errs),max_change=max(delta),attention_outputs=len(errs),interpolation_cells=len(delta))
meta['flash']=info
Path('results/phase1_real_audit.json').write_text(json.dumps(raw))
print(info)
