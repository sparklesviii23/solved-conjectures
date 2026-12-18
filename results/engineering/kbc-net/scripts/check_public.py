"""Independent split and outcome checks. Vlad-Andrei Pomirleanu."""
from pathlib import Path
import pickle,json,hashlib,itertools
import numpy as np
from Bio.Align import PairwiseAligner
read=lambda key:json.loads(Path(key+'.json').read_text())
sha=lambda b:hashlib.sha256(b).hexdigest()
public=read('results/public')
a=PairwiseAligner(mode='global',match_score=2,mismatch_score=-1,open_gap_score=-8,extend_gap_score=-1)
d={}
for task,stem in [('R1','pdb_rna'),('R2','mol3d')]:
 raw=Path('data/jobs/'+task+'.pkl').read_bytes()
 assert sha(raw)==public[task]
 groups=pickle.loads(raw)
 path='data/'+stem+'_splits'
 splits=read(path)
 assert sha(Path(path+'.json').read_bytes())==public['splits'][task]['sha256']
 for label,examples in groups.items():
  assert [r['id'] for r in examples]==[r['id'] for r in splits[label]]
  for r in examples:
   for k in ('feats','M','X'):assert np.isfinite(r[k]).all()
   assert r['X'].shape==(r['N'],3)
 for l,r in itertools.combinations(splits,2):
  for key in (('id','seq') if task=='R1' else ('id','smiles','scaffold')):
   assert not {e[key] for e in splits[l]}&{e[key] for e in splits[r]}
  if task=='R1':
   def similarity(x,y):
    result=a.align(x,y)[0]
    return result.counts().identities/result.length
   score=max(similarity(x['seq'],y['seq']) for x in splits[l] for y in splits[r])
   assert score<=.4
   d[l+'_'+r]=score
 if task=='R1':
  d['structures']=sum(map(len,splits.values()))
  d['max_resolution']=max(e['resolution'] for g in splits.values() for e in g)
  assert d['max_resolution']<=3.5
  rows=read('results/L4_R1_Dense_0')['rows']
  d['eligible_pairs']=sum(e['pairs'] for e in rows)
  d['eligible_cases']=sum(e['pairs']>0 for e in rows)
 else:d['scaffolds']={k:len({e['scaffold'] for e in v}) for k,v in splits.items()}
print(d)
Path('results/split_check.json').write_text(json.dumps(d,indent=2))
