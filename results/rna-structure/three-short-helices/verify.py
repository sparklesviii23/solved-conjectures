"""Independent certificate closure and root audit; no peer modules imported."""
from collections import Counter
from functools import lru_cache
from itertools import combinations_with_replacement, product
from pathlib import Path
import json,sys
M=(2,8); LEAVES=({1},{0,2,5}); DELTA=(1,-1,0); INV=(1,0,2)
@lru_cache(None)
def exposure(closing,n):
 return tuple(cs for cs in product(range(3),repeat=n) if all((cs+(() if closing is None else (INV[closing],))).count(c)<=b for c,b in enumerate((1,1,2))))
@lru_cache(None)
def node(m,leaf,marked,kids):
 S=set(leaf); result=[0,0,0]
 for c in range(3):
  for y in range(m):
   z=(y+DELTA[c])%m
   if (c==2 and z in S) or (marked and z not in S): continue
   if any(all(kids[i][v] & (1<<z) for i,v in enumerate(cs)) for cs in exposure(c,len(kids))):result[c]|=1<<y
 return tuple(result)
def root(m,leaf,marked,kids):
 for y in range(m):
  if marked and y not in leaf: continue
  if any(all(kids[i][c] & (1<<y) for i,c in enumerate(cs)) for cs in exposure(None,len(kids))):return True
 return False

def calc(params):
 cert=json.loads((Path(__file__).parent/'replay'/'full_certificate.json').read_text()); assert cert['params']=={'budget':3,'schemes':[[2,[1]],[8,[0,2,5]]]}
 states=tuple(sorted((cost,tuple(map(tuple,tables))) for cost,tables in cert['pool'])); assert len(states)==len(set(states))==80
 state_set=set(states); closure_checks=0; loops=0; hist=[[0]*4 for _ in range(4)]
 assert all(0<=cost<=3 and len(ts)==2 and all(len(ts[j])==3 and all(0<=x<(1<<M[j]) for x in ts[j]) for j in range(2)) for cost,ts in states)
 rules=[]
 for mark,arity in ((False,0),(True,0),(True,1),(False,2),(False,3)):
  for children in combinations_with_replacement(states,arity):
   cost=sum(v[0] for v in children)
   if cost>3:continue
   loops+=1
   tables=tuple(node(m,tuple(leaf),mark,tuple(v[1][j] for v in children)) for j,(m,leaf) in enumerate(zip(M,LEAVES)))
   def extend(ts):return tuple(node(m,tuple(leaf),False,(ts[j],)) for j,(m,leaf) in enumerate(zip(M,LEAVES)))
   pair=extend(tables) # helix length two
   if cost<3:
    assert (cost+1,pair) in state_set,('short',children,mark)
    closure_checks+=1; rules.append((tuple(children),(cost+1,pair)))
   pair=extend(pair) # helix length three
   seen=set()
   while pair not in seen:
    assert (cost,pair) in state_set,('long',children,mark)
    closure_checks+=1;seen.add(pair);rules.append((tuple(children),(cost,pair)));pair=extend(pair)
 reachable=set(); rounds=0
 while True:
  newer=reachable | {out for kids,out in rules if all(k in reachable for k in kids)}
  rounds+=1
  if newer==reachable:break
  reachable=newer
 assert reachable==state_set, ('unreachable_states',len(state_set-reachable))
 for mark,maxkids in ((True,2),(False,4)):
  for arity in range(maxkids+1):
   for children in combinations_with_replacement(states,arity):
    cost=sum(v[0] for v in children)
    if cost>3:continue
    verdict=sum((1<<j) for j,(m,leaf) in enumerate(zip(M,LEAVES)) if root(m,leaf,mark,tuple(v[1][j] for v in children)))
    hist[cost][verdict]+=1
    assert verdict,('root',mark,children)
 assert hist==cert['histogram']
 return {'states':len(states),'states_by_cost':[sum(s[0]==i for s in states) for i in range(4)],'constructor_child_tuples':loops,'transition_checks':closure_checks,'reachability_rounds':rounds,'histogram':hist,'root_cases':sum(map(sum,hist)),'uncovered':sum(r[0] for r in hist),'single_rule_controls':{'mod8_fails':sum(r[1] for r in hist),'mod2_fails':sum(r[2] for r in hist)}}
if __name__=='__main__':
 params={}
 print(json.dumps(calc(params),sort_keys=True),flush=True)
