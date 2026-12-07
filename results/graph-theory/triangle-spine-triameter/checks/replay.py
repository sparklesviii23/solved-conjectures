from itertools import combinations
from collections import deque

n=13
edges=[(0,8),(0,9),(1,11),(2,5),(2,6),(3,7),(3,10),(4,12),
       (5,6),(5,12),(6,8),(7,10),(7,11),(8,9),(9,10)]
A=[set() for _ in range(n)]
assert len(set(edges))==len(edges)
for u,v in edges:
    assert 0<=u<v<n
    A[u].add(v)
    A[v].add(u)

V=set(range(n))
def bfs(u,allowed):
    d={u:0}
    q=deque([u])
    while q:
        v=q.popleft()
        for w in A[v]&allowed-d.keys():
            d[w]=d[v]+1
            q.append(w)
    return d

D=[bfs(u,V) for u in range(n)]
assert all(len(d)==n for d in D)
for u in V:
    for x,y,z in combinations(A[u],3):
        assert y in A[x] or z in A[x] or z in A[y]
peo=[0,1,2,3,4,11,7,10,9,8,6,5,12]
assert set(peo)==V and len(peo)==n
for i,u in enumerate(peo):
    assert all(v in A[w] for v,w in combinations(A[u]&set(peo[i+1:]),2))

S=set(range(5))
assert len(bfs(5,V-S))==n-len(S)
assert all(A[v]&S for v in V-S)
def outer_total(s):
    out=V-set(s)
    return all(A[u]&set(s) for u in out) and len(bfs(min(out),out))==len(out)
assert not any(outer_total(T) for k in range(5) for T in combinations(V,k))
witness=tuple(D[u][v] for u,v in [(1,3),(1,4),(3,4)])
assert witness==(3,9,7)
tr=max(D[u][v]+D[u][w]+D[v][w] for u,v,w in combinations(V,3))
assert tr==19 and tr>2*len(S)+7
print('13 vertices: chordal and claw-free; triameter=19, outer-connected domination=5, 19>17')
