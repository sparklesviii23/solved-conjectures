# Number of hitting sets of size s (s < d) of Z_r, r = (j+1)(d-1)+1, windows of d-1 points; total below d.
import sys
from math import comb
def N(r,w,s):
    dp=[0]*(r+1); dp[0]=1
    for _ in range(s):
        nd=[0]*(r+1)
        for t in range(r+1):
            if dp[t]:
                for g in range(1,w+1):
                    if t+g<=r: nd[t+g]+=dp[t]
        dp=nd
    return dp[r]*r//s
for d in range(5,14):
    w=d-1
    for j in range(1,d-2):
        r=(j+1)*w+1
        tot=sum(N(r,w,s) for s in range(1,d))
        bl = 2*j>=d-2
        bm=sum(comb(r,s) for s in range(d))//8
        print(f"d={d} j={j} r={r} BL={'yes' if bl else 'no '} sets<d={tot:.3e} bitmapMB={bm>>20}")
