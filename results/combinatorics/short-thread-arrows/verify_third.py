"""Standard-library direct mex check, with one memoized table per rooted half.
No solved path/star/twin identities, shortcuts, free-vertex splitting, or imported data."""
from functools import lru_cache
from collections import Counter

LEFT=[(0,3),(3,1),(1,2),(0,4),(4,5),(5,6),(1,7),(7,8),(2,9),(2,10),(10,11),(11,12),(5,13),(13,14),(14,15),(13,16),(16,17),(17,18)]
RIGHT=[e for e in LEFT if e!=(5,13)]+[(5,19),(19,13)]
def bits(s):
 while s:
  bit=s & -s; yield bit.bit_length()-1; s ^=bit

def degrees(E):
 d=Counter()
 for u,v in E:d[u]+=1;d[v]+=1
 return d

def check_half(E,which):
 n=max(max(e) for e in E)+1
 deg=degrees(E)
 free=sum(1<<u for u in deg if deg[u]==1)
 incident=[0]*n
 for e,(u,v) in enumerate(E):
  incident[u]|=1<<e;incident[v]|=1<<e
 allE=(1<<len(E))-1
 # static separator on the full tree. On remaining connected edge mask S
 # containing e, intersecting S-e with these two sides gives the two games.
 halves=[]
 for e,(u,v) in enumerate(E):
  r=incident[u] & ~(1<<e);seen=0
  while r:
   j=(r&-r).bit_length()-1;r^=1<<j;seen|=1<<j
   x,y=E[j];r|=(incident[x]|incident[y])&~(seen|1<<e)
  halves.append((seen,allE^(seen|1<<e)))
 @lru_cache(None)
 def support(S):
  V=0
  for j in bits(S):
   x,y=E[j];V|=1<<x|1<<y
  return V
 def val(S,I,O):
  V=support(S);return grundy(S,I&V,O&V)
 def values(S,I,O):
  for j in bits(S):
   a,b=E[j];left,right=halves[j];m=1<<j
   # Directly forbid a fully marked pure source/sink after the arrow.
   for x,y in [(a,b),(b,a)]:
    if not ((S^m)&incident[x] or I&(1<<x)):continue
    if not ((S^m)&incident[y] or O&(1<<y)):continue
    afterI=I|(1<<y);afterO=O|(1<<x)
    yield val(S&left,afterI,afterO)^val(S&right,afterI,afterO)
 @lru_cache(None)
 def grundy(S,I,O):
  V=set(values(S,I,O));i=0
  while i in V:i+=1
  return i
 incoming=1 if which=="in" else 0
 outgoing=1 if which=="out" else 0
 X=sorted(set(values(allE,free|incoming,free|outgoing)))
 g=val(allE,free|incoming,free|outgoing)
 print(len(E),which,"options",X,"mex",g,"memo states",grundy.cache_info().currsize,flush=True)
 assert X==list(range(11))+([12] if len(E)==18 else []) and g==11
 return g

def test_threads():
 E=LEFT+[(u+19,v+19) for u,v in RIGHT]+[(0,19)]
 d=degrees(E);adj={u:[] for u in d}
 for u,v in E:adj[u].append(v);adj[v].append(u)
 seen=set();counts=Counter()
 for u in d:
  if d[u]==2:continue
  for v in adj[u]:
   w=u;length=0
   if frozenset((w,v)) in seen:continue
   while True:
    seen.add(frozenset((w,v)));length+=1
    if d[v]!=2:break
    z,=set(adj[v])-{w};w,v=v,z
   counts['internal' if d[u]>=3 and d[v]>=3 else 'leaf',length]+=1
 assert len(seen)==len(E)==38 and len(d)==39
 assert counts=={('internal',1):4,('internal',2):5,('leaf',1):4,('leaf',2):4,('leaf',3):4}
 orig=list(E)
 for i,u in enumerate(u for u in d if d[u]==1):orig.append((u,39+i))
 od=degrees(orig)
 markable=[(u,v) for u,v in orig if min(od[u],od[v])>1]
 assert markable==E and len(od)==51 and len(orig)==50
 print("piece:",len(d),len(E),"original:",len(od),len(orig),"threads",sorted(counts.items()))
if __name__=="__main__":
 test_threads()
 for s,t in [('out','in'),('in','out')]:
  assert check_half(LEFT,s)^check_half(RIGHT,t)==0
 print("Either orientation of joining edge is winning. Even markable-edge count.")
