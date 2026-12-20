# (c) 2026 Vlad-Andrei Pomirleanu
"""Dense and sparse numerical baselines. Vlad-Andrei Pomirleanu."""
import torch as t
from torch import nn
from torch.nn import functional as f
from torch.utils.checkpoint import checkpoint
from kbc_torch import model as km
from kbc_torch.lsh import knn,probes
from kbc_torch.checks import finite

class Triangle(nn.Module):
 def __init__(self,c,incoming):
  super().__init__()
  self.incoming=incoming
  self.norm=nn.LayerNorm(c)
  self.proj=nn.Linear(c,c*4)
  self.gate=nn.Linear(c,c)
  self.mix=nn.Sequential(nn.LayerNorm(c),nn.Linear(c,c))
 def forward(self,z):
  h=self.norm(z)
  a,g,b,u=self.proj(h).chunk(4,-1)
  a,b=(a*g.sigmoid()).movedim(-1,0),(b*u.sigmoid()).movedim(-1,0)
  y=a.mT@b if self.incoming else a@b.mT
  return z+self.gate(h).sigmoid()*self.mix(y.movedim(0,-1))

class Attention(nn.Module):
 def __init__(self,c,transpose):
  super().__init__()
  self.transpose=transpose
  self.norm=nn.LayerNorm(c)
  self.qkv=nn.Linear(c,c*3,bias=False)
  self.bias=nn.Linear(c,4,bias=False)
  self.gate=nn.Linear(c,c)
  self.out=nn.Linear(c,c)
 def forward(self,z):
  if self.transpose:z=z.transpose(0,1)
  h=self.norm(z)
  n=len(h)
  bias=self.bias(h).permute(2,0,1)[None].contiguous()
  parts=[]
  for x in h.split(max(1,min(64,2**26//(n*n)))):
   q,k,v=[a.reshape(len(x),n,4,-1).transpose(1,2) for a in self.qkv(x).chunk(3,-1)]
   y=f.scaled_dot_product_attention(q,k,v,attn_mask=bias)
   parts.append(self.out(self.gate(x).sigmoid()*y.transpose(1,2).reshape_as(x)))
  z=z+t.cat(parts)
  return z.transpose(0,1) if self.transpose else z

class Block(nn.Module):
 def __init__(self,c,dense):
  super().__init__()
  self.ops=nn.Sequential(Triangle(c,False),Triangle(c,True),*([Attention(c,False),Attention(c,True)] if dense else []))
  self.transition=nn.Sequential(nn.LayerNorm(c),nn.Linear(c,c*4),nn.ReLU(),nn.Linear(c*4,c))
 def forward(self,z):
  z=self.ops(z)
  return z+self.transition(z)

class Pair(nn.Module):
 def __init__(self,dense):
  super().__init__()
  c=64 if dense else 78
  self.left,self.right=nn.Linear(20,c),nn.Linear(20,c)
  self.rel,self.chord=nn.Embedding(65,c),nn.Embedding(2,c)
  self.opm=nn.Linear(16,c)
  self.blocks=nn.ModuleList(Block(c,dense) for _ in range(6))
  self.head=nn.Sequential(nn.LayerNorm(c),nn.Linear(c,1))
  nn.init.constant_(self.head[-1].bias,2.07944154)
 def forward(self,b):
  x,M,adj=b
  i=t.arange(len(x))
  J=t.einsum('sic,sjd->ijcd',M,M).flatten(2)/len(M)
  z=self.left(x)[:,None]+self.right(x)[None]+self.rel((i[None]-i[:,None]).clamp(-32,32)+32)+self.chord(adj)+self.opm(J)
  for block in self.blocks:
   z=checkpoint(block,z,use_reentrant=False) if self.training else block(z)
  d=self.head(z+z.transpose(0,1)).squeeze(-1).exp()
  return finite(d*(1-t.eye(len(x))))

class Layer(nn.Module):
 def __init__(self,c,last=False):
  super().__init__()
  self.edge=nn.Sequential(nn.Linear(2*c+5,c),nn.SiLU(),nn.Linear(c,c),nn.SiLU())
  self.coord=nn.Sequential(nn.Linear(c,c),nn.SiLU(),nn.Linear(c,1,bias=False),nn.Tanh())
  self.node=None if last else nn.Sequential(nn.Linear(2*c,c),nn.SiLU(),nn.Linear(c,c))
 def forward(self,h,x,idx,valid,attr):
  dyn,ok=knn(x.detach()[None],k=8,window=1)
  j=t.cat([idx,dyn[0]],1)
  valid=t.cat([valid,ok[0]],1)
  attr=t.cat([attr,f.one_hot(t.full_like(dyn[0],3),4).float()],1)
  d=x[:,None]-x[j]
  m=self.edge(t.cat([h[:,None].expand_as(h[j]),h[j],(d*d).sum(-1,True),attr],-1))*valid[...,None]
  x=x+(d*self.coord(m)).sum(1)/valid.sum(1,True).clamp_min(1)
  if self.node is None:return h,x
  return h+self.node(t.cat([h,m.sum(1)/valid.sum(1,True).clamp_min(1)],-1)),x

class Graph(nn.Module):
 def __init__(self,c=138):
  super().__init__()
  probes(3)
  self.embed=nn.Linear(20,c)
  self.layers=nn.ModuleList(Layer(c,i==5) for i in range(6))
 def forward(self,b):
  feats,x,*edges=b
  h=self.embed(feats)
  for layer in self.layers:
   h,x=layer(h,x,*edges)
  return finite(x-x.mean(0))

def build(name,task):
 if name=='KBC-Net':return km.KBCNet(km.variant('KBC-Full',p=16 if task=='R2' else 24))
 if name=='EGNN':return Graph()
 return Pair(name=='Dense')

def graph_input(x,M,edges,small=False):
 n=len(x)
 i=t.arange(n)
 path=i[:,None]+t.tensor([-1,1])
 mask=(path>=0)&(path<n)&(not small)
 j=path.clamp(0,n-1)
 partner=t.full((n,4),-1,dtype=t.long)
 if len(edges):
  a,b=t.cat([edges,edges.flip(1)]).T
  order=a.argsort(stable=True)
  a,b=a[order],b[order]
  start=t.where(t.cat([t.ones(1,dtype=t.bool),a[1:]!=a[:-1]]),t.arange(len(a)),0).cummax(0).values
  partner[a,(t.arange(len(a))-start).clamp_max(3)]=b
 h=f.normalize(M.permute(1,0,2).flatten(1))
 chunks=[]
 for r in range(0,n,512):
  s=h[r:r+512]@h.T
  chunks.append(s.masked_fill((i[r:r+512,None]-i).abs()<=2,-2).topk(8).indices)
 top=t.cat(chunks)
 nbr=t.cat([j,partner.clamp_min(0),top],1)
 valid=t.cat([mask,partner>=0,t.ones_like(top,dtype=t.bool)],1)
 attr=f.one_hot(t.tensor([0]*2+[1]*4+[2]*8),4).float().expand(n,-1,-1)
 pos=t.stack([t.sin(i.float()),t.cos(i.float()),i.float()*.25],1)
 return x,pos,nbr,valid,attr
