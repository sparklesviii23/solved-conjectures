"""Exact failure of reduced-binary-membership filter, including a nonsingleton cherry-free case."""
from collections import defaultdict
from itertools import combinations, product
import contextlib, io
with contextlib.redirect_stdout(io.StringIO()):
    from fs_internal_attachment_witness import check as check_false, D

E=[(6,1),(6,4),(7,0),(7,8),(9,2),(9,10),(11,3),(11,8),(12,11),(12,5),
   (13,12),(13,10),(14,9),(14,13),(8,6),(10,7)]
# Realizing binary reduction, decode the leaf labels by adding 1 because original b=0 was deleted.
F0=[(5,0),(5,3),(6,1),(6,7),(8,2),(8,7),(9,8),(9,4),(10,6),(10,9),(7,5)]
F=[(str(u+1) if u<5 else f"i:{u}",str(v+1) if v<5 else f"i:{v}") for u,v in F0]
E=[(str(u),str(v)) for u,v in E]
def masks(E):
    P,C=defaultdict(set),defaultdict(set)
    for x,y in E:P[y].add(x);C[x].add(y)
    V={z for e in E for z in e}; root,=[u for u in V if not P[u]]
    R={u for u in V if len(P[u])==2}; L={u for u in V if not C[u]}
    def desc(u,skip=None):
        seen=set();todo=[u]
        while todo:
            x=todo.pop()
            for y in C[x]:
                if (x,y)!=skip and y not in seen:seen.add(y);todo.append(y)
        return seen
    assert desc(root)==V-{root}
    for u in V:
        assert u not in desc(u)
        assert (len(P[u]),len(C[u])) in {(0,2),(1,0),(1,2),(2,1)}
        if C[u]: assert C[u]-R
        for r in C[u]&R: assert r not in desc(u,(u,r))
        if C[u]&R: assert all(not C[w]&R for w in C[u]-R)
    result=set()
    RR=sorted(R)
    for chosen in product(*(tuple(P[u]) for u in RR)):
        par={u:next(iter(P[u])) for u in V-{root}-R}
        par.update(zip(RR,chosen))
        ancestors={}
        for x in L:
            cur=x; chain=[cur]
            while cur!=root:cur=par[cur];chain.append(cur)
            ancestors[x]=chain[::-1]
        for x,y,z in combinations(sorted(L),3):
            def lca_depth(t):
                return sum(a==b for a,b in zip(ancestors[t[0]],ancestors[t[1]]))
            a,b,c=max(((x,y,z),(x,z,y),(y,z,x)),key=lca_depth)
            result.add((*sorted((a,b)),c))
    return result,len(L)
def inflate(E, head):
    return [(x,y) for x,y in E if x!=head] + [
        (head if x=="root" else "g:"+x,"g:"+y) for x,y in D
    ]
for X,Y,W,has_cherry in ((E,F,{"1","4"},True),(inflate(E,"6"),inflate(F,"i:5"),
                               {f"g:{x}{i}" for x in "asb" for i in (1,2)},False)):
    check_false(X,"2","0",W,has_cherry)
    SX,n=masks(X); SY,k=masks(Y)
    assert n==k+1 and {t for t in SX if "0" not in t}==SY
    print(f"Exact R-b equality: {n}→{k} leaves, {len(SY)} triples, both graphs binary normal no near-siblings.")
