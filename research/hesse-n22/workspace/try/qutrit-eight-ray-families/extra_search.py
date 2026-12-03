"""Independent generic eight-outcome challenge plus perturbed winning-orientation replay."""
from pathlib import Path
import sys
import torch as T
from budget import geometry,loss,proj,tr
from families import orientation
T.set_default_dtype(T.float64)
assert 'RTX PRO 6000' in T.cuda.get_device_name()
T.manual_seed(20261203)
def whiten(X):
    eig,U=T.linalg.eigh(X.mT@X.conj())
    return ((U*eig.rsqrt().unsqueeze(-2))@U.mH@X.mT).mT
device='cuda'
rho=float(sys.argv[1])
r0=T.tensor([[complex(a,b) for a,b in row] for row in orientation(70)],device=device)/3**.5
for mode in ('generic','tube'):
    high=0.; eligible=0; rank8=0
    for batch in range(32):
        u=T.randn((32,8,3),device=device,dtype=T.complex128)
        if mode=='tube':
            lam=T.rand(32,1,device=device)/3+1/3
            c0=T.cat([lam.repeat(1,4),(1-lam).repeat(1,4)],1)*.75
            u=c0.sqrt()[:,:,None]*r0+rho*u/20
        X=whiten(u)
        c=X.abs().square().sum(-1);r=X/c.sqrt()[:,:,None]
        if mode=='tube':
            assert (r-r0).norm(dim=-1).max()<rho and (c-c0).abs().max()<rho
        mask=c.min(-1).values>=.1
        eligible+=int(mask.sum())
        ix,W,m=geometry(c,r);Q=T.eye(3,device=device)-proj(r)
        gram=(r@r.mH).abs().square()
        rank8+=int(((T.linalg.eigvalsh(gram)[:,0]>1e-12)&mask).sum())
        for cost in range(9):
            Y=Q
            if cost:
                z=(Q@T.randn((*r.shape,1),device=device,dtype=r.dtype)).squeeze(-1)
                z=z/T.linalg.vector_norm(z,dim=-1,keepdim=True)
                alpha=(.15,.35,.60,.85)[(cost-1)%4]
                Y=(1-alpha)*Q+2*alpha*proj(z)
                Y[:,:4]*=1.3 if cost>4 else 1/1.3
            vals=(m*loss(Y,ix,W,r)).sum(1)/(c*tr(Y)).sum(1)
            vals[~mask]=-1
            if vals.max()>high:
                high=float(vals.max());j=int(vals.argmax())
                T.save(dict(c=c[j].cpu(),r=r[j].cpu(),y=Y[j].cpu()),Path(__file__).with_name(mode+'-worst.pt'))
    print('EXTRA_SCAN',mode,eligible,rank8,high,flush=True)
