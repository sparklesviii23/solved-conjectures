# (c) 2026 Vlad-Andrei Pomirleanu
"""One all-stream Adam update of a differentiable byte-syndrome predictor."""
import time
import numpy as np
from common import checksum, ptr, budget
from codec import lib, P, I, starts, words
import device

PARAMS = 64*64 + 8*64*256 + 8*256
TIMES = ("pyramid_s","forward_s","backward_s","adam_s","mean_nats","top1",
         "gradient_norm","update_norm","leaves","target_count","reversed_merges",
         "tile_bytes","pyramid_bytes")

def initial(seed):
    w=np.random.default_rng(seed).standard_normal(PARAMS,dtype="f")*.07
    w[-2048:]=0
    return w

def step(seq,seed=0,trace=False,metal=True):
    x,n,d=words(seq)
    if n<=0 or n>100_000_000 or x.itemsize!=1 or d!=1 or (trace and n>100000):
        raise ValueError("Invalid training extent")
    t=time.perf_counter()
    if metal:
        _,ix=device.compact(x,False)
    else:
        ix=starts(x)
    boundary=time.perf_counter()-t
    count=len(ix)-1
    w=initial(seed)
    g,m,v=(np.zeros_like(w) for _ in range(3))
    stats=np.empty(len(TIMES),"d")
    a=np.empty((count,64),"f") if trace else None
    y=np.empty((count,8),"u1") if trace else None
    f=lib().tk_step
    f.argtypes=[P,I,P,I]+[P]*7
    f.restype=I
    err=f(ptr(x),n,ptr(ix),count,ptr(w),ptr(g),ptr(m),ptr(v),ptr(stats),
          ptr(a) if trace else None, ptr(y) if trace else None)
    if err:
        raise ArithmeticError(f"Step failure {err}")
    elapsed=time.perf_counter()-t
    data=dict(zip(TIMES,map(float,stats)),n=n,count=count,seed=seed,params=PARAMS,
              boundary_s=boundary,total_s=elapsed,rate=n/elapsed,peaks=budget(),
              gradient_sha256=checksum(g),state_sha256=checksum(w),
              starts_sha256=checksum(ix),head_scratch_bytes=512*256*4)
    if trace:
        return data, (a,y,w,g,m,v,ix)
    return data

def reference(n=5573):
    import torch
    torch.set_num_threads(2)
    raw=np.random.default_rng(907).bytes(n)
    data,(a,y,w,g,m,v,ix)=step(raw,trace=True)
    wt=torch.tensor(initial(0),dtype=torch.float64,requires_grad=True)
    h=torch.tanh(torch.from_numpy(a).double()@wt[:4096].view(64,64))
    logits=torch.einsum("nd,hdv->nhv",h,wt[4096:-2048].view(8,64,256))+wt[-2048:].view(8,256)
    loss=torch.nn.functional.cross_entropy(logits.reshape(-1,256),torch.from_numpy(y).long().flatten())
    loss.backward()
    ref=wt.grad.detach().numpy()
    updated=wt.detach().numpy()-.001*ref/(np.abs(ref)+1.e-8)
    def ppm(x,y):
        return float(1.e6*np.linalg.norm(x-y)/np.linalg.norm(y))
    return dict(loss_abs=abs(loss.item()-data["mean_nats"]),grad_ppm=ppm(g,ref),
                adam_ppm=ppm(w,updated),positions=len(ix)-1)
