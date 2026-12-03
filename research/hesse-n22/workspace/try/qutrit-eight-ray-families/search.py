from families import orientation
from budget import geometry,loss,proj,tr
import torch as T
import numpy as np
from pathlib import Path
import json
T.set_default_dtype(T.float64)
assert 'RTX PRO 6000' in T.cuda.get_device_name()
print('EIGHT_DEVICE',T.cuda.get_device_name(),flush=True)
rng=T.Generator(device='cuda').manual_seed(42011)
rank=[]
for start in range(0,512,32):
    raw=[[[complex(x,y) for x,y in row] for row in orientation(i)] for i in range(start,start+32)]
    r=T.tensor(raw,device='cuda',dtype=T.complex128)/3**.5
    c=T.full(r.shape[:2],3/8,device='cuda')
    ix,W,m=geometry(c,r)
    Q=T.eye(3,device='cuda')-proj(r)
    scores=[]
    # Shared ensemble: isotropic cost, four anisotropy strengths and two orbit biases.
    for cost in range(9):
        if cost==0:
            Y=Q
        else:
            h=T.randn((*r.shape,1),device='cuda',dtype=r.dtype,generator=rng)
            h=(Q@h).squeeze(-1)
            h=h/T.linalg.vector_norm(h,dim=-1,keepdim=True)
            alpha=(.15,.35,.60,.85)[(cost-1)%4]
            Y=(1-alpha)*Q+2*alpha*proj(h)
            Y[:, :4] *= (1.3 if cost>4 else 1/1.3)
        local=loss(Y,ix,W,r)
        row=[]
        for k in range(9):
            lam=1/3+k/24
            weights=c.clone();weights[:,:4]=3*lam/4;weights[:,4:]=3*(1-lam)/4
            mass=m*(weights[:,ix]/c[:,ix]).prod(-1)
            row.append((mass*local).sum(1)/(weights*tr(Y)).sum(1))
        scores.append(T.stack(row,dim=-1))
    vals=T.stack(scores,dim=1).reshape(len(r),-1)
    best,idx=vals.max(1)
    rank.extend((float(v),start+i,int(k)//9,int(k)%9) for i,(v,k) in enumerate(zip(best.tolist(),idx.tolist())))
rank.sort(reverse=True)
Path(__file__).with_name('ranking.json').write_text(json.dumps(rank))
print('EIGHT_TOP',rank[:5],flush=True)
