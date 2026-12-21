# (c) 2026 Vlad-Andrei Pomirleanu
"""Quantized H64 descriptor pairs with a reversible straight-through cotangent."""
import numpy as np
from common import meter
import device

SCALE=16384
H=np.array([[(-1 if (i&j).bit_count()%2 else 1) for i in range(64)] for j in range(64)],"i4")

def input_basis(x):
    q=np.clip(np.rint(x.view("i4").astype("d")/256),-127,127).astype("i4")
    return np.clip(np.rint((q@H)/8),-127,127).astype("i4")

def quantize(w):
    return np.clip(np.rint(w*256),-127,127).astype("i4")

def apply(x,w):
    return (input_basis(x)@quantize(w)).view("u4")

def forward(a,b,w):
    r=b-apply(a,w[0])
    s=a+apply(r,w[1])
    return s,r

def device_forward(a,b,w,gpu):
    # Signed bytes and integer partial sums below 2^24 are exactly representable.
    def tensor(x,v):
        q=np.clip(np.rint(x.view("i4").astype("d")/256),-127,127).astype("f")
        z=device.mm(q,H,gpu)
        z=np.clip(np.rint(z/8),-127,127)
        prod=device.mm(z,quantize(v),gpu)
        return prod.astype("i4").view("u4")
    r=b-tensor(a,w[0])
    return a+tensor(r,w[1]),r

def inverse(s,r,w):
    a=s-apply(r,w[1])
    b=r+apply(a,w[0])
    return a,b

def pull(s,r,w,ds,dr,backend):
    """Use only the two output words, parameters and their terminal covectors."""
    if backend not in ("Metal","Accelerate"):
        raise ValueError(backend)
    def mm(x,y):
        return device.mm(x,y,backend=="Metal")
    def transpose(x,v,cot):
        dx=mm(mm(cot,quantize(v).T.astype("f")/256),H.astype("f")/8)
        dw=mm(input_basis(x).T.astype("f")/64,cot)
        return dx,dw
    a=s-apply(r,w[1])
    add,du=transpose(r,w[1],ds)
    db=dr+add
    inc,dp=transpose(a,w[0],-db)
    da=ds+inc
    b=r+apply(a,w[0])
    return a,b,da,db,np.stack([dp,du])

def unpack(v):
    return v.view("i4").astype("f")/SCALE

def independent(a,b,w,ds,dr,kind):
    if kind=="PyTorch":
        import torch as t
        t.set_num_threads(2)
        make=lambda x:t.from_numpy(x.copy())
        stop=lambda z:z.detach()
        def grad(f,args):
            args=[v.requires_grad_(True) for v in args]
            loss,outputs=f(*args)
            g=t.autograd.grad(loss,args)
            return [x.detach().numpy() for x in (*outputs,*g)]
    elif kind=="MLX":
        import mlx.core as t
        t.set_default_device(t.cpu)
        make=t.array
        stop=t.stop_gradient
        def grad(f,args):
            (_,outputs),g=t.value_and_grad(f,argnums=(0,1,2))(*args)
            t.eval(outputs,g)
            meter("array",t.get_active_memory()+t.get_cache_memory())
            return [np.array(x) for x in (*outputs,*g)]
    else:
        raise ValueError(kind)
    h=make(H.astype("f")/8)
    cs,cr=make(ds),make(dr)
    def quant(x,scale):
        clipped=t.clip(t.round(x*scale),-127,127)/scale
        return x+stop(clipped-x)
    def projection(x,v):
        return quant(quant(x,64)@h,64)@quant(v,256)
    def loss(a,b,w):
        r=b-projection(a,w[0])
        s=a+projection(r,w[1])
        return (s*cs+r*cr).sum(),(s,r)
    return grad(loss,[make(unpack(a)),make(unpack(b)),make(w)])

