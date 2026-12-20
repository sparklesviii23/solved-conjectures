# (c) 2026 Vlad-Andrei Pomirleanu
"""Sequence and graph inputs without target geometry. Vlad-Andrei Pomirleanu."""
import numpy as np,pickle,json,hashlib
from pathlib import Path
from scipy.linalg import solve_triangular
sha=lambda b:hashlib.sha256(b).hexdigest()
def pairs(seq):
 n=len(seq)
 a=np.zeros((n,n),int)
 path={}
 for length in range(5,n+1):
  for i in range(n-length+1):
   j=i+length-1
   best=a[i,j-1];idx=-1
   for k in range(i,j-3):
    key=seq[k]+seq[j]
    if key not in ('AU','UA','GC','CG'):continue
    cost=(a[i,k-1] if k>i else 0)+a[k+1,j-1]+(2 if 'G' in key else 1)
    if cost>best:best,idx=cost,k
   a[i,j]=best;path[i,j]=idx
 def emit(i,j):
  if i+4>j:return []
  k=path[i,j]
  if k==-1:return emit(i,j-1)
  return emit(i,k-1)+[(k,j)]+emit(k+1,j-1)
 return np.asarray(emit(0,n-1),np.int64).reshape(-1,2)

def features(e,rna):
 n=len(e['X'])
 x=np.zeros((n,20))
 if rna:
  seq=e['seq']
  x[:,:4]=np.eye(4)[['ACGU'.index(c) for c in seq]]
  edges=pairs(seq)
  g=np.eye(n,k=1)+np.eye(n,k=-1)
  for a,b in edges:g[a,b]=g[b,a]=1.5
  pos=np.arange(n)[:,None]*2*np.pi/2**np.arange(2,10)
  x[:,4:]=np.column_stack([np.sin(pos),np.cos(pos)])
 else:
  edges=e['chords']
  x[:,:5]=np.eye(5)[[[1,6,7,8,9].index(i) for i in e['elements']]]
  g=np.zeros((n,n))
  for (a,b),order in zip(edges,e['orders']):g[a,b]=g[b,a]=order
  x[:,5:10]=np.eye(5)[(g>0).sum(1)]
  x[:,10:15]=(g@x[:,:5])/4
  x[:,15:20]=(g@x[:,10:15])/4
 # The random field depends only on the input graph.
 seed=int(sha(g.astype('<f4').tobytes())[:8],16)
 rng=np.random.default_rng(seed)
 L=np.linalg.cholesky(np.diag(g.sum(1)+.25)-g)
 v=solve_triangular(L.T,rng.normal(size=(n,256)),lower=False)
 v/=np.sqrt(np.mean(v*v,axis=1,keepdims=True))
 M=(v+.15*rng.normal(size=v.shape)).reshape(n,64,4).transpose(1,0,2).copy()
 used=set();matching=[]
 for a,b in edges:
  if a not in used and b not in used:
   matching.append((a,b));used.update([a,b])
 return dict(N=n,feats=x.astype('f'),M=M.astype('f'),X=e['X'].astype('f'),chords=edges,matching=np.array(matching,np.int64),id=e['id'])
def assemble():
 rna,mx=pickle.load(open('.cache/optimal.pkl','rb'))
 qm=pickle.load(open('.cache/qm.pkl','rb'))
 meta=dict(identity_max=float(mx),alignment='global +2/-1, gap open -8, extension -1. Identical columns divided by alignment length.',seed=42,source_rna='https://files.rcsb.org/download/{id}.cif.gz',source_qm='https://deepchemdata.s3-us-west-1.amazonaws.com/datasets/gdb9.tar.gz',archive_sha256=sha(Path('data/raw/qm9.tar.gz').read_bytes()),splits={})
 for task,groups,key in [('R1',rna,'pdb_rna'),('R2',qm,'mol3d')]:
  data={}
  ids={}
  for s,rows in groups.items():
   ids[s]=[{k:v for k,v in e.items() if k in ['seq','resolution','id','smiles','scaffold']} for e in rows]
   data[s]=[features(e,task=='R1') for e in rows]
   print(task,s,len(rows),flush=True)
  for s in ids:
   for j in ids:
    if s!=j:
     for field in (['id','seq'] if task=='R1' else ['id','smiles','scaffold']):
      assert not set(e[field] for e in ids[s])&set(e[field] for e in ids[j])
  p=Path(f'data/{key}_splits.json')
  p.write_text(json.dumps(ids,indent=2))
  meta['splits'][task]=dict(counts={k:len(v) for k,v in ids.items()},sha256=sha(p.read_bytes()),sizes={s:[min(e['N'] for e in es),max(e['N'] for e in es)] for s,es in data.items()})
  raw=pickle.dumps(data)
  Path(f'data/jobs/{task}.pkl').write_bytes(raw)
  meta[task]=sha(raw)
 Path('results/public.json').write_text(json.dumps(meta,indent=2,allow_nan=False))
if __name__=='__main__':assemble()
