"""Full 35-multiset qutrit SDP. GPU solves the visibility program by Douglas–Rachford splitting."""
import itertools,json
from pathlib import Path
import numpy as np
import torch as T
from full_sdp import FullSDP,B


base=Path(__file__).resolve().parent
T.set_default_dtype(T.float64)
assert 'RTX PRO 6000' in T.cuda.get_device_name()
device='cuda'
def gpu(x): return T.as_tensor(x,device=device)
def report(*x):print(*x,flush=True)
raw=np.array(json.loads((base/'case63.json').read_text())['frame'])
r=raw[:,:,0]+1j*raw[:,:,1]
e=r[:,:,None]*r[:,None,:].conj()
trip=list(itertools.combinations_with_replacement(range(5),3))
labels=np.asarray(trip).reshape(-1)
slots=len(labels)
# Orthogonal projection: sum of each triple's three slot matrices is scalar I,
# each slot trace is equal. In addition the five label marginals must match.
group=np.kron(np.eye(35),np.ones((3,3))/3)
L=np.eye(5)[labels].T
def maps(K):
    R=K@L.T@np.linalg.pinv(L@K@L.T)
    return gpu(K-R@L@K),gpu(R)
p0,h0=maps(group);p1,h1=maps(np.eye(slots)-group)
basis=gpu(B)
def coords(X):return T.einsum('...ij,kji->...k',X,basis).real
def matrix(X):return X.to(basis.dtype)@basis.reshape(9,9)
def affine(z,E,w):
    # Scalar marginal fixed by frame traces. The variable v is free in the other eight coordinates.
    scalar=p0@z[:,:,:1]+h0@E[:,:,:1]
    f=p1@z[:,:,1:]
    direction=h1@E[:,:,1:]
    opt=(w+(direction*z[:,:,1:]).sum((1,2)))/(1+direction.square().sum((1,2)))
    return T.cat([scalar,f+opt[:,None,None]*direction],2),opt
def optimize(effects,steps):
    E=coords(effects);batch=len(E)
    z=T.zeros((batch,slots,9),device=device);w=T.zeros(batch,device=device)
    for it in range(steps):
        # Prox for cone indicator minus 0.02*v. PSD projection in physical Hilbert-Schmidt norm.
        eig,U=T.linalg.eigh(matrix(z).reshape(batch,slots,3,3))
        x=coords((U*eig.clamp_min(0).unsqueeze(-2))@U.mH)
        v=w+.02
        y,w2=affine(2*x-z,E,2*v-w)
        z+=y-x;w+=w2-v
    return v,(y-x).abs().amax(dim=(1,2))
if __name__=='__main__':
    s=FullSDP(5)
    v=s.solve(e)
    report('CLOUD_FULL',T.cuda.get_device_name(),v,s.last_status)
    val,res=optimize(gpu(e[None]),2400)
    report('CUDA_FULL_63',val.tolist(),res.tolist())
    T.manual_seed(63075)
    frames=0;worst=2;maxres=0
    for batch in range(8):
        raw=T.randn((16,5,3),dtype=T.complex128,device=device)
        if batch>=4:
            raw=gpu(r)[None]+raw*(.01,.04,.12,.35)[batch-4]
        Q,_=T.linalg.qr(raw)
        effects=Q.unsqueeze(-1)*Q.conj().unsqueeze(-2)
        val,res=optimize(effects,320)
        worst=min(worst,float(val.min()));maxres=max(maxres,float(res.max()));frames+=len(val)
        report('REGION_BATCH',batch,float(val.min()),float(res.max()))
    report('REGION_FLOAT',frames,worst,maxres)
