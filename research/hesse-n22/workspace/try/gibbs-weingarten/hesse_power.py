"""Exact Hesse isotropic power-law thresholds via two conditional spherical integrals."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import permutations,product
from math import comb, factorial
from hesse_laplace import add,neg,conj,mul,minor

def pencil_types():
    rays=[]
    for shift,w in product(range(3),((1,0),(0,1),(-1,-1))):
        a=[(0,0),(1,0),neg(w)]
        a=a[shift:]+a[:shift]
        rays.append([[mul(x,conj(y)) for y in a] for x in a])
    counts=Counter()
    for i,j,k in product(range(9), repeat=3):
        A,B,C=(rays[s] for s in (i,j,k))
        M=[[add(x,y) for x,y in zip(b,c)] for b,c in zip(B,C)]
        D=[[minor(M,t,s) for t in range(3)] for s in range(3)]
        entries=[[[((0,0,0,0),(int(s==t),0))]+[(tuple(int(a==b) for a in range(4)),neg(mat[s][t])) for b,mat in enumerate((A,B,C,D)) if mat[s][t]!=(0,0)] for t in range(3)] for s in range(3)]
        out={}
        for p in permutations(range(3)):
            parity=sum(p[s]>p[t] for s in range(3) for t in range(s+1,3))%2
            for (ex,u),(ey,v),(ez,w) in product(*(entries[s][j] for s,j in enumerate(p))):
                idx=tuple(x+y+z for x,y,z in zip(ex,ey,ez))
                val=mul(mul(u,v),w)
                out[idx]=add(out.get(idx,(0,0)),neg(val) if parity else val)
        assert out.pop((0,0,0,0))==(1,0) and all(im==0 for re,im in out.values())
        counts[tuple(sorted((idx,-re) for idx,(re,_) in out.items() if re))]+=1
    return counts

def powers():
    ks=(1,2,3,4,6,8)
    maxima=[F(-1) for _ in range(9)]
    totals={k:[F(0),F(0)] for k in ks}
    for terms,count in pencil_types().items():
        @lru_cache(None)
        def coeff(i,j,k,l):
            if min(i,j,k,l)<0:return 0
            if i+j+k+l==0:return 1
            return sum(w*coeff(i-a,j-b,k-c,l-d) for (a,b,c,d),w in terms)
        @lru_cache(None)
        def sphere(a,j,k,t):
            # The first three matrices are 2P. The adjugate is 4 times the desired cost.
            n=a+j+k+t
            return F(2*factorial(a)*factorial(j)*factorial(k)*factorial(t)*coeff(a,j,k,t),
                     2**(n+t)*factorial(n+2))
        # Express the dual tilted law as a nonnegative mixture of
        # monomials with independently chosen integer exponents per column.
        @lru_cache(None)
        def pattern(a,b,c):
            value=F(0)
            for t in range(min(b,c)+1):
                integrated=sum((-1)**(j+l)*comb(b-t,j)*comb(c-t,l)*sphere(a,j,l,t)
                             for j in range(b-t+1) for l in range(c-t+1))
                value+=comb(b,t)*comb(c,t)*integrated
            return F(factorial(b)*factorial(c),factorial(b+c+1))*value
        for k in ks:
            for delta in (0,1):
                totals[k][delta]+=count*pattern(k+delta,k,k)
        for a,b,c in product(range(9),repeat=3):
            base=pattern(a,b,c)
            vis=((pattern(a+1,b,c)+pattern(a,b+1,c)+pattern(a,b,c+1))/base-1)/2
            maxima[max(a,b,c)]=max(maxima[max(a,b,c)],vis)
    return {k:(3*z[1]/z[0]-1)/2 for k,z in totals.items()}, maxima
def verify():
    results, caps=powers()
    assert results[1]==F(1,4) and results[2]==F(2,5)
    return dict(equal_prior={str(k):str(v) for k,v in results.items()}, all_prior_tilt_caps=[str(max(caps[:k+1])) for k in range(9)])

if __name__=='__main__': print(verify())
