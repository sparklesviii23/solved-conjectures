"""Pure Python. Full original edge-marking rules, no paper lemmas or game simplifications."""
from functools import lru_cache
E=[(0,1),(1,2),(2,4),(4,3),(0,5),(0,6),(6,7),(1,8),(2,9),(3,10),(3,11),(11,12),(12,13)]
def value(e,i,o,verts):
 n=len(verts);v={x:j for j,x in enumerate(verts)}; ea=[1<<v[x] for x,y in e];eb=[1<<v[y]for x,y in e]
 ix=[1<<j for j in range(len(e))];ne={p:sum(idx for x,y,idx in zip(ea,eb,ix)if p in (x,y))for p in ea+eb}
 im=sum(1<<v[x]for x in verts if x in i);om=sum(1<<v[x]for x in verts if x in o)
 @lru_cache(None)
 def g(mask,i0,o0):
  opts=set()
  for a,b,idx in zip(ea,eb,ix):
   if not mask&idx:continue
   m2=mask^idx
   if ((a&i0)or(ne[a]&m2)) and ((b&o0)or(ne[b]&m2)):opts.add(g(m2,i0|b,o0|a))
   if ((b&i0)or(ne[b]&m2)) and ((a&o0)or(ne[a]&m2)):opts.add(g(m2,i0|a,o0|b))
  return next(j for j in range(len(opts)+1)if j not in opts)
 return g((1<<len(e))-1,im,om)
V=set(range(14))
F={x for x in V if sum(x in e for e in E)==1}
allopts=[]
for k,(u,v)in enumerate(E):
 edges=E[:k]+E[k+1:]
 S={u}
 for _ in V:
  for a,b in edges:
   if a in S or b in S:S|={a,b}
 opts=[value([e for e in edges if e[0]in comp],F|{v},F|{u},sorted(comp))for comp in [S,V-S]]
 allopts.append(opts[0]^opts[1]);print(u,v,*opts,allopts[-1])
g=next(j for j in range(len(E)+1)if j not in allopts)
assert g==1 and allopts[:3]==[0,0,2]
print('13-edge initial piece has Grundy value',g,'with option values',sorted(set(allopts)))
