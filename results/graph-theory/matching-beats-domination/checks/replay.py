from itertools import combinations

def check(k):
    E0 = [(0,1),(1,5),(5,2),(2,4),(4,9),(9,8),(0,3),(1,6),(4,7)]
    M0 = [(0,3),(1,6),(5,2),(4,7),(9,8)]
    D0 = [0,1,4,9]
    n = 10*k
    edges = [tuple(sorted((10*j+a,10*j+b))) for a,b in E0 for j in range(k)]
    edges += [(10*j+2,10*(j+1)+5) for j in range(k-1)]
    assert len(set(edges))==len(edges)==n-1
    A = [set() for _ in range(n)]
    for u,v in edges:
        assert 0<=u<v<n
        A[u].add(v)
        A[v].add(u)
    seen={0}
    stack=[0]
    while stack:
        u=stack.pop()
        for v in A[u]-seen:
            seen.add(v)
            stack.append(v)
    assert len(seen)==n and max(map(len,A))==3
    matching=[(10*j+a,10*j+b) for a,b in M0 for j in range(k)]
    assert sorted(x for e in matching for x in e)==list(range(n))
    assert all(b in A[a] for a,b in matching)
    dom={10*j+a for a in D0 for j in range(k)}
    assert len(dom)==4*k and all(A[u]&dom for u in range(n))
    # No smaller total dominating set: pendant leaves force four distinct parents in each block.
    parents={next(iter(A[u])) for u in range(n) if len(A[u])==1}
    assert parents==dom
    print(f'{n} vertices: matching={5*k}, total domination={4*k}')

for k in (1, 2, 20):
    check(k)
