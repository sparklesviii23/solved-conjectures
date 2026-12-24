# Replay: python3 -I hd.py NMAX -- hdepth(S/J_{n,m}) (J = m-path ideal of the n-cycle) vs phi(n,m), n >= 3(m+1)+1.
import sys
from math import comb
def ok(a,q):
    c=[0]*(q+1)
    for j in range(q+1):
        if a[j]:
            for i in range(q-j+1): c[j+i]+=a[j]*(-1)**i*comb(q-j,i)
    return all(x>=0 for x in c)
def alpha(n,m):
    # j-subsets of Z_n with no m cyclically consecutive elements, via transfer over binary strings with run-length bounds
    a=[0]*(n+1)
    # brute for n<=22
    for S in range(1<<n):
        b=S|(S<<n); ok_=True
        run=(1<<m)-1
        for s in range(n):
            if (b>>s)&run==run: ok_=False; break
        if ok_: a[bin(S).count('1')]+=1
    return a
N=int(sys.argv[1]); viol=[]
for m in range(2,6):
    for n in range(3*(m+1)+1,N+1):
        a=alpha(n,m); q=n
        while q>0 and not ok(a,q): q-=1
        phi=n+1-(n+1)//(m+1)-(-(-(n+1)//(m+1)))
        print(n,m,'hdepth',q,'phi',phi,'OK' if q>=phi else 'COUNTEREXAMPLE',flush=True)
        if q<phi: viol.append((n,m))
print('violations',viol)
