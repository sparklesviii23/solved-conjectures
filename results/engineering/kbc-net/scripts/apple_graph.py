"""Sparse equivariant baseline. Vlad-Andrei Pomirleanu."""
import numpy as np
import mlx.core as mx
import mlx.nn as nn
from bmh.lsh import knn
from gmt import guard
from benchmarks import train as T
class Layer(nn.Module):
 def __init__(self,c,last):
  super().__init__()
  self.edge=nn.Sequential(nn.Linear(2*c+5,c),nn.SiLU(),nn.Linear(c,c),nn.SiLU())
  self.coord=nn.Sequential(nn.Linear(c,c),nn.SiLU(),nn.Linear(c,1,bias=False),nn.Tanh())
  self.node=None if last else nn.Sequential(nn.Linear(2*c,c),nn.SiLU(),nn.Linear(c,c))
 def __call__(self,h,x,idx,valid,attr):
  dyn,ok=knn(mx.stop_gradient(x)[None],k=8,window=1)
  j=mx.concatenate([idx,dyn[0]],1)
  valid=mx.concatenate([valid,ok[0]],1)
  d=x[:,None]-x[j]
  m=self.edge(mx.concatenate([mx.broadcast_to(h[:,None],(*j.shape,h.shape[-1])),h[j],(d*d).sum(-1,True),attr],-1))*valid[...,None]
  den=mx.maximum(valid.sum(1,True),1)
  x=x+(d*self.coord(m)).sum(1)/den
  if self.node is not None:h=h+self.node(mx.concatenate([h,m.sum(1)/den],-1))
  return h,x
class Graph(nn.Module):
 def __init__(self,c=138):
  super().__init__()
  self.embed=nn.Linear(20,c)
  self.layers=[Layer(c,i==5) for i in range(6)]
 def __call__(self,features,edges):
  x,*args=edges
  h=self.embed(features)
  for layer in self.layers:h,x=layer(h,x,*args)
  return x-x.mean(0)
def edges(M,chords):
 n=M.shape[1]
 i=mx.arange(n)
 path=i[:,None]+mx.array([-1,1])
 mask=(path>=0)&(path<n)
 partner=np.full((n,4),-1,np.int32)
 for a,b in chords:partner[a,0],partner[b,0]=b,a
 partner=mx.array(partner)
 h=M.transpose(1,0,2).reshape(n,-1)
 h=h*mx.rsqrt((h*h).sum(-1,True)+1e-12)
 chunks=[]
 for r in range(0,n,512):
  s=mx.where(mx.abs(i[r:r+512,None]-i)<=2,-2,h[r:r+512]@h.T)
  chunks.append(mx.argpartition(-s,7,axis=1)[:,:8])
  mx.eval(chunks[-1])
 top=mx.concatenate(chunks).astype(mx.int32)
 nbr=mx.concatenate([mx.clip(path,0,n-1),mx.maximum(partner,0),top],1)
 valid=mx.concatenate([mask,partner>=0,mx.ones(top.shape,mx.bool_)],1)
 attr=mx.broadcast_to(mx.eye(4)[mx.array([0]*2+[1]*4+[2]*8+[3]*8)],(n,22,4))
 x=mx.stack([mx.sin(i.astype(mx.float32)),mx.cos(i.astype(mx.float32)),i*.25],1)
 return x,nbr,valid,attr
def prepare(e):
 b=T.prepare(e)
 b.se=edges(b.M,e['chords'])
 mx.eval(b.se)
 return b
def predict(m,b):
 x=m(b.feats,b.se)
 guard.finite(x,what='Graph positions')
 return np.asarray(x,dtype=float),{}
def loss(m,b):
 x=m(b.feats,b.se)
 return mx.where(mx.all(mx.isfinite(x)),(mx.abs(T.pdist(x)-b.Dt)*b.mask).sum()/b.mask.sum(),mx.inf)
