"""Final evidence checks. Vlad-Andrei Pomirleanu."""
import json,re,hashlib
from pathlib import Path
from decimal import Decimal
from PIL import Image
import numpy as np
p=Path("results")
def get(k):return json.loads((p/(k+'.json')).read_text())
s=get('design')
d=get('benchmarks')
a=get('audit')
r=get('scaling')
q=get('split_check')
cost=get('modal_ledger')
assert a['tests']['exit_code']==0 and '13 passed' in a['tests']['output']
for v in a['parity_cuda'].values():
 assert max(v['outputs'][k] for k in ('dP','dE'))<s['acceptance']['pair']
 assert max(v['outputs'].values())<s['acceptance']['forward']
 assert np.isfinite(list(v['gradients'].values())).all()
assert all(x['containers_after']==0 for x in cost['jobs'])
assert not cost['running_containers']
assert cost['total_usd'] and Decimal(cost['total_usd'])<=cost['cap_usd']
sub=sum(Decimal(x['billed_usd']) for x in cost['jobs'] if x.get('phase') in ('public','sample'))
assert sub<=5
for k in ('M4_A','M4_D','L4_A','L4_D','L4_R1','L4_R2'):
 for name in s['models']:
  g=d[k][name]
  assert g['seeds']==s['seeds']
  assert 700000<g['params']<820000
  assert abs(g['seconds']['mean']-s['budgets'][k.split('_')[1]])<10
for chip in ('M4','L4','A100'):
 for name in s['models']:
  expected=s['sizes'] if chip=='A100' and name in ('EGNN','KBC-Net') else s['sizes'][:-1]
  assert [x['N'] for x in r['rows'][chip+'/'+name+'/FP32']]==expected
for k,rows in r['rows'].items():
 for x in rows:
  assert x['status'] in ['complete','preflight limit','OOM','limit'],(k,x)
  assert x.get('peak_bytes',1)>0 and x.get('ms',1)>0
  if x['N']==65536:assert x.get('peak_bytes',0)<65e9
for i in range(1,5):
 for suffix in ['dark.png','light.png','light.pdf']:
  files=list(Path('figures').glob(f'fig{i}_*_{suffix}'))
  assert len(files)==1
  if suffix.endswith('.png'):
   with Image.open(files[0]) as im:
    assert all(abs(dpi-300)<.1 for dpi in im.info['dpi'])
    im.verify()
  else:assert b'/Subtype /Image' not in files[0].read_bytes()
count=sum(len(d[k][m]['seeds']) for k in d for m in s['models'])
row=get('public')
for task,key in [('R1','pdb_rna'),('R2','mol3d')]:
 assert hashlib.sha256(Path(f'data/{key}_splits.json').read_bytes()).hexdigest()==row['splits'][task]['sha256']
assert max(q[k] for k in ('train_val','train_test','val_test'))<=.4
out=dict(public_usd=str(sub),public_cap=5,cases=count,figures=len(list(Path('figures').glob('fig*'))),recheck=True,scaling_rows=sum(map(len,r['rows'].values())),limits=dict(A100=65,M4=10.5,cache=2,period_ms=5),revision='Approval after disclosure',requested_rna=220,requested_counts=[150,30,40])
(p/'final_checks.json').write_text(json.dumps(out,indent=2))
print(out)
