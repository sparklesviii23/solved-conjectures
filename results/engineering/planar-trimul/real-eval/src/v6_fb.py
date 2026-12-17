"""© 2026 Vlad-Andrei Pomirleanu. Split softmax with centered keys."""
import math
import torch
from src.v6_real_ops import eig


def factors(bias,randomized=False):
    offset=bias.amax((-1,-2),keepdim=True)
    x=(bias-offset).float().exp()
    if randomized:
        rng=torch.Generator(device=x.device).manual_seed(101)
        p=torch.randn(x.size(-1),20,device=x.device,generator=rng)
        q=torch.linalg.qr(x@p).Q
        for _ in range(2):
            q=torch.linalg.qr(x@(x.mT@q)).Q
        u,s,v=torch.linalg.svd(q.mT@x,full_matrices=False)
        u=q@u
    else:
        u,s,v=torch.linalg.svd(x,full_matrices=False)
    return (u[...,:12]*s[...,None,:12]),v[...,:12,:].mT,offset


def feature_maps(q,k):
    d=q.size(-1)
    axes=eig(k.mT@k)[1][...,:4]
    a,b=q@axes,k@axes
    def lift(x):
        outer=(x.unsqueeze(-1)*x.unsqueeze(-2)).flatten(-2)/math.sqrt(2.)
        return torch.cat([torch.ones_like(x[...,:1]),x,outer],-1)
    return a,b,lift(a*d**.25),lift(b/d**.25)


def positive(q,k):
    d=q.size(-1)
    rng=torch.Generator(device=q.device).manual_seed(101)
    g=torch.randn(d,d,device=q.device,generator=rng)
    w=(torch.linalg.qr(g).Q*g.norm(dim=0))[:,:16]
    def f(x):
        return (x@w-.5*x.square().sum(-1,True)).exp()/4
    return f(q*d**.25),f(k/d**.25)


def audit_layer(m,x):
    from src.v6_flash import apply
    n=x.shape[-2]
    x=m.layer_norm(x.reshape(n,n,-1))
    q,k,v=m.mha._prep_qkv(x,x)
    bias=m.linear(x).movedim(-1,0).contiguous()
    ref=apply(q,k,v,bias)
    u,w,offset=factors(bias)
    approx=u@w.mT
    acc={}
    # Explicit complementary weights isolate approximation error from
    # reduction-order effects. This path is not a scaling benchmark.
    for i in range(0,n,8):
        sl=slice(i,i+8)
        z=q[sl]
        kc=k[sl]-k[sl].mean(-2,True)
        logits=z@kc.mT+bias-offset
        a,b,f,g=feature_maps(z,kc)
        fp,gp=positive(z,kc)
        picks={'proxy':(a@b.mT+bias).topk(64).indices,
               'oracle':logits.topk(64).indices,
               'shared':bias.topk(64).indices.expand(len(z),-1,-1,-1)}
        denom=ref[sl].square().sum()
        for name,l,r in [('taylor',f,g),('positive',fp,gp)]:
            sea=(l@r.mT)*approx
            for kind,idx in picks.items():
                scores=logits.gather(-1,idx)
                scale=scores.amax(-1,True).clamp_min(0)
                for count in (16,32,64):
                    ids=idx[...,:count]
                    weights=(sea*(-scale).exp()).scatter_(-1,ids,(scores[...,:count]-scale).exp())
                    norm=weights.sum(-1,True)
                    y=(weights@v[sl])/norm
                    key=f'{kind}_{name}_{count}'
                    row=torch.stack([(y-ref[sl]).square().sum().double(),denom.double(),(norm<=0).sum().double()])
                    acc[key]=acc.get(key,0)+row
    return {key:dict(error=float((row[0]/row[1]).sqrt()) if row.isfinite().all() else None,
                     nonpositive=int(row[2])) for key,row in acc.items()}


def shared(q,k,v,bias,count):
    # Shared bias selection and fixed-width randomized SVD. No cubic selector.
    if bias.ndim==4:
        assert (bias==bias[:1]).all()
        bias=bias[0]
    n,h,_,d=q.shape
    u,w,offset=factors(bias,True)
    bf,idx=bias.topk(count)
    heads=torch.arange(h,device=q.device)[:,None,None]
    wf=(u[:,:,None,:]*w[heads,idx]).sum(-1)
    result=torch.empty_like(q)
    step=max(1,2**21//(n*count*h))
    for start in range(0,n,step):
        sl=slice(start,start+step)
        z=q[sl].float()
        kc=k[sl].float()
        kc=kc-kc.mean(-2,True)
        val=v[sl].float()
        val=torch.cat([val,torch.ones_like(val[...,:1])],-1)
        _,_,f,g=feature_maps(z,kc)
        def select(a):
            return a[:,heads,idx]
        exact=((select(kc)*z.unsqueeze(-2)).sum(-1)+bf.float()-offset.float())
        mu=exact.amax(-1,True).clamp_min(0)
        weights=(exact-mu).exp()-(select(g)*f.unsqueeze(-2)).sum(-1)*wf*(-mu).exp()
        correction=(weights.unsqueeze(-2)@select(val)).squeeze(-2)
        left=(u.unsqueeze(-1)*f.unsqueeze(-2)).flatten(-2)
        right=(w.unsqueeze(-1)*g.unsqueeze(-2)).flatten(-2)
        if q.dtype==torch.float16:
            sea=(left.half()@(right.half().mT@val.half())).float()
        else:
            sea=left@(right.mT@val)
        out=sea*(-mu).exp()+correction
        result[sl]=out[...,:-1]/out[...,-1:]
    return result


def proxy64(q,k,v,bias,count):
    # Explicit reference ablation, including cubic rank-four key selection.
    if bias.ndim==4:
        assert (bias==bias[:1]).all()
        bias=bias[0]
    offset=bias.amax((-1,-2),keepdim=True)
    u,s,vh=torch.linalg.svd((bias-offset).exp(),full_matrices=False,driver='gesvd')
    approx=(u[...,:12]*s[...,None,:12])@vh[...,:12,:]
    result=torch.empty_like(q)
    for start in range(0,len(q),64):
        sl=slice(start,start+64)
        z=q[sl]
        kc=k[sl]-k[sl].mean(-2,True)
        a,b,f,g=feature_maps(z,kc)
        ids=(a@b.mT+bias).topk(count).indices
        scores=(z@kc.mT+bias-offset).gather(-1,ids)
        scale=scores.amax(-1,True).clamp_min(0)
        weights=((f@g.mT)*approx*(-scale).exp()).scatter_(-1,ids,(scores-scale).exp())
        result[sl]=(weights@v[sl])/weights.sum(-1,True)
    return result
