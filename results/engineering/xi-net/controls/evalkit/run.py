# (c) 2026 Vlad-Andrei Pomirleanu
"""Fixed training budgets and held-out scores. Vlad-Andrei Pomirleanu."""
import pickle,time,json,sys,hashlib,copy
from pathlib import Path
import numpy as np
import torch as t
from kbc_torch.data import preprocess
from kbc_torch.train import _terms
from kbc_torch.checks import finite
from .models import build,graph_input

def inputs(name,m,e,task):
 x,M,edges=[t.as_tensor(e[k]) for k in ('feats','M','chords')]
 edges=edges.long().reshape(-1,2)
 if name=='KBC-Net':
  if task=='R2':edges=t.as_tensor(e['matching']).long().reshape(-1,2)
  return finite(preprocess(x,M,edges,m.cfg))
 if name=='EGNN':return finite(graph_input(x,M,edges,task=='R2'))
 adj=t.zeros((len(x),len(x)),dtype=t.long)
 if len(edges):adj[edges[:,0],edges[:,1]]=adj[edges[:,1],edges[:,0]]=1
 return finite((x,M,adj))

def dmat(x):
 x=np.asarray(x,np.float64)
 return np.linalg.norm(x[:,None]-x[None],axis=-1)
def distances(x):
 return ((x[:,None]-x[None]).square().sum(-1)+1e-8).sqrt()
def obj(name,m,b,dt,mask):
 if name=='KBC-Net':return _terms(m,b,dt,mask)[0]
 y=m(b)
 dp=distances(y) if name=='EGNN' else y
 return ((dp-dt).abs()*mask).sum()/mask.sum()
def predict(name,m,b):
 y=m(b)
 if name=='KBC-Net':return y['X'].cpu().numpy()
 if name=='EGNN':return y.cpu().numpy()
 d=y.cpu().double().numpy()
 a=-.5*((d+d.T)/2)**2
 a=a-a.mean(0)
 w,v=np.linalg.eigh(a-a.mean(1,keepdims=True))
 return v[:,-3:]*np.sqrt(w[-3:].clip(0))
