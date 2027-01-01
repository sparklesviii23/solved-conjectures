"""Recompute the first twenty results by coefficient extraction and the
first ten by a subset recursion on actual paths in the allowed graph."""
from collections import defaultdict
from math import comb, factorial
from pathlib import Path
from subprocess import check_output
import sys

def require(test, detail):
    if not test:
        raise ValueError(detail)

def grouped(n):
    if n==1:
        return 0
    a = 0
    for q in range(n+1):
        for e in range(n+1-q):
            m = 2*q+e
            if not m:
                continue
            if q:
                cycles = factorial(q)*factorial(q-1)*factorial(m-1)//factorial(2*q-1)
            else:
                cycles = 2*factorial(e-1)
            subtotal = 0
            for s in range(min(2*q,n-q-e)+1):
                ways = comb(n-q-1,e+s-1) if e+s else int(q==n)
                subtotal += comb(2*q,s)*2**s*ways
            a += (-1)**e * comb(m,e) * cycles * subtotal
    return n*a

def paths(n):
    neighbors = [sum(1<<j for j in range(2*n) if abs(i-j)>1 and (i+j)%2)
                 for i in range(2*n)]
    tail = {(1,0):1}
    for _ in range(2*n-1):
        nxt = defaultdict(int)
        for (used,last),count in tail.items():
            avail = neighbors[last] & ~used
            while avail:
                bit = avail & -avail
                nxt[used|bit,bit.bit_length()-1] += count
                avail ^= bit
        tail = nxt
    return n*sum(x for (_,j),x in tail.items() if neighbors[j]&1)

expected = Path('breakdown.txt').read_text()
require(check_output([sys.executable,'-I','count.py'],text=True)==expected, 'primary counts')
rows = [tuple(map(int,s.split())) for s in expected.splitlines()]
anchors = [0,0,0,8,140,5940,316708,21536080,1823469948,188617746780]
require(rows[:10]==list(enumerate(anchors,1)), 'anchored values')
require(rows==[(n,grouped(n)) for n in range(1,21)], 'composition coefficients')
for n,want in enumerate(anchors,1):
    require(paths(n)==want, ('path count',n))
print(expected,end='')
print('Grouped sum agrees through n=20. Rooted path enumeration agrees through n=10.')
