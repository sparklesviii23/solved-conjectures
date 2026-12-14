"""Check the spectral gap and integer averaging calculation in the proof."""
from itertools import combinations
from math import comb, prod

def partitions(n, cap):
    if not n:
        yield ()
    for i in range(1,min(cap,n)+1):
        for rest in partitions(n-i,i):
            yield (i,)+rest

def content(shape):
    return sum(comb(r,2)-i*r for i,r in enumerate(shape))

count = 0
for v in (50,52):
    d = comb(v,2)
    for shape in partitions(v,v):
        if shape[0] >= v-6:
            assert content(shape) >= d-6*v
        else:
            assert content(shape) < d-6*v
        count += 1
print("Strength-three spectral checks on partitions:",count)

def matchings(vertices):
    if not vertices:
        yield ()
        return
    a = vertices[0]
    for i,b in enumerate(vertices[1:],1):
        for rem in matchings(vertices[1:i]+vertices[i+1:]):
            yield ((a,b),)+rem

def swapped(matching, i, j):
    def move(x):
        return j if x == i else i if x == j else x
    return tuple(sorted(tuple(sorted((move(a),move(b)))) for a,b in matching))

# Test P(J) on an individual matching for strength one, v=10.
v = 10
edges = list(combinations(range(v),2))
d = len(edges)
S = {content(p) for p in partitions(v,v) if p[0] >= v-2}
B = list(matchings(tuple(range(v))))
weights = {b: int(i==0) for i,b in enumerate(B)}
for theta in sorted(S-{d}):
    weights = {b: sum(weights[swapped(b,i,j)] for i,j in edges)-theta*weights[b]
               for b in B}
c = prod(d-theta for theta in S-{d})
assert sum(weights.values()) == c
for e in edges:
    assert sum(w for b,w in weights.items() if e in b)*(v-1) == c
print("K10 matchings:",len(B),"signed mass:",c,"equal edge counts:",c//(v-1))
