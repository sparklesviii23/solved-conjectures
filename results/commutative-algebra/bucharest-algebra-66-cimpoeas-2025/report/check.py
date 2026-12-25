"""Brute-force exact box partitions versus the formula in research.md."""
from itertools import product, combinations
from functools import lru_cache

def le(x,y):
    return all(i<=j for i,j in zip(x,y))

def solve(G):
    g=tuple(max(z) for z in zip(*G))
    S=[p for p in product(*(range(v+1) for v in g)) if any(le(u,p) for u in G)]
    by_vertex=[set() for _ in S]
    for b in S:
        for mask in product((0,1),repeat=len(g)):
            top=tuple(a if flag else h for flag,a,h in zip(mask,b,g))
            entries=[i for i,p in enumerate(S) if le(b,p) and le(p,top)]
            code=sum(1<<i for i in entries)
            for i in entries:
                by_vertex[i].add(code)
    @lru_cache(None)
    def minpart(R):
        if R==0:return 0
        i=(R&-R).bit_length()-1
        return 1+min(minpart(R^v) for v in by_vertex[i] if v&R==v)
    val=minpart((1<<len(S))-1)
    a=[0]*3
    d=[0]*3
    for z in zip(*G):
        i,j,k=sorted(range(3),key=z.__getitem__)
        a[k]+=z[k]-z[j]
        d[i]+=z[j]-z[i]
    formula=1+sum(d)+min([sum(a)]+[a[k]*(1+min(a[i] for i in range(3) if i!=k))-d[k] for k in range(3)])
    assert formula==val,(G,a,d,val,formula)

for n,D in [(2,4),(3,2),(4,1)]:
    tested=0
    for G in combinations(product(range(D+1),repeat=n),3):
        if any(le(x,y) or le(y,x) for x,y in combinations(G,2)):continue
        solve(G);tested+=1
    print(n,D,tested,"minimal triples agree")
