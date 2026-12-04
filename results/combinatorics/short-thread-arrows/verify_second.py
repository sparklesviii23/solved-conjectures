"""Xu Q11.4: reproduce 38-edge counterexample, from primitive legal moves and cut XOR.
Pure Python 3; no dependency, clean-position / twin / path shortcuts, or heuristic search.
Sides are at most 19 edges, hence at most 38 immediate options from any connected subposition.
"""
from functools import lru_cache
from collections import Counter
import json
E=((0,3),(3,1),(1,2),(0,4),(4,5),(5,6),(1,7),(7,8),(2,9),(2,10),(10,11),(11,12),(5,13),(13,14),(14,15),(13,16),(16,17),(17,18))
E2=tuple(p for p in E if p!=(5,13))+((5,19),(19,13))
def adj(E):
 n=len(E)+1; A=[0]*n
 for u,v in E:
  assert 0<=u<n and 0<=v<n and u!=v and not (A[u]>>v&1)
  A[u]|=1<<v;A[v]|=1<<u
 return A
def bits(M):
 while M:
  a=M&-M;yield a.bit_length()-1;M-=a
def comp(A,s,without):
 S=1<<s;t=S
 while t:
  a=t&-t;t-=a;k=A[a.bit_length()-1]&~(S|without);S|=k;t|=k
 return S
def threads(E):
 A=adj(E);n=len(A);assert comp(A,0,0)==(1<<n)-1
 cnt=Counter()
 for i,ns in enumerate(A):
  if ns.bit_count()==2:continue
  for j in bits(ns):
   length=1;pr=i
   while A[j].bit_count()==2:
    q=next(bits(A[j]^(1<<pr)));pr,j=j,q;length+=1
   if i>=j:continue
   internal=min(A[i].bit_count(),A[j].bit_count())>=3
   assert length<=(2 if internal else 3)
   cnt[(('internal' if internal else 'leaf'),length)]+=1
 return dict(sorted(cnt.items()))
def value(E):
 A=adj(E);N=(1<<len(A))-1
 cuts=[(1<<u,1<<v,comp(A,u,1<<v))for u,v in E]
 free=sum(1<<i for i in range(len(A))if A[i].bit_count()==1)
 def options(X,I,O):
  for u,v,side in cuts:
   if X&u and X&v:
    a=u.bit_length()-1;b=v.bit_length()-1
    for p,q in [(u,v),(v,u)]: # p source, q target
     if A[p.bit_length()-1]&X==q and not I&p:continue
     if A[q.bit_length()-1]&X==p and not O&q:continue
     Y=X&side;Z=X^Y;i=I|q;o=O|p
     yield calc(Y,i&Y,o&Y)^calc(Z,i&Z,o&Z)
 @lru_cache(None)
 def calc(X,I,O):
  if not X&(X-1):return 0
  S=set(options(X,I,O));m=0
  while m in S:m+=1
  return m
 opts=sorted(set(options(N,free|1,free)))
 g=next(j for j in range(len(opts)+1)if j not in opts)
 return g,opts,calc.cache_info()
def main():
 t=tuple((u+19,v+19)for u,v in E2)
 G=E+t+((0,19),)
 print('vertices',len(G)+1,'edges',len(G),'thread counts',threads(G),flush=True)
 assert len(G)==38
 for ee in [E,E2]:
  g,opts,cache=value(ee)
  print('half edges',len(ee),'SG',g,'option nimbers',opts,'memo',cache,flush=True)
  assert g==11
 print('bridge move -> 11 XOR 11 = 0. Thus fresh G is N although it has even size.',flush=True)
if __name__=='__main__':main()
