"""Check explicit cherry-free admissible networks with no two-leaf-sided reticulation."""
from collections import defaultdict

def base(k=""):
    def n(x): return k+x
    E=[]
    def put(x,*ys): E.extend((n(x),n(y)) for y in ys)
    put("root","q1","q2")
    for i,j in ((1,2),(2,1)):
        put(f"q{i}",f"B{i}",f"r{j}")
        put(f"B{i}",f"p{i}",f"s{i}")
        put(f"p{i}",f"a{i}",f"r{i}")
        put(f"r{i}",f"b{i}")
    return E

def validate(E, expected_nearstack):
    P,C=defaultdict(set),defaultdict(set)
    V={v for e in E for v in e}
    for u,v in E:P[v].add(u); C[u].add(v)
    def descendants(x, skip=None):
        visited=set();todo=[x]
        while todo:
            u=todo.pop()
            for v in C[u]:
                if (u,v)!=skip and v not in visited:
                    visited.add(v);todo.append(v)
        return visited
    root,=[v for v in V if not P[v]]
    R={v for v in V if len(P[v])==2};L={v for v in V if not C[v]}
    for v in V:
        assert v not in descendants(v)
        assert v==root or v in descendants(root)
        assert (len(P[v]),len(C[v])) in {(0,2),(1,2),(1,0),(2,1)}
        if C[v]: assert C[v]-R
        if C[v]&R:
            for w in C[v]-R: assert not C[w]&R
        assert len(C[v]&L)<2
        for w in C[v]&R: assert w not in descendants(v,skip=(v,w))
    for r in R:
        assert any(not (C[p]-{r}) <= L for p in P[r])
    nearstack=any(C[p]&R for r in R for p in C[r])
    assert nearstack==expected_nearstack
    return len(L),len(R)

E=base()
print("base (leaves, reticulations):",validate(E,False))
F=list(E)
F.remove(("B2","s2")); F.remove(("r1","b1"))
F+=base("g:")+[("B2","q3"),("q3","g:root"),("q3","v"),("r1","p3"),("p3","b1"),("p3","v"),("v","b3")]
print("near-stack extension (leaves, reticulations):",validate(F,True))
