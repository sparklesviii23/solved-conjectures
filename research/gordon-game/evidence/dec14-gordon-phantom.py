from itertools import combinations
from collections import Counter
from functools import lru_cache
def itr(x):
 while x:
  y=x&-x;yield y.bit_length()-1;x-=y
# D,Y use residue bitmasks; g.L computes all possible virtual joint deletions.
# g.E tests the ordinary game directly after translating each virtual board.
class GG:
 def __init__(s,p):
  s.p=p;s.O=(1<<p)-2
  s.neg=[sum(1<<(p-i)for i in itr(y)) for y in range(0,s.O+1,2)]
  s.k=[sum(itr(y))%p for y in range(0,s.O+1,2)]
 def opts(s,D,Y):
  p=s.p;k=s.k[D>>1]
  pos=s.neg[Y>>1]<<k;E=D&(pos|pos>>p)
  for d in itr(E):
   y=(k-d)%p
   yield d,y,D^(1<<d),Y^(1<<y)
 def path(s,ds):
  D=Y=s.O
  for d in ds:
   y=(s.k[D>>1]-d)%s.p
   if not (D>>d&Y>>y&1):return (0,0)
   D^=1<<d;Y^=1<<y
  return D,Y
 @lru_cache(None)
 def L(s,D,Y):
  l=(D&Y)|1
  for d,y,A,B in s.opts(D,Y):l &=~s.L(A,B)
  return l
 def P(s,ds):
  D,Y=s.path(ds)
  return bool(D and s.L(D,Y)&1)
 @lru_cache(None)
 def E(s,D,Y):
  return any(not s.E(A,B)for d,y,A,B in s.opts(D,Y))

def run(p):
 g=GG(p);states={g.path([1])};visited=0;pivots=0;coupled=0;frontier=0
 for t in range(1,p-1):
  new=set()
  for D,Y in states:
   visited+=1;L=g.L(D,Y)
   assert not (L&~((D&Y)|1))
   assert bool(L&1)==(not g.E(D,Y))
   for b in itr(D&Y):
    pivots+=1
    C=D^(1<<b); Z=sum(1<<((a-b)%p)for a in itr(Y)if a!=b)
    assert g.k[C>>1]==(g.k[D>>1]-b)%p and not Z&1
    assert bool((L>>b)&1)==(not g.E(C,Z))
   ch=list(g.opts(D,Y)); new.update((A,B)for _,_,A,B in ch)
   if not (L&1 and L!=((D&Y)|1)):continue
   coupled+=1
   if any(g.L(A,B)&~((1<<e)|(1<<z)) and g.L(C,Z)&1
          for _,_,A,B in ch for e,z,C,Z in g.opts(A,B)):continue
   frontier+=1
   for d,y,A,B in ch:
    S=g.L(A,B)
    if not S:continue
    replies=[(e,z)for e,z,C,Z in g.opts(A,B)if g.L(C,Z)&1]
    assert 1<=len(replies)<=2 and S.bit_count()<=2
    for e,z in replies:assert not S&~((1<<e)|(1<<z))
  states=new
 assert not states
 print(p,visited,pivots,coupled,frontier)
for p in (5,7,11,13):run(p)

# Uniform obstruction proposed by lane 01. D−b,Y−b here keep SAME k.
H=frozenset([2,-2,3,-3,5,-5,6,-6,10,-10])
D=H|{4};Y=H|{-4}
@lru_cache(None)
def intN(D,Y,k):
 return any(not intN(D-{d},Y-{k-d},k-d) for d in D if k-d in Y)
assert not intN(D,Y,4)
assert all(intN(D-{b},Y-{b},4) for b in H)
print("lane 01 integral check",intN.cache_info())
