"""© 2026 Vlad-Andrei Pomirleanu. Tiled online attention with pair bias."""
import torch
import triton
import triton.language as tl


@triton.jit
def online(Q,K,V,Bias,Out,N,H:tl.constexpr,D:tl.constexpr,BM:tl.constexpr,BN:tl.constexpr):
    # Q already includes the inverse head-width scale.
    ih=tl.program_id(1)
    j=tl.program_id(0)*BM+tl.arange(0,BM)
    d=tl.arange(0,D)
    off=(ih*N+j[:,None])*D+d[None,:]
    q=tl.load(Q+off,j[:,None]<N,other=0.)
    acc=tl.zeros([BM,D],tl.float32)
    maximum=tl.full([BM],-float("inf"),tl.float32)
    norm=tl.zeros([BM],tl.float32)
    for start in range(0,N,BN):
        col=start+tl.arange(0,BN)
        addr=(ih*N+col[:,None])*D+d[None,:]
        k=tl.load(K+addr,col[:,None]<N,other=0.)
        v=tl.load(V+addr,col[:,None]<N,other=0.)
        bias=tl.load(Bias+((ih%H)*N+j[:,None])*N+col[None,:],(j[:,None]<N)&(col[None,:]<N),other=0.)
        s=tl.dot(q,tl.trans(k),input_precision="ieee")+bias
        s=tl.where(col[None,:]<N,s,-float("inf"))
        peak=tl.maximum(maximum,tl.max(s,1))
        alpha=tl.exp(maximum-peak)
        p=tl.exp(s-peak[:,None])
        norm=norm*alpha+tl.sum(p,1)
        acc=acc*alpha[:,None]+tl.dot(p.to(v.dtype),v,input_precision="ieee")
        maximum=peak
    tl.store(Out+off,acc/norm[:,None],j[:,None]<N)


def apply(q,k,v,bias):
    n,h,_,d=q.shape
    out=torch.empty_like(q.contiguous())
    online[(triton.cdiv(n,32),n*h)](q.contiguous(),k.contiguous(),v.contiguous(),bias.contiguous(),out,n,h,d,32,64)
    return out
