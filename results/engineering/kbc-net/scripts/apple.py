"""Sequential Metal runs. Vlad-Andrei Pomirleanu."""
import sys,json,time,hashlib,pickle
from pathlib import Path
import numpy as np
from gmt import guard
guard.install()
import mlx.core as mx
import mlx.nn as nn
from mlx.utils import tree_flatten
from benchmarks import train as T,data as D
from baselines.dense_pair_tensor import DenseConfig,DensePairTensor
from kbc import data as KD,model as KM,train as KT

def build(name):
 if name=='GMT-v1':
  from gmt.model import GMTNet,variant
  return GMTNet(variant('GMT-Full'))
 if name=='KBC-Net':return KM.KBCNet(KM.variant('KBC-Full'))
 if name=='EGNN':
  from apple_graph import Graph
  return Graph()
 m=DensePairTensor(DenseConfig(c_z=64 if name=='Dense' else 78,L=6))
 if name=='Pairmixer':m.blocks=[b[:2]+b[-1:] for b in m.blocks]
 return m

def main(task,name,seed,smoke=False):
 spec=json.loads(Path('results/design.json').read_text())
 raw=Path('data/jobs/'+task+'.pkl').read_bytes()
 assert hashlib.sha256(raw).hexdigest()==spec[task]
 data=pickle.loads(raw)
 mx.random.seed(seed)
 model=build(name)
 engine=T
 prep=T.prepare
 if name=='EGNN':
  import apple_graph as G
  T.predict,T.dense_loss,prep=G.predict,G.loss,G.prepare
 elif name=='KBC-Net':
  engine=KT
  prep=lambda e:KD.prepare(e,model.cfg)
 else:
  def checked_loss(model,b):
   d=model(b.feats,b.M,b.adj)
   return mx.where(mx.all(mx.isfinite(d)),(mx.abs(d-b.Dt)*b.mask).sum()/b.mask.sum(),mx.inf)
  T.dense_loss=checked_loss
 params=sum(v.size for _,v in tree_flatten(model.parameters()))
 print(task,name,seed,params,flush=True)
 def batches(s):
  return [prep(dict(e,variant=0)) for e in (data[s][:2] if smoke else data[s])]
 tr,va=batches('train'),batches('val')
 info=engine.train(model,tr,va,0.1 if smoke else spec['budgets'][task],seed=seed,log=lambda x:print(x,flush=True))
 if smoke:return
 te=batches('test')
 model.eval()
 for b in [te[0],te[-1]]:engine.predict(model,b)
 rows=[]
 for b in te:
  t=time.perf_counter()
  x,extra=engine.predict(model,b)
  ms=(time.perf_counter()-t)*1000
  assert np.isfinite(x).all()
  if task=='A':row=T.metrics(x,b)
  else:
   dp,dt=D.dmat(x),D.dmat(b.ex['X'])
   rel=lambda q:float(np.linalg.norm(dp**q-dt**q)/np.linalg.norm(dt**q))
   row=dict(dist=rel(1),sq=rel(2))
  rows.append(dict(row,N=b.N,latency_ms=ms))
 result=dict(model=name,seed=seed,task=task,params=params,seconds=info['train_seconds'],steps=info['steps'],peak_mib=info['peak_train_mb'],rows=rows,guard=guard.peaks())
 Path(f'results/M4_{task}_{name}_{seed}.json').write_text(json.dumps(result,allow_nan=False))
if __name__=='__main__':main(sys.argv[1],sys.argv[2],int(sys.argv[3]),len(sys.argv)>4)
