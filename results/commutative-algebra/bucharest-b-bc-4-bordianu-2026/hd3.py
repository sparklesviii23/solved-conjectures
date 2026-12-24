# Replay: python3 -I hd3.py NMAX -- hdepth(S/I_{n,n}) via closed form of beta_k (s = 2n-1-q):
# beta_k = C(s+k-1,k) - C(s+k-n,k-n+1) + (-1)^(k-n+1) C(q-n+1,k-n+1)   (terms with negative lower index are 0)
import sys
from math import comb
from fractions import Fraction as F
def C(a,b): return comb(a,b) if 0<=b<=a else 0
def ok(n,q):
    s=2*n-1-q
    if s<=0: return False
    for k in range(n-1,q+1):   # k < n-1: beta_k = C(s+k-1,k) > 0
        j=k-n+1
        b=C(s+k-1,k)-C(s+k-n,j)+(-1)**j*C(q-n+1,j)
        if b<0: return False
    return True
M=int(sys.argv[1]); lo,hi=F(0),F(10); prev=0; out=[]
for n in range(2,M+1):
    q=min(2*n-1,prev+4)
    while q>0 and not ok(n,q): q-=1
    prev=q; out.append((n,q))
    lo=max(lo,F(q+1,n)); hi=min(hi,F(q+3,n))
    if n%500==0 or lo>=hi or n<=12: print(n,q,'alpha in [%.7f,%.7f)'%(float(lo),float(hi)),flush=True)
    if lo>=hi: print('EMPTY at n',n); break
import json; json.dump(out,open('h3.json','w'))
