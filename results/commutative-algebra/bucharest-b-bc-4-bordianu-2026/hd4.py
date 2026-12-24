# Replay: python3 -I hd4.py NMAX -- as hd3.py, signs decided in floating point (lgamma), exact fallback when close
import sys, math
from math import comb, lgamma, exp
from fractions import Fraction as F
def lC(a,b): return lgamma(a+1)-lgamma(b+1)-lgamma(a-b+1)
def C(a,b): return comb(a,b) if 0<=b<=a else 0
def ok(n,q):
    s=2*n-1-q
    if s<=0: return False
    for k in range(n-1,q+1):
        j=k-n+1
        A=lC(s+k-1,k)
        B=lC(s+k-n,j) if 0<=j<=s+k-n else -1e300
        D=lC(q-n+1,j) if j<=q-n+1 else -1e300
        sg=1 if j%2==0 else -1
        val=1.0-exp(B-A)+sg*exp(D-A)   # beta_k / C(s+k-1,k)
        if val<1e-9:
            b=C(s+k-1,k)-C(s+k-n,j)+sg*C(q-n+1,j)
            if b<0: return False
    return True
M=int(sys.argv[1]); lo,hi=F(0),F(10); prev=0
for n in range(2,M+1):
    q=min(2*n-1,prev+4)
    while q>0 and not ok(n,q): q-=1
    prev=q
    lo=max(lo,F(q+1,n)); hi=min(hi,F(q+3,n))
    if n%250==0 or lo>=hi: print(n,q,'%.4f'%(q-1.8165*n),'alpha in [%.7f,%.7f)'%(float(lo),float(hi)),flush=True)
    if lo>=hi: print('EMPTY at n',n,'hdepth',q); break
