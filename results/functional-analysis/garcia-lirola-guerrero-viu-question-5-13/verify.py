"""Finite checks for the prefix recursion on a fixed branch."""
from fractions import Fraction as Q
from itertools import product
from math import prod


def dot(x,y):
    return sum(a*b for a,b in zip(x,y))


# Flipping coordinate signs sends any specified branch to the positive branch.
n = 10
base = (Q(1),)+(Q(0),)*n
rows = {():base}
avgs = {}
u = tuple(Q(1,2**j) for j in range(n+1))
for k in range(1,n+1):
    for s in product((-1,1),repeat=k):
        old = rows[s[:-1]]
        # Incremental convex combination with tail weight assigned to the root.
        if k==1:
            avg = base
        else:
            avg = tuple(x+Q(1,2**k)*(y-z) for x,y,z in zip(avgs[s[:-1]],old,base))
        avgs[s] = avg
        v = list(avg)
        v[0] -= Q(1,4**k)
        v[k] += Q(s[-1],2**k)
        rows[s] = tuple(v)
        val = dot(v,u)
        assert Q(1,3) <= val <= 1
        assert (val==1) == (min(s)==1)
        assert sum(map(abs,v)) <= 3
        assert all(c==0 for c in v[k+1:])
    assert rows[(1,)*k][k]==Q(1,2**k)
print(len(rows),"prefixes checked through depth",n)
print("Determinant along positive branch:",prod(rows[(1,)*j][j] for j in range(n+1)))
