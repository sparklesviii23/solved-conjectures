"""Small obstruction to the reserve-any-bundle condition."""
from itertools import product
from collections import Counter

def split(k):
    for i in range(k+1):
        for j in range(k-i+1):
            yield i,j,k-i-j

def count(a,c,d,u):
    totals = [sum(x*y for x,y in zip(z,u)) for z in zip(a,c,d)]
    threshold = max(t - min((y for x,y in zip(z,u) if x), default=0)
                    for z,t in zip(zip(a,c,d),totals))
    return sum(t >= threshold for t in totals)

hist = Counter()
for c,d in product(split(2),split(5)):
    a = (1,0,0)
    x,y = [count(a,c,d,v) for v in [(10,1,4),(1,9,2)]]
    assert min(x,y) == 1
    hist[x,y] += 1
assert sum(hist.values()) == 126
print("Accepted slot counts and frequencies", sorted(hist.items()))
