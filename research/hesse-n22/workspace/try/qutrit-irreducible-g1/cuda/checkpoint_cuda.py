from pathlib import Path
import sys,json,numpy as np,torch
root=Path('n22-dec02'); sys.path.insert(0,str(root/'try/qutrit-core4-proof'))
from pg import lift
from itertools import chain
g=torch.Generator(device='cuda').manual_seed(52314)
print('float',torch.cuda.get_device_name(),torch.__version__,flush=True)
for n in (4,5,6,7,8,9,10,12):
 data=json.loads((root/f'try/qutrit-irreducible-g1/n{n}.json').read_text()); counts=[]; best=[]
 for rule in ('G1','CAY','Core-4','frame'):
  mats=[]; rays=[]; vals=[]
  for d in data:
   R=np.array(d['re'])+1j*np.array(d['im']); c=np.array(d['c']); P=R[:,:,None]*R[:,None,:].conj()
   Y=np.eye(3)-P if rule=='frame' else lift(R,np.array(d['rules'][rule][1])); mats.append(np.einsum('n,nij,nab->iajb',c,P,Y).reshape(9,9)); rays.append(R)
  for i in range(0,len(data),16):
   H=torch.tensor(np.array(mats[i:i+16]),device='cuda'); X=torch.randn((len(H),512,3),dtype=torch.complex128,device='cuda',generator=g); V=torch.cat([torch.tensor(np.array(rays[i:i+16]),device='cuda'),X],1)
   for it in range(161):
    V=V/torch.linalg.vector_norm(V,dim=2,keepdim=True); vv=(V.unsqueeze(-1)*V.unsqueeze(-2)).flatten(2); hv=vv@H.transpose(1,2)
    if it==160: vals.extend((vv.conj()*hv).sum(-1).real.min(1).values.cpu().tolist()); break
    h=hv.reshape(*V.shape,3); grad=((h+h.transpose(-1,-2))@V.conj().unsqueeze(-1)).squeeze(-1); V=V-.7*(grad-(V.conj()*grad).sum(-1,keepdim=True).real*V)
  elig=[i for i,v in enumerate(vals) if v>43253/(15865060 if rule=='frame' else 4759518)]; counts.append(len(elig)); best.append(min([(data[i]['rules']['G1' if rule=='frame' else rule][0],i) for i in elig],default=None)); Path(f'phase1b-gpu/axes{n}-{rule}.json').write_text(json.dumps(vals))
 print('float',n,len(data),counts,best,flush=True)
