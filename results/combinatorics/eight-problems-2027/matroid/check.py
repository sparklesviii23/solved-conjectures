from itertools import combinations
from collections import Counter

def independent(S):
    space = [0]
    for v in S:
        if v in space: return False
        space += [x^v for x in space]
    return True

def basis(mark,r=4):
    return [s for s in combinations(range(3,2**r),r-len(mark)) if independent(mark+s)]
def poly(a,b,r=4):
    return Counter(tuple(sorted(x+y)) for x in basis(a,r) for y in basis(b,r))

A=poly((1,),(2,))
B=poly((1,2),())
def diff(p,q):
    return {k:p*A[k]-q*B[k] for k in set(A)|set(B)}
from itertools import product
import json
from pathlib import Path

def maps():
    for a,b in [(1,2),(2,1)]:
        for c,d in product(range(4,16), repeat=2):
            if c//4 == d//4:
                continue
            yield tuple((a if i&1 else 0) ^ (b if i&2 else 0) ^
                        (c if i&4 else 0) ^ (d if i&8 else 0) for i in range(16))

G=list(maps())
P=Counter({k:v*len(G) for k,v in diff(9,8).items()})
cert=json.loads(Path(__file__).with_name('squares.json').read_text())
for num,den,D,S in cert:
    assert den==1 and num>0
    for g in G:
        for *x,a in S:
            for *y,b in S:
                P[tuple(sorted(g[z] for z in D+x+y))]-=num*a*b
assert min(P.values())>=0
print(len(G),'maps,',len(cert),'squares,',len(+P),'positive remainder terms')
supports={frozenset(k) for k,v in P.items() if v}
bases=[basis(m) for m in ((1,2),(),(1,),(2,))]
candidates=[]
for n in range(4,14):
    for S in combinations(range(3,16),n):
        U=set(S)
        if any(s<=U for s in supports): continue
        a,b,c,d=[sum(U.issuperset(t) for t in L) for L in bases]
        if a*b:
            candidates.append((S,(a,b,c,d)))
print(len(candidates),'potential equality supports',Counter(y for x,y in candidates))
def equations(U):
    for num,den,D,S in cert:
        for g in G:
            if all(g[z] in U for z in D):
                terms=[(tuple(sorted(g[z] for z in x)),a) for *x,a in S if all(g[z] in U for z in x)]
                if terms:yield terms
survive=[U for U,y in candidates if all(len({a for x,a in E})>1 for E in equations(U))]
print(len(survive),survive[:3])
assert set(survive)=={tuple(sorted(g[z] for z in (4,5,8,9,14,15))) for g in G}
for U in survive:
    seen={U[0]}
    for _ in U:
        for E in equations(U):
            if len(E)==2 and len(E[0][0])==1:
                (x,a),(y,b)=E
                assert a==-b
                if x[0] in seen or y[0] in seen:seen.update(x+y)
    assert seen==set(U)
    a,b,c,d=[sum(set(U).issuperset(t) for t in L) for L in bases]
    assert 8*a*b==9*c*d>0
print("Equality classification passed")
