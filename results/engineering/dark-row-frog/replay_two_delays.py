"""Exact combinatorial replay of the proof's root-rank separation."""
from itertools import combinations

def es_for(n):
    d=n-2
    coords=[[0]*(d+1)]
    for j in range(d+1):
        q=[-a for a in coords[-1]]
        q[j]+=1
        coords.append(q)
    k=n-1
    sign=1 if n%2==0 else -1
    return [coords[2][j]+sign*(coords[k-2][j]+coords[k][j]) for j in range(d+1)]

checks=0
for n in range(5,17):
    d=n-2
    es=es_for(n)
    E=sum(es)
    assert E in (0,2) and E==2*(n%2==0)
    L=[sum(es[:d-i]) for i in range(d)]
    assert L[0]==L[-1]==1 and all(z in (0,2) for z in L[1:-1])
    for s in range(1,d):
        for hit in combinations(range(d),s):
            hs=set(hit)
            miss=[i for i in range(d) if i not in hs]
            if s==1:
                order=miss[:1]+list(hit)+miss[1:]
            else:
                order=[hit[0]]+miss+list(hit[1:])
            nxt=list(reversed([i for i in order if i in hs]))+[i for i in order if i not in hs]
            rank1={i:j for j,i in enumerate(order)}
            rank2={i:j for j,i in enumerate(nxt)}
            assert any(L[rank1[i]] != (E-L[rank2[i]] if n%2==0 and i in hs else L[rank2[i]])
                       for i in range(d))
            checks+=1
print(f'Exact exponent and separating-rank certificate checked on {checks} proper flip sets.')
