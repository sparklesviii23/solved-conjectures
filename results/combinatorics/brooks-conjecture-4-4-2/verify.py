from math import comb
from itertools import combinations
from collections import Counter


def check(k,m):
    n = k+m
    S,B,u = comb(n-1,k-1),comb(m-1,k-1),comb(m-2,k-2)
    D = k+(k-1)*m
    t = S-B-u+2
    Y = set(range(1,k+1))
    family = [a for a in combinations(range(n),k) if set(a)==Y or (0 in a and Y.intersection(a))]
    degrees = Counter(e for a in family for e in combinations(a,k-1))
    phi = sum(x*x for x in degrees.values())
    assert phi == D*(S-B)-k*(k-1)*B+3*k
    gap = S*phi-t*(S*D-(n-1)*(S-t))
    assert gap > 0
    return gap


for m in range(5,9):
    print(m,[check(k,m) for k in range(4,m)])
