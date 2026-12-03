"""Uncached certificate replay using signed determinants, multinomials and power tables."""
import json
from itertools import permutations, product
from math import comb, gcd
from pathlib import Path

base = Path(__file__).parent
data = json.loads((base / "quintic-check.json").read_text())


def det_norm(c):
    total = 0
    for p in permutations(range(5)):
        inversions = sum(p[i]>p[j] for i in range(5) for j in range(i+1,5))
        term = (-1)**inversions
        for i,j in enumerate(p):
            term *= c[(i-j)%5] * (1 if i>=j else 2)
        total += term
    return total


for n,c in data["norms"]["primes"].items():
    assert abs(det_norm(c)) == int(n)
for q,r,chars in [(7,4,(2,1)),(13,6,(1,3))]:
    assert (r**5-2)%q == 0
    assert tuple(pow(v,(q-1)//3,q) for v in (r-1,1+r+r**3)) == chars
for c in ((-1,1,0,0,0),(1,1,0,1,0)):
    assert abs(det_norm(c)) == 1

# Multiply ordinary polynomials; specialize a^5=2 only after expansion.
def times(a,b):
    out = [0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            out[i+j] += x*y
    return out


for i,j in product(range(3),repeat=2):
    twist = [1]
    for f in [[-1,1]]*i+[[1,1,0,1]]*j:
        twist = times(twist,f)
    allowed = set()
    for g in product(range(3),repeat=5):
        poly = times(times(times(twist,g),g),g)
        cs = [sum(poly[k]*2**(k//5) for k in range(d,len(poly),5))%9 for d in range(5)]
        if cs[1:]==[1,0,0,0]:
            allowed.add(cs[0])
    assert sorted(allowed) == data["local"]["at_9"][f"{i},{j}"]
print("Signed determinants and all nine mod-9 projections verified.")


def count_by_logs(p,n,f):
    q = p**n
    if f is None:
        assert gcd(q-1,3)==1 or gcd(q-1,5)==1
        return q+1
    # Multiplication by a polynomial T+b in the reported quotient. A full
    # cycle certifies that every nonzero residue is a power of this generator.
    one = (1,)+(0,)*(n-1)
    for b in range(p):
        elem = one
        powers = []
        while True:
            powers.append(elem)
            elem = tuple((b*elem[i]+(elem[i-1] if i else 0)-elem[-1]*f[i])%p
                         for i in range(n))
            if elem==one or len(powers)==q-1:
                break
        if elem==one and len(powers)==q-1:
            break
    else:
        raise ValueError("No verified generator")
    zero = (0,)*n
    cubes = set(powers[::3])
    total = 1  # infinity
    for a in [zero]+[powers[5*k%(q-1)] for k in range(q-1)]:
        v = ((a[0]+2)%p,)+a[1:]
        total += 1 if v==zero else 3*int(v in cubes)
    return total


orders = []
for row in json.loads((base / "jacobian-counts.json").read_text()):
    p = row["p"]
    counts = [count_by_logs(p,n,f) for n,f in enumerate(row["moduli"],1)]
    assert counts == row["counts"]
    closed = {}
    effective = [1,0,0,0,0]
    for n,num in enumerate(counts,1):
        closed[n] = (num-sum(d*b for d,b in closed.items() if n%d==0))//n
        effective = [sum(effective[k-n*j]*comb(closed[n]+j-1,j)
                         for j in range(k//n+1)) for k in range(5)]
    order = effective[4]-p*effective[2]
    assert order == row["order"]
    orders.append(order)
assert gcd(orders[0],orders[1])==1 and orders[1]%7 and orders[0]%11
print("Point counts and Jacobian orders verified:", orders)
