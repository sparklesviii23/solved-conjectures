from functools import lru_cache
from collections import deque
from itertools import product
# Connected cographs are complements of multisets of >=2 connected cographs.
def bits(s):
 while s:
  x=s&-s;yield x.bit_length()-1;s^=x
def union(graphs):
 res=[]
 for g in graphs:
  n=len(res);res.extend(x<<n for x in g)
 return tuple(res)
def comp(g):
 U=(1<<len(g))-1
 return tuple(U^a^(1<<i) for i,a in enumerate(g))
@lru_cache(None)
def connected(n):
 if n==1:return ((0,),)
 pool=tuple(g for i in range(1,n) for g in connected(i))
 def multi(r,i,seq):
  if not r:
   yield comp(union(seq));return
  for k in range(i,len(pool)):
   g=pool[k]
   if len(g)>r:break
   yield from multi(r-len(g),k,seq+[g])
 return tuple(multi(n,0,[]))
def qvals(g):
 h=comp(g);U=(1<<len(g))-1;out=[]
 while U:
  p=U&-U
  while True:
   v=p
   for i in bits(p): v|=h[i]
   if v==p:break
   p=v
  U^=p;out.append(min(h[i].bit_count() for i in bits(p)))
 return sorted(out)

def initial_can_reach(g,z0,k):
 # At zombie-turn safe states (z,s,M), adversary chooses a common
 # neighbor due to diameter 2. Survivor then damages old s and chooses
 # a safe next vertex. Unsafe moves can never score again.
 n=len(g); h=comp(g); ALL=(1<<n)-1
 roots=[(z0,s,0) for s in bits(h[z0])]
 adj={};todo=deque(roots);seens=set(roots)
 while todo:
  z,s,M=key=todo.popleft();Q=M|(1<<s)
  if Q.bit_count()>=k:
   adj[key]=();continue
  group=[]
  for y in bits(g[z]&g[s]):
   children=tuple((y,t,Q) for t in bits(g[s]&h[y]))
   group.append(children)
   for t in children:
    if t not in seens:
     seens.add(t);todo.append(t)
  adj[key]=tuple(group)
 # Attractor: every zombie option has at least one surviving response.
 good={u for u,t in adj.items() if not t}
 while True:
  new={u for u,t in adj.items() if u not in good and all(any(x in good for x in row) for row in t)}
  if not new:break
  good |=new
 return any(x in good for x in roots)

def first(n):
 counter=0
 for g in connected(n):
  vals=qvals(g)
  if vals[0]==0:continue
  k=sum(vals[:2]); counter+=1
  for z in range(n):
   if not initial_can_reach(g,z,k):
    print("FAIL",n,vals,z,g,flush=True);return True
 print(n,len(connected(n)),counter,flush=True)
 return False
if __name__=='__main__':
 import sys
 for n in range(2,int(sys.argv[1])+1):
  if first(n):break
