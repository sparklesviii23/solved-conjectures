"""Permutations induced by the Hesse Clifford and tetrahedral rotation groups."""
from itertools import permutations,product,combinations_with_replacement
def group(key):
    if key in ('hesse','flaghesse'):
        return [[(a*x+b*z+j)%3+3*((c*x+e*z+k)%3) for z,x in product(range(3),repeat=2)]+([9] if key=='flaghesse' else []) for a,b,c,e,j,k in product(range(3),repeat=6) if (a*e-b*c)%3==1]
    alt=[p for p in permutations(range(4)) if sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))%2==0]
    if key=='sicsic':
        return [list(p)+[4+i for i in q] if not swap else [4+i for i in p]+list(q) for p,q,swap in product(alt,alt,range(2))]
    return [list(p)+list(q) for p in alt for q in permutations(range(4,5 if key=='tet' else 6))]
def patterns(key,n,d):
    maps=group(key);reps=sorted({min(g[i] for g in maps) for i in range(n)});out={}
    for i in reps:
        G=[g for g in maps if g[i]==i]
        out[i]=sorted({min(tuple(sorted(g[j] for j in s)) for g in G) for s in combinations_with_replacement(range(n),d-1)})
    return out