def example(seed=9):
    rng=np.random.default_rng(seed)
    a=rng.integers(-9000,9000,(64,64),dtype="i4")
    b=(a//2+rng.integers(-2000,2000,(64,64),dtype="i4"))
    w=rng.standard_normal((2,64,64),dtype="f")*.02
    return a.view("u4"),b.view("u4"),w

def fit(a,b,w,steps=160):
    m=np.zeros_like(w)
    v=m.copy()
    losses=[]
    w=w.copy()
    for i in range(1,steps+1):
        s,r=forward(a,b,w)
        ds=unpack(s)-unpack(a)*.75
        dr=unpack(r)
        x,y,_,_,grad=pull(s,r,w,ds/4096,dr/4096,"Accelerate")
        assert np.array_equal(x,a) and np.array_equal(y,b)
        losses.append(float(np.mean(ds**2+dr**2)/2))
        m=.9*m+.1*grad
        v=.999*v+.001*grad**2
        w-=.001*(m/(1-.9**i))/(np.sqrt(v/(1-.999**i))+1.e-8)
    return w,losses

def ppm(u,v):
    return float(1.e6*np.linalg.norm(np.asarray(u,'d')-v)/max(1.e-30,np.linalg.norm(np.asarray(v,'d'))))

def parity():
    a,b,w=example()
    trained,loss=fit(a,b,w)
    rng=np.random.default_rng(998)
    report={}
    for state,weights in (("initial",w),("step160",trained)):
        ds,dr=rng.standard_normal((2,64,64),dtype="f")
        s,r=forward(a,b,weights)
        obs={}
        for kind in ("Accelerate","Metal"):
            ss,rr=device_forward(a,b,weights,kind=='Metal')
            assert np.array_equal(ss,s) and np.array_equal(rr,r)
            x,y,da,db,g=pull(ss,rr,weights,ds,dr,kind)
            assert np.array_equal(x,a) and np.array_equal(y,b)
            obs[kind]=[unpack(ss),unpack(rr),da,db,g]
        for kind in ("MLX","PyTorch"):
            obs[kind]=independent(a,b,weights,ds,dr,kind)
        pairs={}
        for i,k in enumerate(obs):
            for j in list(obs)[:i]:
                pair=[ppm(x,y) for x,y in zip(obs[k],obs[j])]
                pairs[k+" / "+j]=dict(forward_ppm=max(pair[:2]),
                                              cotangent_ppm=max(pair[2:4]),weight_ppm=pair[4])
        report[state]=pairs
    device.meter("engine",device.runtime().tk_active())
    return dict(pairs=report,fit_steps=len(loss),first=loss[0],last=loss[-1],
                peak_ppm=max(x for p in report.values() for r in p.values() for x in r.values()))

def array_starts(data,backend):
    """Independent tensor evaluation of every bounded-window potential."""
    raw=np.frombuffer(bytes(8)+data,"u1")
    n=len(data)
    if backend=="PyTorch":
        import torch
        x=torch.tensor(raw,dtype=torch.int64)
    elif backend=="MLX":
        import mlx.core as mx
        mx.set_default_device(mx.cpu)
        x=mx.array(raw,dtype=mx.uint32)
    else:
        raise ValueError(backend)
    def word(i):
        return sum(x[i+j:i+j+n+1]<<(8*j) for j in range(4))
    hi=word(4)
    mask=2**32-1
    h=(word(0)^((hi<<13)|(hi>>19))^0x54cdf665)&mask
    h=((h^(h>>16))*0x7feb352d)&mask
    h=((h^(h>>15))*0x846ca68b)&mask
    h=h^(h>>16)
    phi=np.asarray(h)
    cand=np.flatnonzero((phi[1:]<phi[:-1])&(phi[1:]<0x20000000))
    ix=[0] if n else []
    for i in cand:
        while i-ix[-1]>=16:
            ix.append(ix[-1]+16)
        if i-ix[-1]>=2:
            ix.append(int(i))
    while ix and n-ix[-1]>16:
        ix.append(ix[-1]+16)
    return np.array([*ix,n],dtype="u4")