def score(task,x,e):
 assert np.isfinite(x).all()
 y=e['X'].astype(float)
 x=x.astype(float)
 n=len(x)
 d,a=dmat(x),dmat(y)
 if task=='D':
  rel=lambda p:float(np.linalg.norm(d**p-a**p)/np.linalg.norm(a**p))
  return dict(dist=rel(1),sq=rel(2))
 x-=x.mean(0)
 y-=y.mean(0)
 u,s,vt=np.linalg.svd(x.T@y)
 if task!='A' and np.linalg.det(u@vt)<0:u[:,-1]*=-1
 r=np.linalg.norm(x@u@vt-y,axis=1)
 ans=dict(rmsd=float(np.sqrt((r*r).mean())))
 diff=np.abs(d-a)
 if task=='R2':
  i,j=e['chords'].T
  nb=np.triu(np.ones((n,n),bool),1)
  nb[i,j]=nb[j,i]=False
  ans.update(mae=diff[np.triu_indices(n,1)].mean(),bond=diff[i,j].mean(),overlap=(d[nb]<1).mean())
  return ans
 ix=(a<15)&~np.eye(n,dtype=bool)
 ans['agreement']=np.mean([(diff[ix]<q).mean() for q in (.5,1,2,4)])
 ans['overlap']=(d[np.triu_indices(n,2)]<(1 if task=='A' else 3)).mean()
 if task=='A':
  centers=[(i+j)//2 for i,j in e['segs']]
  ans['contacts']=np.mean([d[centers[i],centers[j]]<8 for i,j in e['contacts']])
 else:
  far=np.triu(a<8,12)
  ans['hits']=int((d[far]<8).sum())
  ans['pairs']=int(far.sum())
  ans['tm']=np.mean(1/(1+(r/max(.5,1.24*np.cbrt(n-15)-1.8))**2))
 return ans
def main(task,name,seed,smoke=False):
 t.set_default_device('cuda')
 t.set_float32_matmul_precision('highest')
 t.manual_seed(seed)
 rng=np.random.default_rng(seed)
 spec=json.loads(Path('results/design.json').read_text())
 if task.startswith('R'):spec.update(json.loads(Path('results/public.json').read_text()))
 raw=Path('data/jobs/'+task+'.pkl').read_bytes()
 assert hashlib.sha256(raw).hexdigest()==spec[task]
 data=pickle.loads(raw)
 budget=spec['budgets'][task] if not smoke else .25
 m=build(name,task)
 params=sum(p.numel() for p in m.parameters())
 opt=t.optim.Adam(m.parameters(),lr=1e-5)
 def batch(e):
  return inputs(name,m,e,task),t.tensor(dmat(e['X']),dtype=t.float32),t.ones((e['N'],)*2).triu(1)
 def subset(s):
  return sorted(data[s],key=lambda e:-e['N'])[:2] if smoke else data[s]
 tr=[batch(e) for e in subset('train')]
 va=[(e,inputs(name,m,e,task)) for e in subset('val')]
 t.cuda.synchronize()
 t.cuda.reset_peak_memory_stats()
 elapsed=last=steps=0
 best=-np.inf
 ema=[p.detach().clone() for p in m.parameters()] if name=='KBC-Net' else None
 @t.no_grad()
 def evaluate(rows):
  m.eval()
  out=[]
  for e,b in rows:
   t.cuda.synchronize()
   tick=time.perf_counter()
   x=predict(name,m,b)
   ms=1000*(time.perf_counter()-tick)
   out.append(dict(score(task,x,e),N=e['N'],latency_ms=ms))
  m.train()
  return out
 while elapsed<budget:
  b,dt,mask=tr[rng.integers(len(tr))]
  tick=time.perf_counter()
  lr=.001*min(1,(steps+1)/100)
  if ema is not None:lr*=.05+.475*(1+np.cos(np.pi*elapsed/budget))
  opt.param_groups[0]['lr']=lr
  opt.zero_grad(set_to_none=True)
  loss=finite(obj(name,m,b,dt,mask))
  loss.backward()
  assert all(p.grad is not None for p in m.parameters() if p.requires_grad)
  finite(t.nn.utils.clip_grad_norm_(m.parameters(),1.,error_if_nonfinite=True))
  opt.step()
  if ema is not None:
   t._foreach_lerp_(ema,[p.detach() for p in m.parameters()],1-min(.998,(steps+1)/(steps+10)))
  t.cuda.synchronize()
  elapsed+=time.perf_counter()-tick
  steps+=1
  if elapsed-last>=min(90,budget/3) or elapsed>=budget:
   last=elapsed
   if ema is not None:
    saved=copy.deepcopy(m.state_dict())
    with t.no_grad():
     for p,v in zip(m.parameters(),ema):p.copy_(v)
   rows=evaluate(va)
   key={'D':'dist','R2':'mae'}.get(task,'agreement')
   value=float(np.mean([r[key] for r in rows]))*(1 if key=='agreement' else -1)
   assert np.isfinite(value)
   if value>best:best=value;state=copy.deepcopy(m.state_dict())
   if ema is not None:m.load_state_dict(saved)
 peak=t.cuda.max_memory_allocated()/2**20
 m.load_state_dict(state)
 test=subset('val' if smoke else 'test')
 rows=evaluate((e,inputs(name,m,e,task)) for e in test)
 return dict(task=task,model=name,seed=seed,params=params,seconds=elapsed,steps=steps,peak_mib=peak,rows=rows)
if __name__=='__main__':
 task,name,seed=sys.argv[1:4]
 print(json.dumps(main(task,name,int(seed),len(sys.argv)>4),allow_nan=False))
