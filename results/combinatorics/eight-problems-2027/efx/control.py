"""Reproduce Theorem 1 of arXiv:2610.29201 by direct enumeration."""
from itertools import product
V=((7,6,3,3,1,1,2,1),(6,7,1,3,3,1,1,2),
   (7,6,1,1,3,3,2,1),(6,7,3,1,1,3,1,2))
all_values=set()
fair=set()
count=0
for owners in product(range(4),repeat=8):
    bundles=[[g for g,j in enumerate(owners) if j==i] for i in range(4)]
    u=tuple(sum(v[g] for g in b) for v,b in zip(V,bundles))
    all_values.add(u)
    if all(x>=sum(v[g] for g in b)-min((v[g] for g in b),default=0)
           for x,v in zip(u,V) for b in bundles):
        fair.add(u)
        count+=1
def dominates(v,u):
    return u!=v and all(x>=y for x,y in zip(v,u))
maximal=[u for u in fair if not any(dominates(v,u) for v in fair)]
assert maximal and all(any(dominates(v,u) for v in all_values) for u in maximal)
print(count,'EFX allocations,',len(fair),'EFX utility profiles,',len(maximal),'maximal, none PO')
