"""Exact rational truncations of the three 2-adic primitives at s=-1."""
import json
from fractions import Fraction
from harness_cache import cached_exact


def compute(params):
    rows=[]
    for n,b in [(1,2),(2,1),(7,2)]:
        coeff=Fraction(1)
        total=Fraction(0)
        for k in range(params["terms"]):
            total += coeff*(-1)**(n+15*k)*2**k/(n+15*k)
            coeff *= Fraction(-b-3*k,3*(k+1))
        num,den=total.as_integer_ratio()
        val=(num&-num).bit_length()-(den&-den).bit_length()
        rows.append([n,b,val])
    return rows


if __name__=='__main__':
    print(json.dumps(cached_exact(compute,{"terms":16},inputs=['harness_cache.py'])))
