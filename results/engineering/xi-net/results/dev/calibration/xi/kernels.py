# (c) 2026 Vlad-Andrei Pomirleanu
"""Bounded incidence and grid contraction kernels."""
import torch
import triton
import triton.language as tl
from omega.cuda_grid import _grid, _restore


@triton.jit
def _incidence(ID, Valid, Rev, Slots, K:tl.constexpr, P:tl.constexpr):
    e=tl.program_id(0)
    i=e//K
    j=tl.load(ID+e).to(tl.int32)
    live=tl.load(Valid+e)
    a=tl.arange(0,P)
    u=tl.load(ID+i*K+a,mask=a<K,other=0)
    v=tl.load(ID+j*K+a,mask=a<K,other=0)
    va=tl.load(Valid+i*K+a,mask=a<K,other=0)
    vb=tl.load(Valid+j*K+a,mask=a<K,other=0)
    reverse=tl.min(tl.where((v==i)&vb,a,K),axis=0)
    tl.store(Rev+e,tl.where(live,j*K+reverse,e))
    hit=(u[:,None]==v[None,:]) & vb[None,:]
    pos=tl.min(tl.where(hit,a[None,:],K),axis=1)
    tl.store(Slots+e*K+a,tl.where(va & live,pos,K),mask=a<K)


def incidence(idx,valid):
    n,k=idx.shape
    rev=torch.empty_like(idx,memory_format=torch.contiguous_format)
    tri=torch.empty((n,k,k),device=idx.device,dtype=torch.uint8)
    _incidence[(n*k,)](idx.contiguous(),valid.contiguous(),rev,tri,k,triton.next_power_of_2(k),num_warps=1)
    return rev,tri


@triton.jit
def _intersection(A,B,Idx,T,Z,K:tl.constexpr,C:tl.constexpr,P:tl.constexpr,W:tl.constexpr):
    e=tl.program_id(0)
    i=e//K
    j=tl.load(Idx+e).to(tl.int32)
    a=tl.arange(0,P)
    c=tl.arange(0,W)
    v=tl.load(T+e*K+a,mask=a<K,other=K).to(tl.int32)
    use=(v[:,None]<K)&(c[None,:]<C)
    x=tl.load(A+(i*K+a[:,None])*C+c[None,:],mask=use,other=0.)
    y=tl.load(B+(j*K+v[:,None])*C+c[None,:],mask=use,other=0.)
    z=x*y
    top=tl.max(z.to(tl.int32,bitcast=True)&2147483647,axis=0)
    e0=top>>23
    frac=top&8388607
    sub=frac*0-148
    for bit in tl.static_range(5):
        d=16>>bit
        inc=frac>=(1<<d)
        sub+=tl.where(inc,d,0)
        frac=tl.where(inc,frac>>d,frac)
    power=tl.where(e0==0,tl.where(top==0,0,sub),e0-126)
    t=tl.sum(_grid(z,power[None,:],30),axis=0,dtype=tl.int64)
    tl.store(Z+e*C+c,_restore(t,power-30),mask=c<C)


def intersections(a,b,idx,tri):
    n,k,c=a.shape
    out=torch.empty_like(a,memory_format=torch.contiguous_format)
    _intersection[(n*k,)](a.contiguous(),b.contiguous(),idx.contiguous(),tri.contiguous(),out,k,c,triton.next_power_of_2(k),triton.next_power_of_2(c),num_warps=1,enable_fp_fusion=False)
    return out


@triton.jit
def _sample_blocks(H,I,Y,K:tl.constexpr):
    e=tl.program_id(0)
    i=e//K
    j=tl.load(I+e).to(tl.int32)
    row=tl.arange(0,64)
    channel=tl.arange(0,4)
    offset=row[:,None]*4+channel[None,:]
    u=tl.load(H+i*256+offset)
    v=tl.load(H+j*256+offset)
    z=tl.sum(u[:,:,None]*v[:,None,:],axis=0)
    tl.store(Y+e*16+channel[:,None]*4+channel[None,:],z)


def sample_blocks(modes,index):
    n,k=index.shape
    out=modes.new_empty((n,k,16))
    _sample_blocks[(n*k,)](modes.contiguous(),index.contiguous(),out,k,num_warps=1,enable_fp_fusion=False)
    return out
