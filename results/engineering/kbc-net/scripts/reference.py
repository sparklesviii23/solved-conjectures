"""Export the validation certificate. Vlad-Andrei Pomirleanu."""
import os,json,pickle,hashlib
from pathlib import Path
import numpy as np
from gmt import guard
guard.install()
import mlx.core as mx
import mlx.nn as nn
from mlx.utils import tree_flatten
from kbc.model import variant,KBCNet
from kbc.data import prepare
from kbc.train import loss_fn
R=Path(os.environ['R'])
ck=R/'checkpoints/KBC-Full_seed0.safetensors'
sha=lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
splits={s:R/f'data/bench_a_{s}.pkl' for s in ('train','val','test')}
spec=dict(splits={s:sha(p) for s,p in splits.items()},checkpoint=sha(ck),dtype='float32',threshold=1e-4,
 metric='max absolute difference / max absolute reference per tensor. Zero reference requires exact equality.',
 outputs=['X','dP','dE','distances'],gradient='full training objective, each named parameter',selection='first valid validation example at each size',sizes=[64,128,256])
p=Path('results/protocol.json')
if p.exists(): assert json.loads(p.read_text())==spec
else: p.write_text(json.dumps(spec,indent=2))
val=pickle.loads(splits['val'].read_bytes())
m=KBCNet(variant('KBC-Full'))
m.load_weights(str(ck))
m.eval()
for n in spec['sizes']:
 ex=next(x for x in val if x['check']['valid'] and x['N']==n)
 b=prepare(ex,m.cfg)
 o=m(b.inp)
 loss,gr=nn.value_and_grad(m,loss_fn)(m,b)
 mx.eval(o['X'],loss,gr)
 a={k:v for k,v in b.inp.items() if k!='sup'}
 a.update({f'sup{i}':v for i,v in enumerate(b.inp['sup'])})
 a.update({k:o[k] for k in ('X','dP','dE')})
 a.update({f'w.{k}':v for k,v in tree_flatten(m.parameters())})
 a.update({f'g.{k}':v for k,v in tree_flatten(gr)})
 a.update(Dt=b.Dt,mask=b.mask,loss=loss,noise=mx.random.normal((n,12),key=mx.random.key(11)),M=ex['M'],chords=np.asarray(ex['chords'],np.int64).reshape(-1,2))
 a={k:np.asarray(v) for k,v in a.items()}
 assert all(np.isfinite(v).all() for v in a.values())
 np.savez(f'data/val{n}.npz',**a)
 print(n,loss,guard.peaks())
