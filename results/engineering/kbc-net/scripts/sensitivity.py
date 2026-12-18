"""One-ULP input sensitivity on the reference backend. Vlad-Andrei Pomirleanu."""
from pathlib import Path
import numpy as np
import json,os,pickle
import mlx.core as mx
import mlx.nn as nn
from mlx.utils import tree_flatten
from gmt import guard
guard.install()
from kbc.model import KBCNet,variant
from kbc.train import loss_fn
from kbc.data import prepare
m=KBCNet(variant("KBC-Full"))
m.load_weights(os.environ["R"]+"/checkpoints/KBC-Full_seed0.safetensors")
m.eval()
val=pickle.loads(Path('data/bench_a_val.pkl').read_bytes())
rows={}
for n in json.loads(Path("results/protocol.json").read_text())["sizes"]:
 b=prepare(next(e for e in val if e['N']==n and e['check']['valid']),m.cfg)
 with np.load(f'data/val{n}.npz') as raw:
  a=dict(raw)
 for k,v in b.inp.items():
  if k=='sup':
   for j,x in enumerate(v): np.testing.assert_array_equal(np.asarray(x),a[f'sup{j}'])
  else: np.testing.assert_array_equal(np.asarray(v),a[k])
 rows[n]={}
 for label in ('repeat','repeat_b','repeat_c','one_ulp'):
  if label=='one_ulp':
   b.inp['feats']=mx.array(np.nextafter(a['feats'],np.float32(np.inf)))
  out=m(b.inp)
  loss,g=nn.value_and_grad(m,loss_fn)(m,b)
  mx.eval(loss,g,out["X"])
  def err(k,x):
   r=a[k]
   y=np.asarray(x)
   assert np.isfinite(y).all()
   return float(np.max(np.abs(y-r))/np.max(np.abs(r)))
  errors={k:err('g.'+k,v) for k,v in tree_flatten(g)}
  key=max(errors,key=errors.get)
  ref=a['g.'+key].astype(np.float64).ravel()
  cur=np.asarray(dict(tree_flatten(g))[key]).astype(np.float64).ravel()
  j=int(np.argmax(np.abs(cur-ref)))
  scale=float(np.max(np.abs(ref))+np.max(np.abs(cur)))
  witness=dict(index=j,left=float(ref[j]),right=float(cur[j]),norm_sum=scale,
               minimum_common_error=float(abs(cur[j]-ref[j])/scale))
  rows[n][label]=dict(witness=witness,X=err('X',out['X']),dP=err('dP',out['dP']),gradient=max(errors.values()),parameter=max(errors,key=errors.get))
Path("results/sensitivity.json").write_text(json.dumps(rows,allow_nan=False,indent=2))
print(rows)
