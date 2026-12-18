"""One Metal size per process. Vlad-Andrei Pomirleanu."""
import sys,json,time,os
from pathlib import Path
import numpy as np
from apple import build,guard,KM,KD,mx,nn
import mlx.optimizers as optim
from mlx.utils import tree_flatten,tree_map
from evalkit.scaledata import make
from apple_graph import edges

def main(name,n):
 half=len(sys.argv)>3 and sys.argv[3]=='half'
 extend=len(sys.argv)>3 and sys.argv[3]=='extend'
 p=Path(f'results/scaleM4_{name}_{n}.json')
 prior=json.loads(p.read_text())[:1] if half else []
 r=dict(N=n,model=name,device=mx.device_info()['device_name'],precision='FP16 mixed' if half else 'FP32')
 if extend:
  r=json.loads(p.read_text())[0]
 def save(stage,status='interrupted'):
  r.update(stage=stage,status=status)
  p.write_text(json.dumps(prior+[r],allow_nan=False))
 if name in ('Dense','Pairmixer') and n*n*(64 if name=='Dense' else 78)*4*5>8*2**30:
  save('forward','preflight limit')
  return
 save('preprocessing')
 mx.random.seed(0)
 m=build(name)
 if name=='KBC-Net':
  m.load_weights(os.environ['R']+'/checkpoints/KBC-Full_seed0.safetensors')
 if half:m.set_dtype(mx.float16)
 m.eval()
 e=make(n)
 def prepare():
  f,M,ch=e['feats'],e['M'],e['chords']
  if half:f,M=f.astype(np.float16),M.astype(np.float16)
  if name=='KBC-Net':return KD.preprocess(f,M,ch,m.cfg)
  if name=='EGNN':return mx.array(f),edges(mx.array(M.astype(np.float32)),ch)
  adj=np.zeros((n,n),np.int32)
  i,j=ch.T
  adj[i,j]=adj[j,i]=1
  return mx.array(f),mx.array(M),mx.array(adj)
 def timed(fn):
  mx.synchronize()
  start=time.perf_counter()
  x=fn()
  mx.eval(x)
  mx.synchronize()
  return x,(time.perf_counter()-start)*1000
 timed(prepare)
 b,prep=timed(prepare)
 if not extend:r['prep_ms']=prep
 def raw(model,train=False):
  if name=='KBC-Net':
   o=model(b,lean=not train)
   return o['X'],o['dP'],o['dE']
  if name=='EGNN':return (model(*b),)
  return (model(*b,lean=not train),)
 def forward():
  x=raw(m)
  guard.finite(*x,what='inference')
  return x
 save('forward')
 forward()
 mx.clear_cache()
 mx.reset_peak_memory()
 y,ms=timed(forward)
 if not extend:r.update(ms=ms,peak_bytes=mx.get_peak_memory())
 del y
 save('step')
 if n>{'Dense':256,'Pairmixer':512,'KBC-Net':1024,'EGNN':8192}[name]:
  save('step','preflight limit')
  return
 m.train()
 opt=optim.Adam(learning_rate=1e-4)
 master=tree_map(lambda a:a.astype(mx.float32),m.trainable_parameters()) if half else None
 def fn(model):
  z=raw(model,True)
  return mx.where(mx.stack([mx.isfinite(x).all() for x in z]).all(),(z[0].astype(mx.float32)**2).mean(),mx.inf)
 vg=nn.value_and_grad(m,fn)
 def step():
  nonlocal master
  loss,g=vg(m)
  if half:g=tree_map(lambda a:a.astype(mx.float32),g)
  g,norm=optim.clip_grad_norm(g,1.)
  if half:
   master=opt.apply_gradients(g,master)
   m.update(tree_map(lambda a:a.astype(mx.float16),master))
  else:opt.update(m,g)
  mx.eval(m.parameters(),opt.state,loss,norm)
  guard.finite(loss,norm,what='step')
  return loss
 step()
 mx.reset_peak_memory()
 _,r['step_ms']=timed(step)
 r['step_peak_bytes']=mx.get_peak_memory()
 save('step','complete')
if __name__=='__main__':main(sys.argv[1],int(sys.argv[2]))
