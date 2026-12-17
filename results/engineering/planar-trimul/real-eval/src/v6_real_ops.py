"""© 2026 Vlad-Andrei Pomirleanu. Frozen-model v6 evaluation."""
import torch
from torch import nn
from src.nucleo_planar_wrapper import PlanarTriMul, geometry


def peel(x):
    row=x.mean(-1,keepdim=True)
    col=x.mean(-2,keepdim=True)-row.mean(-2,keepdim=True)
    return x-row-col,row,col


def exact_product(a,b):
    # Identity projectors at full leaf rank. Reassemble before the FP32 GEMM
    # to retain the original reduction order in the full-rank control.
    def restore(x):
        residual,row,col=peel(x.double())
        y=residual+col+row
        # Compensate cancellation of small entries in the exact limit.
        out=torch.empty_strided(x.shape,x.stride(),device=x.device,dtype=x.dtype)
        return out.copy_(y+(x.double()-y))
    return restore(a)@restore(b).mT


class Multiply(PlanarTriMul):
    def forward(self,z,mask=None,inplace_safe=False,_add_with_inplace=False,
                _inplace_chunk_size=256,triangle_multiplicative='torch'):
        m=self.base
        if inplace_safe and self.rank==self.layout.b:
            from unittest.mock import patch
            def product(left,right):
                self.calls=getattr(self,'calls',0)+1
                return exact_product(left,right.mT)
            # Retain the native projection layout and residual write order.
            with patch.object(torch,'matmul',product):
                return m(z,mask=mask,inplace_safe=True,_add_with_inplace=_add_with_inplace,
                         _inplace_chunk_size=_inplace_chunk_size,triangle_multiplicative='torch')
        x=m.layer_norm_in(z)
        def project(g,p):
            a=g(x).sigmoid()*p(x)
            if mask is not None:
                a=a*mask.unsqueeze(-1)
            a=a.movedim(-1,-3).flatten(0,-3)
            return a if m._outgoing else a.mT
        a=project(m.linear_a_g,m.linear_a_p)
        b=project(m.linear_b_g,m.linear_b_p)
        if self.rank==self.layout.b:
            y=exact_product(a,b)
        else:
            y=self.policy(a,b,self.layer,m._outgoing,self.rank)
        y=y.movedim(0,-1).reshape(*z.shape[:-1],-1)
        update=m.linear_z(m.layer_norm_out(y))*m.linear_g(x).sigmoid()
        return update+z if inplace_safe and _add_with_inplace else update


def split_attention(q,k,v,bias,count,method=None):
    if count==k.shape[-2]:
        logits=q@k.mT
        for t in (bias if isinstance(bias,list) else [bias]):
            logits+=t
        return logits.softmax(-1)@v
    return method(q,k,v,bias,count)


class Attention(nn.Module):
    def __init__(self,base,count,method=None):
        super().__init__()
        self.base,self.count,self.method=base,count,method

    def forward(self,x,mask=None,chunk_size=None,triangle_attention='torch',inplace_safe=False):
        m=self.base
        if self.count==x.shape[-2]:
            from unittest.mock import patch
            from nucleo.model.triangular import layers
            def all_keys(q,k,v,biases):
                self.calls=getattr(self,'calls',0)+1
                assert self.count==k.shape[-2]
                return split_attention(q,k,v,biases,self.count)
            with patch.object(layers,'_attention',all_keys):
                return m(x,mask=mask,chunk_size=chunk_size,triangle_attention='torch',inplace_safe=inplace_safe)
        if not m.starting:
            x=x.transpose(-2,-3)
            if mask is not None:
                mask=mask.mT
        shape=x.shape
        n=shape[-2]
        x=m.layer_norm(x.reshape(n,n,-1))
        bias=m.linear(x).movedim(-1,0)
        if mask is not None:
            bias=bias[None]+m.inf*(mask.reshape(n,1,1,n)-1)
        q,k,v=m.mha._prep_qkv(x,x)
        o=split_attention(q,k,v,bias,self.count,self.method)
        y=m.mha._wrap_up(o.transpose(-2,-3),x).reshape(shape)
        return y if m.starting else y.transpose(-2,-3)


