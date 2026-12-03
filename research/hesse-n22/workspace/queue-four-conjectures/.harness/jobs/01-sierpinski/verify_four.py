"""Independently verify the three offset exclusions and both parameter exclusions."""
from math import isqrt
from replay import criterion

p = 5787181
s = (p+4)//5
assert all(p % q for q in range(2, isqrt(p)+1))
assert all(not criterion(p, x) for x in (s, s+1, s+2))

counts = []
for m in (1, 4):
    count = 0
    for x in range(p//5+1, 3*p//5+1):
        square = x*x
        if square % m:
            continue
        v = square//m
        r = 5*x-p
        assert (x+v) % r and (5*v+1) % r
        count += 1
    counts.append(count)

r = 29
x = (p+r)//5
assert 5*x == p+r and (p+1) % r == 0
y = x*((p+1)//r)
z = p*y
assert 5*x*y*z == p*(x*y+x*z+y*z)
print(f"Prime {p}; excluded 3 offsets; eligible x counts {counts}; triple {(x,y,z)}.")
