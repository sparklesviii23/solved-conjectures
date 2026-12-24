# hdepth(S/I_{n,n}) via (1.2); I_{n,r} = x1..x_{r-1}(x_r..x_{n+r-1}), N = n+r-1. Then feasible alpha set.
import sys
from math import comb
from fractions import Fraction as F
def hd(n,r):
    N=n+r-1
    a=[comb(N,j)-(comb(n,j-r+1) if j-r+1>=1 else 0) for j in range(N+1)]
    best=0
    for q in range(N,-1,-1):
        ok=True
        for k in range(q+1):
            b=sum((-1)**(k-j)*comb(q-j,k-j)*a[j] for j in range(k+1))
            if b<0: ok=False; break
        if ok: return q
    return 0
M=int(sys.argv[1]); lo,hi=F(0),F(10); rows=[]
for n in range(2,M+1):
    h=hd(n,n)
    # need floor(alpha n) in {h+1,h+2}: alpha in [(h+1)/n,(h+3)/n)
    lo=max(lo,F(h+1,n)); hi=min(hi,F(h+3,n)); rows.append((n,h))
    if n%10==0 or lo>=hi: print(n,h,float(F(h,n)),'feasible alpha [',float(lo),',',float(hi),')',flush=True)
    if lo>=hi: print('NO alpha works up to n =',n); break
