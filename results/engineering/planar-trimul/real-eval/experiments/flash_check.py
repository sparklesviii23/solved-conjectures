"""© 2026 Vlad-Andrei Pomirleanu. Tiled online attention with pair bias."""
import torch
import triton
import triton.language as tl
import numpy as np
from src.frozen import run,save,started
from src.audit_math import Grid,basis
from scipy.linalg import qr
from functools import partial
import time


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
        acc=acc*alpha[:,None]+tl.dot(p,v,input_precision="ieee")
        maximum=peak
    tl.store(Out+off,acc/norm[:,None],j[:,None]<N)


def apply(q,k,v,bias):
    n,h,_,d=q.shape
    out=torch.empty_like(q.contiguous())
    online[(triton.cdiv(n,32),n*h)](q.contiguous(),k.contiguous(),v.contiguous(),bias.contiguous(),out,n,h,d,32,64)
    return out


class Complete(Exception):
    pass


def interpolate(g,t,samples,p):
    def operators(q):
        pivots=[]
        maps=[]
        for a,valid in zip(q.cpu().numpy(),g.valid.view(g.m,-1).cpu().numpy()):
            ids=np.flatnonzero(valid)
            n=min(p,len(ids))
            u=a[ids,:n].astype(float)
            piv=qr(u.T,pivoting=True,mode='economic')[2][:n]
            mat=np.zeros((g.b,p))
            mat[ids,:n]=u@np.linalg.pinv(u[piv])
            if n==len(ids):
                mat[ids,:n]=np.eye(n)[:,piv]
            pivots.append(np.pad(ids[piv],(0,p-n)))
            maps.append(mat)
        return torch.as_tensor(np.stack(pivots),device=t.device),torch.as_tensor(np.stack(maps),device=t.device,dtype=t.dtype)
    i,j=g.index
    (ip,u),(jp,v)=[operators(basis(x)[0]) for x in g.grams(t)]
    # Select only the p by p intersections in each far tile.
    sub=samples.permute(0,1,3,4,2)[i[:,None,None],j[:,None,None],ip[i,:,None],jp[j,None,:]].permute(0,3,1,2)
    y=u[i,None]@sub@v[j,None].mT
    return float((y-t[i,j]).norm()/t[i,j].norm())


def check(runner,data,atoms,tag,record):
    n=len(record['sequence'])
    grids={f'{o}_{b}':Grid(record,o,b) for o in ('dual_tree','2d_spectral','1d_seq','random') for b in (32,64)}
    results={}
    def hook(i,side,m,args):
        x=m.layer_norm(args[0].reshape(n,n,-1))
        q,k,v=m.mha._prep_qkv(x,x)
        bias=m.linear(x).movedim(-1,0)
        ref=torch.empty_like(q)
        for start in range(0,n,16):
            sl=slice(start,start+16)
            ref[sl]=(q[sl]@k[sl].mT+bias).softmax(-1)@v[sl]
        def wrap(y):
            return m.mha._wrap_up(y.transpose(-2,-3),x).movedim(-1,0)
        exact=wrap(ref)
        online_out=wrap(apply(q,k,v,bias))
        row=dict(flash_relative=float((online_out-exact).norm()/exact.norm()))
        for key,g in grids.items():
            if g.count:
                t,s=g.tiles(exact),g.tiles(online_out)
                row[key]=[interpolate(g,t,s,p) for p in (12,16,24)]
                del t,s
        results.setdefault(i,{})[side]=row
        save(tag+'_flash',results)
        if side=='end' and i==47:
            raise Complete
    handles=[]
    for i in [0,5,11,23,35,47]:
        block=runner.model.pairformer_stack.blocks[i]
        for side,module in [('start',block.tri_att_start),('end',block.tri_att_end)]:
            handles.append(module.register_forward_pre_hook(partial(hook,i,side)))
    try:
        runner.predict(data)
    except Complete:
        pass
    finally:
        for h in handles:
            h.remove()


if __name__=='__main__':
    run(['10ZT','9YN7','9K9G','4V9D_1','4V9D_25'],check,1)
