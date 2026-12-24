# Replay: python3 -I hd2.py NMAX  -- hdepth(S/I_{n,n}) by beta^q_k = [t^k] sum_j alpha_j t^j (1-t)^(q-j), and the set of alpha
# with floor(alpha n) - hdepth in {1,2} for all 2<=n<=NMAX (Conjecture 3.4 of arXiv:2607.11691).
import sys
from math import comb
from fractions import Fraction as F
def ok(a,q):
    # coefficients of sum_j a_j t^j (1-t)^(q-j), k=0..q
    c=[0]*(q+1)
    for j in range(q+1):
        if not a[j]: continue
        m=q-j
        for i in range(m+1):
            c[j+i]+=a[j]*(-1)**i*comb(m,i)
    return all(x>=0 for x in c)
M=int(sys.argv[1]); lo,hi=F(0),F(10); prev=0
for n in range(2,M+1):
    r=n; N=2*n-1
    a=[comb(N,j)-(comb(n,j-r+1) if j-r+1>=1 else 0) for j in range(N+1)]
    q=min(N,prev+4)
    while q>0 and not ok(a,q): q-=1
    # sanity: make sure no larger q works when starting point was capped
    h=q; prev=h
    lo=max(lo,F(h+1,n)); hi=min(hi,F(h+3,n))
    if n%50==0 or lo>=hi: print(n,h,'h-1.817n=%.2f'%(h-1.817*n),'alpha in [%.6f,%.6f)'%(float(lo),float(hi)),flush=True)
    if lo>=hi: print('EMPTY at n',n); break
