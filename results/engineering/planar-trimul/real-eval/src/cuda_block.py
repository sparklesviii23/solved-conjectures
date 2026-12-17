"""© 2026 Vlad-Andrei Pomirleanu. Persistent fixed-basis H² with QDEIM samples."""
import numpy as np
from scipy.linalg import qr
from scipy.fft import dct
import torch
from torch.nn.functional import layer_norm
from planar_trimul import build_layout, leaf_plan
from src.graph_families import family_a


def weights(c,device,dtype):
    return [torch.randn(c,width,device=device,dtype=dtype)/np.sqrt(c) for width in (4*c,c,c)]


def operands(x,w):
    h=layer_norm(x,(x.shape[-1],))@w[0]
    a,g,b,f=h.chunk(4,-1)
    return a*g.sigmoid(),b*f.sigmoid()


def update(z,y,w):
    shape=(z.shape[-1],)
    return z+(layer_norm(z,shape)@w[1]).sigmoid()*(layer_norm(y,shape)@w[2])


def dense(z,w,incoming=False):
    a,b=operands(z,w)
    a,b=a.movedim(-1,0),b.movedim(-1,0)
    y=a.mT@b if incoming else a@b.mT
    return update(z,y.movedim(0,-1),w)


class Packed:
    def __init__(self,n,r,device,dtype,b=64,chunk=16):
        self.b,self.r,self.m,self.chunk=b,r,n//b,chunk
        g=family_a(n,0)
        l=build_layout(g,'dual_tree',b)
        near=~leaf_plan(g,l).far.numpy()
        self.near=near
        self.np=int(near.sum())
        self.entries=self.np*b*b+self.m**2*r*r
        def ix(x):
            return torch.as_tensor(np.asarray(x),device=device,dtype=torch.long)
        u,v=np.where(near)
        key=np.full(near.shape,-1,dtype=int)
        key[u,v]=np.arange(len(u))
        self.uv=ix(u*self.m+v)
        self.rev=ix(key[v,u])
        e,j,k=np.where(near[:,None,:]&near[None,:,:])
        self.aa,self.bb,self.dst=ix(key[e,k]),ix(key[j,k]),ix(e*self.m+j)
        ok=near[e,j]
        self.ta,self.tb,self.tc=ix(key[e[ok],k[ok]]),ix(key[j[ok],k[ok]]),ix(key[e[ok],j[ok]])
        eid,k=np.where(near[u]&~near[v])
        self.ma,self.mb,self.mc=ix(key[u[eid],k]),ix(v[eid]*self.m+k),ix(eid)
        q=dct(np.eye(b),axis=0,norm='ortho').T[:,:r]
        piv=qr(q.T,pivoting=True,mode='economic')[2][:r]
        self.piv=ix(piv)
        self.q,self.sub,self.inv=[torch.as_tensor(a,device=device,dtype=dtype) for a in (q,q[piv],np.linalg.inv(q[piv]))]

    def compress(self,z):
        m,b=self.m,self.b
        x=z.reshape(m,b,m,b,-1).permute(0,2,1,3,4).flatten(0,1)
        return x[self.uv],x.index_select(1,self.piv).index_select(2,self.piv)

    def decode(self,state):
        a,s=state
        t=self.q@self.inv
        y=(t@s.movedim(-1,1)@t.T).movedim(1,-1)
        y[self.uv]=a
        m,b=self.m,self.b
        return y.view(m,m,b,b,-1).transpose(1,2).reshape(m*b,m*b,-1)

    def contract(self,a,b,s,t):
        # Tiles have axes pair,channel,row,column. Include both near/far cross terms.
        q,r,m=self.q,self.r,self.m
        def encode(x,h):
            v=self.inv@h@self.inv.T
            hq=q.T@x
            projected=hq@q
            v[self.uv]=projected
            return v,hq,projected
        ca,la,ra=encode(a,s)
        cb,lb,rb=encode(b,t)
        def pack(c):
            return c.view(m,m,-1,r,r).permute(2,0,3,1,4).reshape(-1,m*r,m*r)
        c=(pack(ca)@pack(cb).mT).view(-1,m,r,m,r).permute(1,3,0,2,4).reshape(m*m,-1,r,r)
        # Restore the inner-coordinate subspace omitted for two near operands.
        corr=(la-ra@q.T)[self.aa]@lb[self.bb].mT
        c.index_add_(0,self.dst,corr)
        y=q@c[self.uv]@q.T
        both=a[self.ta]@b[self.tb].mT
        y.index_add_(0,self.tc,both-q@(q.T@both@q)@q.T)
        def mixed(x,px,other):
            z=(x@q-q@px)[self.ma]@other[self.mb].mT
            tmp=x.new_zeros(self.np,x.size(1),self.b,r)
            return tmp.index_add_(0,self.mc,z)@q.T
        y+=mixed(a,ra,cb)
        y+=mixed(b,rb,ca)[self.rev].mT
        return y,self.sub@c@self.sub.T

    def block(self,state,w,incoming=False):
        z,p=state
        a,b=operands(z,w)
        s,t=operands(p,w)
        yn,ys=torch.empty_like(z),torch.empty_like(p)
        for start in range(0,z.size(-1),self.chunk):
            sl=slice(start,start+self.chunk)
            def tile(x,near):
                x=x[...,sl].movedim(-1,1).contiguous()
                if not incoming:
                    return x
                if near:
                    return x[self.rev].mT
                return x.unflatten(0,(self.m,self.m)).transpose(0,1).flatten(0,1).mT
            y,c=self.contract(tile(a,True),tile(b,True),tile(s,False),tile(t,False))
            yn[...,sl]=y.movedim(1,-1)
            ys[...,sl]=c.movedim(1,-1)
        del a,b,s,t
        return update(z,yn,w),update(p,ys,w)

    def flops(self,c):
        # Executed matrix products only, including redundant near-core slots.
        b,r,m,k=self.b,self.r,self.m,self.np
        return 12*c*c*self.entries+2*c*(4*m*m*r**3+2*k*(b*b*r+b*r*r)+(m*r)**3+
            k*r*r*b+len(self.aa)*r*r*b+k*(b*r*r+b*b*r)+len(self.ta)*(b**3+2*b*b*r+2*b*r*r)+
            2*(k*(2*b*b*r+b*r*r)+len(self.ma)*b*r*r)+2*m*m*r**3)
