"""Cloud search. Visibility screens use explicit feasible assigned bases."""
import itertools, json, math
from pathlib import Path
import numpy as np
import sys
cpu='--cpu' in sys.argv
if not cpu:
    import torch as t
    t.set_default_dtype(t.float64)
    assert 'RTX PRO 6000' in t.cuda.get_device_name()
rng=np.random.default_rng(7461)
tri=list(itertools.combinations(range(7),3))
def unit(z):
    return z/np.linalg.norm(z,axis=-1,keepdims=True)
omega=np.exp(2j*np.pi/3)
hes=unit(np.array([np.roll([0,1,-omega**j],k) for k in range(3) for j in range(3)])[:7])
trine=unit(np.array([[1,omega**j,0] for j in range(3)]+[[1,0,omega**j] for j in range(3)]+[[0,0,1]]))
flag=unit(np.array([[1,0,0]]+[[0,1,omega**j] for j in range(3)]+[[0,1,-omega**j] for j in range(3)]))
def conditioned(z):
    z=unit(z)
    e,u=np.linalg.eigh(z.conj().swapaxes(-1,-2)@z)
    h=(u*np.sqrt(np.maximum(e,e[:,-1:]/1.999999)/e)[:,None,:])@u.conj().swapaxes(-1,-2)
    a=z@h
    return unit(a),np.sum(abs(a)**2,-1)
def scores_cpu(z):
    a=z[:,tri,:].swapaxes(-1,-2)
    adj=lambda x:x.conj().swapaxes(-1,-2)
    def polar(x):
        u,_,v=np.linalg.svd(x,full_matrices=False)
        return u@v
    err=1-abs((polar(a).conj()*a).sum(-2))**2
    loss=np.zeros((*a.shape[:-2],3,3,3),complex)
    for i in range(3):
        q=a[...,i:i+1]; pair=a[...,:,[ (i+1)%3,(i+2)%3 ]]
        cols=polar(pair-q@(adj(q)@pair))
        for h in range(2):
            j=(i+1+h)%3; r=a[...,j:j+1]; b=cols[...,h:h+1]
            b=b-r@(adj(r)@b);loss[...,j,:,:]+=b@adj(b)/3
    anch=1-3*np.linalg.eigvalsh(loss)[...,-1].max(-1)
    return np.stack((abs(np.linalg.det(a))**2,anch,np.maximum(anch,1-3*err.max(-1))),-1).max(1)
def scores(z):
    if cpu:return scores_cpu(z)
    a=t.as_tensor(z,device='cuda')[:,tri,:].transpose(-1,-2)
    d=t.linalg.det(a).abs().square()
    u,s,v=t.linalg.svd(a); basis=u@v
    err=1-(basis.conj()*a).sum(-2).abs().square()
    full=1-3*err.amax(-1)
    loss=t.zeros_like(a.unsqueeze(-3).expand(*a.shape[:-2],3,3,3)).clone()
    for i in range(3):
        q=a[...,i:i+1]; pair=a[...,:,[ (i+1)%3,(i+2)%3 ]]
        projected=pair-q@(q.mH@pair)
        u,s,v=t.linalg.svd(projected); columns=u[...,:2]@v
        for h in range(2):
            j=(i+1+h)%3; r=a[...,j:j+1]; b=columns[...,h:h+1]
            b=b-r@(r.mH@b);loss[...,j,:,:]+=b@b.mH/3
    anch=1-3*t.linalg.eigvalsh(loss)[...,-1].amax(-1)
    return t.stack((d,anch,t.maximum(anch,full)),-1).amax(1).cpu().numpy()
noise=lambda: rng.normal(size=(1024,7,3))+1j*rng.normal(size=(1024,7,3))
z=noise()
for i,f in enumerate((hes,trine,flag)):
    z[128*i:128*(i+1)]=f+.08*z[128*i:128*(i+1)]
    z[128*i]=f
z,w=conditioned(z); rows=[]
for k in range(3):
    q=z.copy();weights=w.copy()
    def evaluate(a):return np.concatenate([scores(x) for x in np.array_split(a,16)])
    val=evaluate(q)[:,k]
    for step in (.07,.04,.02,.01):
        pert,pw=conditioned(q+step*noise());v=evaluate(pert)[:,k]
        mask=v<val;q[mask]=pert[mask];weights[mask]=pw[mask];val=np.minimum(v,val)
    rows.append(dict(values=val.tolist(),r=q.real.tolist(),im=q.imag.tolist(),w=weights.tolist()))
    print('FLOAT_STAGE',k,float(val.min()),flush=True)
np.savez_compressed('scan.npz',r=np.array([a['r'] for a in rows])+1j*np.array([a['im'] for a in rows]),w=[a['w'] for a in rows],scores=[a['values'] for a in rows])