def install_v6(model,record,rank=32,policy=None,count=None,method=None):
    layout,plan=geometry(record)
    for i,block in enumerate(model.pairformer_stack.blocks):
        for name in ('tri_mul_out','tri_mul_in','tri_att_start','tri_att_end'):
            m=getattr(block,name)
            if isinstance(m,(PlanarTriMul,Attention)):
                m=m.base
            if 'mul' in name and rank:
                r=rank(i) if callable(rank) else rank
                m=Multiply(m,layout,plan,r)
                m.layer,m.rank,m.policy=i,r,policy
            elif 'att' in name and count:
                m=Attention(m,count,method)
            setattr(block,name,m.eval())
    return plan


def gram(t,far,groups):
    m,_,c,b,_=t.shape
    x=t.reshape(m,m,groups,c//groups,b,b)
    mask=far[:,:,None,None,None,None]
    x=x.masked_fill(~mask,0)
    return (x@x.mT).sum((1,3)),(x.mT@x).sum((0,3))


def eig(g):
    e,q=torch.linalg.eigh(g)
    return e.flip(-1).clamp_min(0),q.flip(-1)


def factors(ga,gb,balanced):
    la,ra=ga
    lb,rb=gb
    if not balanced:
        w=eig(ra+rb)[1]
        return eig(la)[1],eig(lb)[1],w,w
    # Square-root balancing on the grouped inner leaf. Use the complete
    # small Gram matrices instead of random test vectors.
    e,q=eig(torch.cat([la,lb,ra,rb]))
    u,v,x,y=q.chunk(4)
    sa,sb=e.chunk(4)[2:]
    xa=x*sa.sqrt().unsqueeze(-2)
    xb=y*sb.sqrt().unsqueeze(-2)
    left,h,right=torch.linalg.svd(xa.mT@xb,full_matrices=False)
    scale=torch.where(h>h[...,:1]*1.e-6,h.rsqrt(),0).unsqueeze(-2)
    return u,v,(xb@right.mT)*scale,(xa@left)*scale


def project(t,u,w,z,far,r):
    m,_,c,b,_=t.shape
    x=t.reshape(m,m,u.size(1),-1,b,b)
    a=u[:,None,:,None,:,:r]
    d=w[None,:,:,None,:,:r]
    e=z[None,:,:,None,:,:r]
    result=(a@((a.mT@x)@d))@e.mT
    return torch.where(far[:,:,None,None,None,None],result,x).reshape_as(t)


def promote(far,score,alpha):
    ij=far.triu(1).nonzero()
    val=(score+score.T)[ij[:,0],ij[:,1]]
    i,j=ij[val.topk(min(len(ij),alpha*len(far))).indices].T
    f=far.clone()
    f[i,j]=f[j,i]=False
    return f


class Product:
    def __init__(self,a,b,grid,balanced=True):
        self.grid=grid
        self.balanced=balanced
        if balanced:
            a,ar,ac=peel(a)
            b,br,bc=peel(b)
            # Exact DC and cross contributions, including rounding residuals.
            one=torch.ones_like(ar)
            pa,pb=torch.cat([ar,one],-1),torch.cat([br,one],-1)
            qa,qb=torch.cat([one,ac.mT],-1),torch.cat([one,bc.mT],-1)
            self.dc=pa@((qa.mT@qb)@pb.mT+qa.mT@b.mT)+(a@qb)@pb.mT
        self.a,self.b=grid.tiles(a),grid.tiles(b)

    def fit(self,far,groups=8):
        self.far=far
        self.bases=factors(gram(self.a,far,groups),gram(self.b,far,groups),self.balanced)
        return self

    def operands(self,r):
        u,v,w,z=self.bases
        return project(self.a,u,w,z,self.far,r),project(self.b,v,z,w,self.far,r)

    def score(self,r):
        a,b=self.operands(r)
        return (a-self.a).square().sum((2,3,4))+(b-self.b).square().sum((2,3,4))

    def result(self,r):
        a,b=self.operands(r)
        y=self.grid.restore(a)@self.grid.restore(b).mT
        return y+self.dc if self.balanced else y


class Policy:
    def __init__(self,record,switch=None):
        from src.audit_math import Grid
        self.grid=Grid(record,'dual_tree',32)
        self.switch=switch
        self.maps={}

    def __call__(self,a,b,i,out,r):
        g=self.grid
        if not g.count:
            return a@b.mT
        if i==0:
            self.maps[out]=g.far
        op=Product(a,b,g).fit(self.maps[out])
        if i==self.switch:
            self.maps[out]=promote(g.far,op.score(r),2)
            op.fit(self.maps[out])
        return op.result(r)
