"""Exact finite checks for the all-orders written Stanley proof (standard library)."""
from itertools import combinations, permutations, product
from fractions import Fraction
from collections import Counter

def rank(rows):
    a=[[Fraction(x) for x in row] for row in rows]
    r=0
    for j in range(len(a[0])):
        i=next((i for i in range(r,len(a)) if a[i][j]),None)
        if i is None:continue
        a[r],a[i]=a[i],a[r]
        pivot=a[r][j];a[r]=[v/pivot for v in a[r]]
        for k in range(r+1,len(a)):
            t=a[k][j];a[k]=[x-t*y for x,y in zip(a[k],a[r])]
        r+=1
    return r

P=tuple(range(4)); pairs=list(combinations(P,2))
D=[[int(i in pair) for pair in pairs] for i in P]
kernels=[[[int(len(set(a)&set(b))!=1)-int(len(set(a)&set(c))!=1)
           for a in pairs] for b,c in [((0,1),(0,2)),((0,1),(0,3))]]][0]
assert rank(D)==4 and rank(kernels)==2
assert all(sum(a*b for a,b in zip(row,v))==0 for row,v in product(D,kernels))
print('Four-point Boolean down kernel: rank four and the stated two-dimensional basis.')

perms=tuple(permutations(P)); lookup={p:i for i,p in enumerate(perms)}
mul=[[lookup[tuple(p[x] for x in q)] for q in perms] for p in perms]
def closure(gens):
    h={0}; todo=[0]
    while todo:
        g=todo.pop()
        for t in gens:
            k=mul[t][g]
            if k not in h:h.add(k);todo.append(k)
    return frozenset(h)
G={frozenset({0})};todo=list(G)
while todo:
    h=todo.pop()
    for g in set(range(24))-h:
        k=closure(tuple(h)+(g,))
        if k not in G:G.add(k);todo.append(k)
counts=Counter(len(h) for h in G if {perms[i][0] for i in h}==set(P))
assert counts=={4:4,8:3,12:1,24:1}
print('Transitive subgroups of S4, counts by order:', sorted(counts.items()))

allowed=set()
for v in product((0,1),repeat=4):
    a=lambda i,j:v[2*i+j]
    flips=frozenset((r,s) for r,s in product((0,1),repeat=2)
                    if all(a(i,j)==a(i^r,j^s) for i,j in product((0,1),repeat=2)))
    allowed.add(flips)
U=set(product((0,1),repeat=2))
assert allowed=={frozenset(U),frozenset({(0,0)}),frozenset({(0,0),(1,1)}),
                 frozenset({(0,0),(1,0)}),frozenset({(0,0),(0,1)})}
print('Every binary two-by-two block permits only zero pins and equality constraints.')

biregular=0; types=Counter()
for word in range(1<<16):
    A=lambda i,j:(word>>(4*i+j))&1
    if len({sum(A(i,j) for j in P) for i in P})!=1:continue
    if len({sum(A(i,j) for i in P) for j in P})!=1:continue
    biregular+=1
    sums={sum(A(i,j) for i in (i1,i2) for j in (j1,j2))
          for i1,i2,j1,j2 in product((0,1),(2,3),(0,1),(2,3))}
    if len(sums)!=1:continue
    const=all(A(i+k,j+l)==A(i,j) for i,j in product((0,2),repeat=2)
              for k,l in product((0,1),repeat=2))
    def oneside(B):
        return (all(B(i,0)==B(i,1) and B(i,2)==B(i,3) and B(i,0)!=B(i,2) for i in P)
                and all(B(i,0)!=B(i+1,0) for i in (0,2)))
    flags=(const,oneside(A),oneside(lambda i,j:A(j,i)))
    assert sum(flags)==1
    types[('block-constant','row-only','column-only')[flags.index(True)]]+=1
assert biregular==140
assert types=={'block-constant':4,'row-only':4,'column-only':4}
print('Sixteen-bit cross blocks: 65536 total, 140 biregular, 12 with constant transversal totals.')
print('Survivors by type:', sorted(types.items()))

for alpha,beta0,beta1,c0,c1 in product((0,1),repeat=5):
    beta=(beta0,beta1);c=(c0,c1)
    assert ((beta0^c0^c[alpha])==(beta1^c1^c[1^alpha]))==(beta0==beta1)
    for u,v in product((0,1),repeat=2):
        before=u^v;after=(u^beta0)^(v^beta1)
        assert before^after==beta0^beta1
print('Exact matching-bit and one-sided-coupling identities passed.')
