"""Search for monic support polynomials in the second quintic descent class."""
from itertools import product
from functools import reduce
from math import gcd, isqrt
import json
from harness_cache import cached_exact
from rank_descent import product_k
from quintic_twists import F


def evaluate(poly,r,p):
    v=0
    for c in reversed(poly):
        v=(v*r+c)%p
    return v


def compute(params):
    bound, limit = params["bound"], params["prime_limit"]
    # At a simple linear root of H, the residue of 2-T^5 must be a cube.
    bad={}
    for p in range(7,limit+1,6):
        if any(p%d==0 for d in range(2,isqrt(p)+1)):continue
        cubes={pow(r,3,p) for r in range(p)}
        bad[p]=[r for r in range(p) if (2-r**5)%p not in cubes]
    max_coeff=1000*(1+bound)**3
    cube_leads={n**3 for n in range(1,max_coeff.bit_length()+2)}
    # Extend by exact integer comparisons.
    n=1
    while n**3<=max_coeff:
        cube_leads.add(n**3)
        n+=1
    counts=[0,0,0]
    survivors=[]
    for g in product(range(-bound,bound+1),repeat=5):
        if reduce(gcd,g)!=1 or next((x for x in g if x),0)<0:continue
        counts[0]+=1
        h=product_k(F,product_k(product_k(g,g),g))
        while h and h[-1]==0:h.pop()
        if len(h)<2 or abs(h[-1]) not in cube_leads:continue
        counts[1]+=1
        der=[k*h[k] for k in range(1,len(h))]
        for p,roots in bad.items():
            if h[-1]%p and any(evaluate(h,r,p)==0 and evaluate(der,r,p)!=0 for r in roots):
                break
        else:
            counts[2]+=1
            survivors.append(dict(g=g,h=h))
    return dict(counts=counts,survivors=survivors)


if __name__=='__main__':
    print(json.dumps(cached_exact(compute,{"bound":4,"prime_limit":127},
                                 inputs=["rank_descent.py","quintic_twists.py","harness_cache.py"])))
