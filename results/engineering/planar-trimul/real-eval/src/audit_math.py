"""© 2026 Vlad-Andrei Pomirleanu. Shared leaf subspaces and exact attention diagnostics."""
import numpy as np
import torch
from scipy.linalg import qr
from src.nucleo_planar_wrapper import geometry

ranks=[4,8,12,16,24,32]


class Grid:
    def __init__(self,record,order,b,device='cuda'):
        l,p=geometry(record,order,b)
        self.b,self.m,self.n=b,l.m,l.n
        self.far=p.far.to(device)
        self.perm=torch.as_tensor(l.perm,device=device)
        self.inv=torch.as_tensor(l.inv_perm[:l.n],device=device)
        self.leaves=self.inv//b
        self.valid=self.perm<l.n
        self.count=int(p.far.sum())
        self.index=self.far.nonzero(as_tuple=True)

    def tiles(self,x):
        # C,N,N -> M,M,C,b,b
        p=self.perm.clamp_max(self.n-1)
        a=x.index_select(1,p).index_select(2,p)
        a.masked_fill_(~(self.valid[:,None]&self.valid[None,:]),0.)
        return a.view(len(x),self.m,self.b,self.m,self.b).permute(1,3,0,2,4).contiguous()

    def restore(self,t):
        x=t.permute(2,0,3,1,4).reshape(t.size(2),self.m*self.b,-1)
        return x.index_select(1,self.inv).index_select(2,self.inv)

    def grams(self,t):
        a=t[self.index]
        left=(a@a.mT).sum(1)
        right=(a.mT@a).sum(1)
        z=a.new_zeros(self.m,self.b,self.b)
        return z.index_add(0,self.index[0],left),z.index_add(0,self.index[1],right)

    def project(self,t,u,v,r):
        if r==self.b:
            return self.restore(t)
        i,j=self.index
        a=t[i,j]
        x,y=u[i,None,:,:r],v[j,None,:,:r]
        z=t.clone()
        z[i,j]=x@((x.mT@a)@y)@y.mT
        return self.restore(z)

    def interpolate(self,t,u,v,p):
        i,j=self.index
        def interp(q):
            out=[]
            for a,valid in zip(q.cpu().numpy(),self.valid.view(self.m,-1).cpu().numpy()):
                ids=np.flatnonzero(valid)
                n=min(len(ids),p)
                s=a[ids,:n].astype(float)
                piv=qr(s.T,pivoting=True,mode='economic')[2][:n]
                mat=np.zeros((self.b,self.b))
                mat[np.ix_(ids,ids[piv])]=s@np.linalg.pinv(s[piv])
                if n==len(ids):
                    mat[ids,ids]=1
                out.append(mat)
            return torch.as_tensor(np.stack(out),device=t.device,dtype=t.dtype)
        a=t[i,j]
        approx=interp(u)[i,None]@a@interp(v)[j,None].mT
        return float((approx-a).norm()/a.norm())


def basis(g):
    e,q=np.linalg.eigh(g.cpu().double().numpy())
    return torch.as_tensor(q[:,:,::-1].copy(),device=g.device,dtype=g.dtype),np.maximum(e[:,::-1],0)


def spectrum(g):
    q,e=basis(g)
    power=e.sum(0)
    return q,dict(singular_values=np.sqrt(e).tolist(),energy=[float(power[:r].sum()/power.sum()) for r in ranks])


def attention_bounds(grid,q,k,bias):
    # q and k have axes i,head,j,d. Query scaling is already included.
    n,h,_,d=q.shape
    m,b=grid.m,grid.b
    ids=grid.perm.clamp_max(n-1)
    valid=grid.valid.view(m,b)
    far=grid.far[grid.leaves]
    near=~far[:,grid.leaves]
    bias=bias.double()
    bt=bias.index_select(-1,ids).view(h,n,m,b)
    high=bt.masked_fill(~valid,-torch.inf).amax(-1)
    low=bt.masked_fill(~valid,torch.inf).amin(-1)
    cnt=torch.zeros((3,3,3),dtype=torch.int64,device=q.device)
    mass=torch.zeros(4,dtype=torch.float64,device=q.device)
    for start in range(0,n,16):
        a=q[start:start+16].double()
        z=k[start:start+16].double()
        t=z.index_select(2,ids).view(len(a),h,m,b,d)
        c=(t*valid[...,None]).sum(-2)/valid.sum(-1)[:,None]
        rad=((t-c.unsqueeze(-2)).norm(dim=-1)*valid).amax(-1)
        ctr=a@c.mT
        gap=a.norm(dim=-1,keepdim=True)*rad.unsqueeze(-2)
        upper,lower=ctr+gap+high,ctr-gap+low
        s=a@z.mT+bias
        mx=s.amax(-1,keepdim=True)
        for ii,x in enumerate((6,8,10)):
            skip=(upper<mx-x)&far
            for jj,delta in enumerate((.5,1.,2.)):
                bounded=(~skip)&far&((upper-lower)<=delta)
                cnt[ii,jj,0]+=skip.sum()
                cnt[ii,jj,1]+=bounded.sum()
                cnt[ii,jj,2]+=(far&~(skip|bounded)).sum()
        w=s.softmax(-1)
        base=(w*near).sum()
        top=w.masked_fill(near,0.).topk(64).values.cumsum(-1)
        mass+=base+top[..., [7,15,31,63]].sum((0,1,2))
    return dict(counts=cnt.tolist(),mass=(mass/(n*n*h)).tolist())
