"""Exact group-ring verification of the graph and its possible phases."""
from itertools import product
from collections import Counter

def check(p):
    def group(m):
        return list(product(range(p),range(p),range(p),range(m)))

    def mul(g,h,m=4):
        x,y,c,a = g
        u,v,d,b = h
        f = 1-2*(a%2)
        return ((x+f*u)%p,(y+f*v)%p,
                (c+d+f*(x*v-y*u)*((p+1)//2))%p,(a+b)%m)

    def inv(g):
        x,y,c,a = g
        f = 1-2*(a%2)
        return ((-f*x)%p,(-f*y)%p,(-c)%p,(-a)%4)

    identity = (0,0,0,0)
    z = (0,0,0,2)
    H,G = group(2),group(4)
    K = {g for g in H if g[3]==0}
    Z = {g for g in K if g[:2]==(0,0)}
    O = set(H)-K
    S = {g for g in O if g[2]==0}
    D = Z | (O-S)
    C = {g for g in G if g[:3]+(g[3]%2,) in D} - {identity}
    assert z in C and len(C)==2*len(D)-1
    assert {inv(g) for g in C}==C
    generators = [(1,0,0,0),(0,1,0,0),(0,0,0,1)]
    for h in generators:
        assert {mul(mul(h,g),inv(h)) for g in C}==C
    assert Counter(mul(g,h,2) for g in S for h in Z) == Counter(O)
    target = Counter({identity:p*p})
    target.update({k:p for k in K-Z})
    assert Counter(mul(g,h,2) for g in S for h in S) == target
    # Multiply the linear factors of the proposed annihilating polynomial.
    eigen = [p,-p,p+(p-1)*p*p,p-(p-1)*p*p]
    assert all(v%(2*p)==p for v in eigen)
    data = {identity:1}
    for v in eigen:
        out = Counter()
        for g,coef in data.items():
            for h in D:
                out[mul(g,h,2)] += coef
            out[g] -= v*coef
        data = {u:t for u,t in out.items() if t}
    assert not data
    print("p =",p,"vertices =",len(G),"degree =",len(C),
          "quotient polynomial roots =",eigen)

for p in (3,5,7):
    check(p)
