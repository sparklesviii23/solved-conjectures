# level counts of S_{r,d}: subsets of Z_r with all cyclic gaps <= w=d-1, r=(j+1)w+1
from math import comb
import sys
def count_cyclic(r,w,s):
    # number of subsets of Z_r of size s with all cyclic gaps in [1,w]:
    # = (r/s) * #compositions of r into s parts in [1,w]
    # compositions count via DP
    dp=[[0]*(r+1) for _ in range(s+1)]
    dp[0][0]=1
    for i in range(1,s+1):
        for t in range(r+1):
            dp[i][t]=sum(dp[i-1][t-g] for g in range(1,w+1) if t-g>=0)
    c=dp[s][r]
    assert (c*r)%s==0
    return c*r//s
for d in range(5,14):
    w=d-1
    for j in range(1,d-3):
        r=(j+1)*w+1
        L={s:count_cyclic(r,w,s) for s in range(j+2,d+1)}
        b={}
        ok=True
        for s in range(j+2,d+1):
            cov=sum(b[t]*comb(d-t,s-t) for t in b)
            b[s]=L[s]-cov
            if b[s]<0: ok=False
        print(d,j,r,'levels',[L[s] for s in L],'b',[b[s] for s in b],'OK' if ok else 'FAIL')
