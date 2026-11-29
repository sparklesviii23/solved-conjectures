"""Exact modular fixtures: phase units of 2*pi/31, rational kinetic-speed constraints."""
from fractions import Fraction
from itertools import product
from random import Random

def dot(x,y): return sum(a*b for a,b in zip(x,y))
def sub(x,y): return tuple(a-b for a,b in zip(x,y))
def coh(q,edge,v,th):
    i,j=edge
    return (th[j]-th[i]+dot(sub(q[j],q[i]),v))%31
r=Random(1)
for _ in range(300):
    q=[tuple(r.randrange(31) for _ in range(3)) for _ in range(5)]
    h=[tuple(r.randrange(31) for _ in range(3)) for _ in range(5)]
    qtime=[tuple(a+b for a,b in zip(x,y)) for x,y in zip(q,h)]
    edges=[(0,1),(1,2),(2,3),(3,4),(0,4),(0,2)]
    th=[r.randrange(31) for _ in q]
    v=[tuple(r.randrange(31) for _ in range(3)) for l in range(2)]
    for e in edges:
        assert (coh(q,e,v[1],th)-coh(q,e,v[0],th))%31==dot(sub(q[e[1]],q[e[0]]),sub(v[1],v[0]))%31
        for w in v:
            assert (coh(qtime,e,w,th)-coh(q,e,w,th))%31==dot(sub(h[e[1]],h[e[0]]),w)%31
    z=tuple(r.randrange(31) for _ in range(3))
    vp=[tuple(a+b for a,b in zip(w,z)) for w in v]
    thp=[a-dot(qi,z) for a,qi in zip(th,q)]
    assert all(coh(q,e,v[l],th)==coh(q,e,vp[l],thp) for e,l in product(edges,range(2)))
    u=tuple(Fraction(r.randrange(31), 5) for _ in range(3))
    w=sub(v[0],u); D=sub(v[1],v[0]); B=tuple(Fraction(r.randrange(31),7) for _ in range(3))
    assert dot(w,w)+2*dot(w,D)+dot(D,D)==dot(sub(v[1],u),sub(v[1],u))
    assert 2*dot(w,B)==dot(w,w)+dot(B,B)-dot(sub(w,B),sub(w,B))
print("300 exact gauge, temporal-ratio and kinetic-center fixtures")
