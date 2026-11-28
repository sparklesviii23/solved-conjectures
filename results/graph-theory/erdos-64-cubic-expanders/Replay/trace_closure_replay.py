from collections import defaultdict,deque
from random import Random
from itertools import combinations
from math import gcd
r=Random(735)
def dpath(w):
    adj=defaultdict(set)
    for x,y in zip(w,w[1:]):
        adj[x].add(y);adj[y].add(x)
    Q=deque([(w[0],0)]);seen={w[0]}
    while Q:
        v,i=Q.popleft()
        if v==w[-1]:return i
        for x in adj[v]-seen:
            seen.add(x); Q.append((x,i+1))
    raise AssertionError

for trial in range(4000):
    g=r.randrange(2,15)
    blocks=[r.randrange(4*g+2,9*g+6) for _ in range(r.randrange(2,9))]
    w=[0]; first={0:0}
    for i in range(1,sum(blocks)+1):
        elig=[x for x in w[max(0,i-g+1):i-1] if first[x]>i-g and x!=w[-1]]
        x=r.choice(elig) if elig and r.random()<.54 else i
        w.append(x); first.setdefault(x,i)
    i=0; ds=0
    for B in blocks:ds+=dpath(w[i:i+B+1]);i+=B
    assert ds-4*g*len(blocks)<=dpath(w)<=ds
print('4000 exact trace distance sandwich checks with local repeated vertices.')

for ell in range(3,65):
    for a in range(1,ell-1):
        for b in range(1,ell-a):
            c=ell-a-b
            vals=[ell-2*x for x in (a,b,c)]
            d=gcd(*vals)
            assert d==gcd(ell,2*a,2*b,2*c)
print('Exact modular gap identity checked for all triples up to ring length 64.')

for d in range(3,17):
    n=4*d
    adj=[set() for _ in range(n)]
    E=list((i,(i+1)%(3*d)) for i in range(3*d))+[(i,3*d+i%d) for i in range(3*d)]
    for i,j in E:
        adj[i].add(j);adj[j].add(i)
    for e,f in combinations(E,2):
        removed={frozenset(e),frozenset(f)}
        seen={0};Q=[0]
        for i in Q:
            for j in adj[i]-seen:
                if frozenset((i,j)) not in removed:
                    seen.add(j);Q.append(j)
        assert len(seen)==n
print('All pairs of edge deletions checked for the satellite skeletons with d=3..16.')
