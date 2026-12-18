"""Measure geometry errors with a fixed input to the coordinate solver. Vlad-Andrei Pomirleanu."""
from pathlib import Path
import json,os,pickle
import numpy as np
from gmt import guard
guard.install()
import mlx.core as ml
from kbc import model as ref
from kbc.data import prepare
import torch as t
from kbc_torch import model as port,krein
from kbc_torch.pairs import Support
from kbc_torch.checks import finite
t.set_num_threads(4)
class Capture(ref.KBCNet):
    def _head(self,z):
        global head
        head=super()._head(z)
        return head
class Replay(port.KBCNet):
    def _head(self,z):
        return tuple(t.tensor(np.asarray(x)) for x in head)
m=Capture(ref.variant("KBC-Full"))
m.load_weights(os.environ["R"]+"/checkpoints/KBC-Full_seed0.safetensors")
m.eval()
val=pickle.loads(Path('data/bench_a_val.pkl').read_bytes())
rows={}
for n in json.loads(Path("results/protocol.json").read_text())["sizes"]:
 b=prepare(next(e for e in val if e['N']==n and e['check']['valid']),m.cfg)
 stages=[]
 out=m(b.inp,record=stages)
 ml.eval(stages,head,out["X"])
 s=Support(*(t.tensor(np.asarray(v)) for v in out["sup"].arrays()))
 krein._NOISE[n,12]=t.tensor(np.load(f'data/val{n}.npz')['noise'])
 q=Replay(port.variant("KBC-Full")).eval()
 other=[]
 with t.no_grad():
  got=q.geometry(t.zeros(n,2*s.p+s.nbr.shape[1],1),s,t.tensor(np.asarray(b.inp["start"])),record=other)
  finite((got,other))
 def error(x,y):
  a=np.asarray(x)
  return float(np.max(np.abs(a-y.numpy()))/np.max(np.abs(a)))
 rows[n]=dict(X=error(out['X'],got['X']),dP=error(out['dP'],got['dP']),dE=error(out['dE'],got['dE']),stages=[error(x,y) for x,y in zip(stages,other,strict=True)])
 def operator(lib,C,piv,probe):
  M=(C[piv]+C[piv].T)*0.5
  W=lib.symmetric_pinv(M,m.cfg.eps_krein)
  Y=lib.distance_operator(C,W,None,None)(lib._centre(probe))
  return W,lib._centre(Y)
 c=out['dP']**2
 left=operator(ref.Kr,c,out['sup'].piv,ml.array(krein._NOISE[n,12].numpy()))
 right=operator(krein,t.tensor(np.asarray(c)),s.piv,krein._NOISE[n,12])
 rows[n].update(pivot_inverse=error(left[0],right[0]),centered_product=error(left[1],right[1]))
print([(n,v['pivot_inverse'],v['centered_product']) for n,v in rows.items()])
Path("results/solver_control.json").write_text(json.dumps(rows,allow_nan=False,indent=2))
