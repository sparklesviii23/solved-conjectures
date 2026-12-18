"""Public coordinate sets. Vlad-Andrei Pomirleanu."""
import numpy as np
from pathlib import Path
import gemmi,json,hashlib,pickle,tarfile
from Bio.Align import PairwiseAligner
from scipy.sparse.csgraph import connected_components
from scipy.optimize import milp,LinearConstraint,Bounds
def rna():
 rows=[]
 for p in sorted(Path('data/raw/pdb').glob('*.gz')):
  b=gemmi.cif.read(str(p)).sole_block()
  s=gemmi.make_structure_from_block(b)
  seq=''.join(gemmi.cif.as_string(b.find_value('_entity_poly.pdbx_seq_one_letter_code_can')).split()).upper()
  if not set(seq)<=set('ACGU') or not 40<=len(seq)<=320:continue
  chains=[c.get_polymer() for c in s[0] if len(c.get_polymer())]
  if len(chains)!=1 or len(chains[0])!=len(seq):continue
  try:
   xyz=np.array([[list(r[a][0].pos) for a in ("C4'","C1'")] for r in chains[0]])
  except (IndexError,KeyError,RuntimeError):continue
  if not np.isfinite(xyz).all():continue
  rows.append(dict(id=b.name,seq=seq,X=xyz[:,0],C1=xyz[:,1],resolution=s.resolution))
 print('eligible',len(rows),flush=True)
 a=PairwiseAligner(mode='global',match_score=2,mismatch_score=-1,open_gap_score=-8,extend_gap_score=-1)
 identity=np.eye(len(rows))
 for i,x in enumerate(rows):
  for j in range(i):
   al=a.align(x['seq'],rows[j]['seq'])[0]
   identity[i,j]=identity[j,i]=al.counts().identities/al.length
 k,g=connected_components(identity>.4,directed=False)
 print('clusters',k,sorted(np.bincount(g),reverse=True)[:12],flush=True)
 pickle.dump((rows,g,identity),open('.cache/rna.pkl','wb'))
if __name__=='__main__':rna()

def select():
 rows,g,ident=pickle.load(open('.cache/rna.pkl','rb'))
 rng=np.random.default_rng(42)
 mask=[sum(1<<int(j) for j in np.flatnonzero(x>.4)) for x in ident]
 allids=(1<<len(rows))-1
 def idx(bits):
  return [i for i in range(len(rows)) if (bits>>i)&1]
 best=0
 for rep in range(5000):
  eligible=allids
  groups=[]
  for count in ([30,40] if rep%2 else [40,30]):
   chosen=0
   banned=0
   pool=idx(eligible)
   if len(pool)<count:break
   noise=rng.uniform(0,8,len(pool)).tolist()
   for _ in range(count):
    cand=min(range(len(pool)),key=lambda j:(mask[pool[j]]&eligible&~banned).bit_count()+noise[j])
    i=pool.pop(cand)
    noise.pop(cand)
    chosen|=1<<i
    banned|=mask[i]
   eligible&=~banned
   groups.append(idx(chosen))
  if len(groups)==2 and eligible.bit_count()>best:
   best=eligible.bit_count()
   va,te=sorted(groups,key=len)
   answer=dict(train=idx(eligible)[:150],val=va,test=te)
   if best>=150:break
 print('train capacity',best,flush=True)
 for s in answer:
  print(s,len(answer[s]),np.mean([len(rows[i]['seq']) for i in answer[s]]))
 mx=max(ident[np.ix_(v,w)].max() for k,v in answer.items() for j,w in answer.items() if k!=j)
 assert mx<=.4
 print('max identity',mx)
 pickle.dump(({s:[rows[i] for i in v] for s,v in answer.items()},mx),open('.cache/chosen.pkl','wb'))

def qm():
 from rdkit import Chem,RDLogger
 from rdkit.Chem.Scaffolds import MurckoScaffold
 RDLogger.DisableLog('rdApp.warning')
 rng=np.random.default_rng(42)
 rows=[]
 seen=set()
 with tarfile.open('data/raw/qm9.tar.gz') as tar:
  for i,m in enumerate(Chem.ForwardSDMolSupplier(tar.extractfile('gdb9.sdf'),removeHs=False)):
   if m is None or m.GetNumAtoms()<16:continue
   sm=Chem.MolToSmiles(Chem.RemoveHs(m),isomericSmiles=False)
   if sm in seen:continue
   seen.add(sm)
   sc=MurckoScaffold.MurckoScaffoldSmiles(mol=Chem.RemoveHs(m))
   if not sc:continue
   edges=np.array([(b.GetBeginAtomIdx(),b.GetEndAtomIdx()) for b in m.GetBonds()],np.int64)
   rows.append(dict(id=i+1,scaffold=sc,smiles=sm,X=m.GetConformer().GetPositions(),elements=[a.GetAtomicNum() for a in m.GetAtoms()],orders=[b.GetBondTypeAsDouble() for b in m.GetBonds()],chords=edges))
   if len(rows)>=12000:break
 print('eligible',len(rows),flush=True)
 rng.shuffle(rows)
 groups={}
 for e in rows:groups.setdefault(e['scaffold'],[]).append(e)
 split={}
 for s,count in [('test',500),('val',300),('train',2000)]:
  split[s]=[]
  while len(split[s])<count:
   k=list(groups)[int(rng.integers(len(groups)))]
   split[s]+=groups.pop(k)[:min(40,count-len(split[s]))]
  rng.shuffle(split[s])
  print(s,len(split[s]),len(set(e['scaffold'] for e in split[s])))
 pickle.dump(split,open('.cache/qm.pkl','wb'))
