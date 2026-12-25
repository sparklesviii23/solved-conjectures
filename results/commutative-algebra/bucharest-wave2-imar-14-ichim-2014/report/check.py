#!/usr/bin/env python3
"""Check all combinatorial steps in 540. No third-party packages."""
from itertools import product,combinations
from collections import Counter
import sys
def colors(s):return frozenset(int(c) for c in s)
def subsets(S):
    for k in range(len(S)+1):yield from map(frozenset,combinations(S,k))
T,U,V=map(colors,('1458','459','178'))
R=tuple(map(colors,('5789','4579','4578','1789','1589')))
markers=tuple(map(colors,('158','178','458','459','78')))
Delta=set().union(*(set(subsets(F)) for F in R+(T,)))
removed=[]
for e,t in [('49','4579'),('47','4578'),('57','5789'),('17','1789'),('19','1589'),
            ('14','1458'),('78','789'),('59','589'),('45','458'),('15','158')]:
    E,F=colors(e),colors(t)
    upper={x for x in Delta if E<=x}
    assert upper=={x for x in subsets(F) if E<=x}
    removed.append((E,F))
    Delta-=upper
assert max(map(len,Delta))==2
Delta=set().union(*(set(subsets(F)) for F in R+(T,)))
assert colors('157') not in Delta and all(x in Delta for x in subsets(colors('157')) if len(x)<3)
# Exhaust the reduced edge choices for the five private facets.
def possibilities(F):
    for e in combinations(F,2):
        yield {x for x in subsets(F) if frozenset(e)<=x}
good=0
for tup in product(*map(possibilities,R)):
    j=set().union(*tup)
    if len(j)!=20:continue
    assert j.intersection(markers)
    good+=1
print('Free-edge deletions:',len(removed),'; disjoint private facet edge choices checked:',good)
def copy(F,a,b,c):
    return frozenset((i,b) if i in (1,8) else (i,c) if i in (4,5)
                     else (i,a,b) if i==7 else (i,a,c) for i in F)
vertices=set()
appeared=set()
counts=Counter()
records=[set() for _ in markers]
blocks=list(product(range(5),range(4),range(6)))
for a,b,c in blocks:
    newfaces={copy(F,a,b,c) for F in Delta}
    common=set()
    for i,Y in zip((a,b,c),(T,U,V)):
        if i:common.update(subsets(copy(Y,a,b,c)))
    assert newfaces.intersection(appeared)==common
    appeared.update(newfaces)
    vertices.update(copy(colors('145789'),a,b,c))
    counts.update(copy(F,a,b,c) for F in R+(T,))
    for record,M in zip(records,markers):record.add(copy(M,a,b,c))
assert len(vertices)==70 and len(counts)==624
assert Counter(counts.values())=={1:600,5:24}
assert list(map(len,records))==[24,20,24,30,20]
assert sum(map(len,records))<len(blocks)
assert sum((-1)**len(S) for S in appeared)==1-len(vertices)+sum(len(S)==2 for S in appeared)-sum(len(S)==3 for S in appeared)+624
print('Vertices, facets, copies, shared marker counts:',len(vertices),len(counts),len(blocks),list(map(len,records)))
print('Face counts by cardinality:',sorted(Counter(map(len,appeared)).items()))
def rank(edges,tri):
    index={x:i for i,x in enumerate(edges)}
    pivots={}
    for face in tri:
        vec=sum(1<<index[face-{x}] for x in face)
        while vec:
            top=vec.bit_length()
            if top not in pivots:
                pivots[top]=vec;break
            vec ^= pivots[top]
    return len(pivots)
dim2=[f for f in appeared if len(f)==3]
dim1=[f for f in appeared if len(f)==2]
r3=rank(dim2,counts);r2=rank(dim1,dim2)
assert r3==len(counts) and r2+r3==len(dim2)
for v in vertices:
    Lk=[f-{v} for f in appeared if v in f]
    assert rank([f for f in Lk if len(f)==2],[f for f in Lk if len(f)==3])==sum(len(f)==3 for f in Lk)
E=frozenset({(1,0),(8,0)})
cycle=set()
for a,c in product(range(2),repeat=2):
    for x in [(7,a,0),(5,c)]:cycle.add(frozenset([x,(9,a,c)]))
assert len(cycle)==8 and all(x|E in appeared for x in cycle)
assert all(n==2 for n in Counter(u for f in cycle for u in f).values())
print('Binary boundary ranks:',r3,r2,'; all 70 vertex links have H2=0 and the stated edge link contains an 8-cycle.')

if '--generators' in sys.argv:
    order=sorted(vertices)
    for F in sorted(counts,key=lambda F:sorted(F)):
        print('*'.join('x%d'%(i+1) for i,v in enumerate(order) if v not in F))
# Part (3)
def quotient(z):
    return (z&7).bit_count()<2 or (z&56).bit_count()<2 or (z&960).bit_count()<3
from pathlib import Path
covered=set()
intervals=0
for line in Path(__file__).with_name('j334_Q7.txt').read_text().splitlines():
    if not line.strip() or line.startswith('#'):continue
    x,y=[int(a,16) for a in line.split()]
    assert 0<=x<=y<1024 and x&y==x and y.bit_count()>=7
    curr={z for z in range(1024) if x&z==x and y&z==z}
    assert not curr.intersection(covered)
    covered.update(curr)
    intervals+=1
assert covered=={z for z in range(1024) if quotient(z)}
assert sum((-1)**z.bit_count() for z in covered)==12
assert sum(z.bit_count()==8 for z in covered)==12
print('Part (3) quotient certificate:',intervals,'intervals covering',len(covered),'faces.')
