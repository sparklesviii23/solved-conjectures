"""Counts on v^3=u^5+2 and Frobenius polynomial via Newton identities."""
from itertools import product
from math import gcd
import json
from harness_cache import cached_exact


def remainder(poly, divisor, p):
    work = list(poly)
    for k in range(len(work)-1, len(divisor)-2, -1):
        lead = work[k]
        for j, a in enumerate(reversed(divisor)):
            work[k-j] = (work[k-j] - lead*a) % p
    return work[:len(divisor)-1]


def affine_count(p, n):
    size = p**n
    if 1 in (gcd(size-1,3), gcd(size-1,5)):
        return size, None
    small = [cs+(1,) for k in range(1, n//2+1) for cs in product(range(p),repeat=k)]
    modulus = next(cs+(1,) for cs in product(range(p),repeat=n)
                   if all(any(remainder(cs+(1,), f, p)) for f in small))

    def mul(a,b):
        out = [0]*(2*n-1)
        for i, x in enumerate(a):
            for j, y in enumerate(b):
                out[i+j] += x*y
        return tuple(t%p for t in remainder(out, modulus, p))

    cubes = {}
    shifted_fifths = []
    for a in product(range(p), repeat=n):
        sq = mul(a,a)
        cube = mul(a,sq)
        cubes[cube] = cubes.get(cube,0)+1
        fifth = mul(sq,cube)
        shifted_fifths.append(((fifth[0]+2)%p,)+fifth[1:])
    return sum(cubes.get(b,0) for b in shifted_fifths), list(modulus)


def compute(params):
    p = params["p"]
    counts = []
    moduli = []
    coeff = [1]
    traces = []
    for n in range(1,5):
        points, modulus = affine_count(p,n)
        counts.append(points+1)
        moduli.append(modulus)
        traces.append(p**n-points)
        numerator = -sum(coeff[n-i]*traces[i-1] for i in range(1,n+1))
        assert numerator % n == 0
        coeff.append(numerator//n)
    coeff.extend([p**(4-i)*coeff[i] for i in range(3,-1,-1)])
    return dict(p=p, counts=counts, moduli=moduli, L=coeff, order=sum(coeff))


if __name__ == "__main__":
    print(json.dumps([cached_exact(compute, {"p":p}, inputs=["harness_cache.py"])
                      for p in (7,11,13)], indent=2))
