"""Independently verify non-singleton false detection, even without ordinary cherries."""
from collections import defaultdict
from itertools import product, combinations

E=[("6","3"),("6","5"),("7","0"),("7","8"),("9","2"),("9","8"),("10","1"),("10","11"),("12","4"),("12","11"),("13","7"),("13","12"),("14","10"),("14","13"),("8","6"),("11","9")]
D=[("root","q1"),("root","q2")]
for i,j in ((1,2),(2,1)):
    D += [(f"q{i}",f"B{i}"),(f"q{i}",f"r{j}"),(f"B{i}",f"p{i}"),(f"B{i}",f"s{i}"),(f"p{i}",f"a{i}"),(f"p{i}",f"r{i}"),(f"r{i}",f"b{i}")]

def check(E,a,b,W,has_ordinary):
    P,C=defaultdict(set),defaultdict(set)
    for x,y in E: P[y].add(x); C[x].add(y)
    V={x for e in E for x in e}; root,=[x for x in V if not P[x]]
    L={x for x in V if not C[x]}; R={x for x in V if len(P[x])==2}
    def reachable(x,deleted=None):
        todo=[x]; seen=set()
        while todo:
            u=todo.pop()
            for v in C[u]:
                if (u,v)!=deleted and v not in seen: seen.add(v);todo.append(v)
        return seen
    assert set(W)<L-{a,b}
    assert reachable(root)==V-{root}
    for x in V:
        assert (len(P[x]),len(C[x])) in {(0,2),(1,0),(1,2),(2,1)}
        assert x not in reachable(x)
        if C[x]: assert C[x]-R
        for v in C[x]&R: assert v not in reachable(x,(x,v))
        if C[x]&R:
            assert all(not C[w]&R for w in C[x]-R)
    assert any(len(C[x]&L)==2 for x in V)==has_ordinary
    p,=P[b]; assert p not in R
    Ts=set()
    def key(x,y,z):return (*sorted((x,y)),z)
    for choices in product(*(tuple(P[v]) for v in sorted(R))):
        parents={x:next(iter(P[x])) for x in V-{root}-R}
        parents.update(zip(sorted(R),choices))
        A={}
        for x in L:
            w=x; a_path=[w]
            while w!=root:w=parents[w];a_path.append(w)
            A[x]=list(reversed(a_path))
        def pair_height(u,v):
            return sum(x==y for x,y in zip(A[u],A[v]))
        for x,y,z in combinations(L,3):
            pairs=[(x,y,z),(x,z,y),(y,z,x)]
            pair=max(pairs,key=lambda t: pair_height(*t[:2]))
            Ts.add(key(*pair))
    H=lambda x,y,z:key(x,y,z) in Ts
    O=L-{a,b}-W
    assert all(H(a,b,x) for x in L-{a,b})
    for c in W:
        assert not H(a,c,b)
        assert all(H(b,c,x) for x in O|{a})
        assert all(not H(b,c,d) for d in W-{c})
        assert all(H(c,x,a)==H(b,x,a) for x in O)
        assert all(not H(b,x,y) or H(a,x,y) or H(c,x,y) for x,y in product(O,repeat=2) if x!=y)
        assert all(not H(x,y,c) or H(x,y,b) for x,y in combinations(L-{b,c},2))
    for x,y in product(L-{a,b},repeat=2):
        if x!=y: assert (not H(a,x,y) or H(b,x,y)) and (not H(x,y,a) or H(x,y,b))
    print(f"{len(L)} leaves: ordinary cherry={has_ordinary}; with a={a}, b={b}, W={sorted(W)}: all strengthened tests pass, b has nonreticulation parent {p}.")

check(E,"1","2",{"3","5"},True)
E2=[(x,y) for x,y in E if x!="6"]+[("g:"+x,"g:"+y) for x,y in D if x!="root"]+[("6","g:q1"),("6","g:q2")]
check(E2,"1","2",{f"g:{x}{i}" for x in "asb" for i in (1,2)},False)
