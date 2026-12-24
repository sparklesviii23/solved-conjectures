from math import comb
from functools import lru_cache
from fractions import Fraction
def comps(r,s,w):
    @lru_cache(None)
    def f(r,s):
        if s==0: return 1 if r==0 else 0
        return sum(f(r-g,s-1) for g in range(1,min(w,r)+1))
    return f(r,s)
for d in range(4,14):
    w=d-1; r=2*w+1
    N=[r*comps(r,s,w)//s if s>0 else 0 for s in range(r+1)]
    b=[0]*(w+2)
    for t in range(3,w+2):
        b[t]=N[t]-sum(b[a]*comb(w+1-a,t-a) for a in range(3,t))
    print(d, [str(Fraction(x,r)) for x in b[3:w+2]])
    # full BHKTY counts
    bf=[0]*(w+2)
    for t in range(1,w+2):
        bf[t]=comb(r,t)-sum(bf[a]*comb(w+1-a,t-a) for a in range(1,t))
    print('  full',[str(Fraction(x,r)) for x in bf[1:w+2]])
