"""Strict validation parity. Vlad-Andrei Pomirleanu."""
import sys,json
from pathlib import Path
import numpy as np
import torch as t
device=sys.argv[1]
if device=='cpu':
 from gmt import guard
 guard.install()
 t.set_num_threads(4)
t.set_default_device(device)
t.set_float32_matmul_precision('highest')
from kbc_torch import krein
from kbc_torch.model import KBCNet,variant
from kbc_torch.train import _terms
from kbc_torch.checks import finite
from kbc_torch.data import preprocess
spec=json.loads(Path('results/protocol.json').read_text())
def compare(n):
 with np.load(f'data/val{n}.npz') as raw:
  a={k:t.as_tensor(v,device=device) for k,v in raw.items()}
 m=KBCNet(variant('KBC-Full')).eval()
 m.load_state_dict({k[2:]:v for k,v in a.items() if k.startswith('w.')})
 krein._NOISE[n,12]=a['noise']
 inp={k:a[k] for k in ('feats','F','Jii','J_cols','J_rows','J_edge','partner','probe','start')}
 inp['sup']=[a[k].long() if a[k].dtype!=t.bool else a[k] for k in sorted(a) if k.startswith('sup')]
 def err(x,y):
  finite((x,y))
  d=(x.detach()-y).abs().max().item()
  den=y.abs().max().item()
  return d/den if den else int(d!=0)
 with t.no_grad():
  o=m(inp)
  errors={k:err(o[k],a[k]) for k in ('X','dP','dE')}
  dist=lambda x:t.linalg.vector_norm(x[:,None]-x[None],dim=-1)
  errors['distances']=err(dist(o['X']),dist(a['X']))
  print(n,errors,flush=True)
 loss,_=_terms(m,inp,a['Dt'],a['mask'])
 finite(loss).backward()
 grad={k:err(p.grad,a['g.'+k]) for k,p in m.named_parameters()}
 assert len(grad)==sum(k.startswith('g.') for k in a)
 print('loss',loss.item(),a['loss'].item(),'grad',len(grad),max(grad.values()),max(grad,key=grad.get),flush=True)
 return dict(outputs=errors,gradients=grad,loss=loss.item(),reference_loss=a['loss'].item(),passed=max(*errors.values(),*grad.values())<spec['threshold'])
rows={}
for n in spec['sizes']:
 rows[n]=compare(n)
 Path(f'results/parity_{device}.json').write_text(json.dumps(rows,allow_nan=False,indent=2))
sys.exit(int(not all(r['passed'] for r in rows.values())))
