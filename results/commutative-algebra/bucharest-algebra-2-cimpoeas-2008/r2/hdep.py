from math import comb
import sys
sys.setrecursionlimit(5000)
def cyc_levels(r,w):
    # number of subsets of Z_r of each size with cyclic gaps in [1,w]
    L=[0]*(r+1)
    for s in range(1,r+1):
        dp=[0]*(r+1); dp[0]=1
        for i in range(s):
            nd=[0]*(r+1)
            for t in range(r+1):
                if dp[t]:
                    for g in range(1,w+1):
                        if t+g<=r: nd[t+g]+=dp[t]
            dp=nd
        L[s]=dp[r]*r//s
    return L
def hd(L,r):
    # largest t s.t. cascade b_s = L_s - sum_{u<s} b_u C(t-u,s-u) >=0 for all s<=t
    best=0
    for t in range(1,r+1):
        b={}
        ok=True
        for s in range(0,t+1):
            cov=sum(b[u]*comb(t-u,s-u) for u in b)
            b[s]=L[s]-cov
            if b[s]<0: ok=False;break
        if ok: best=t
    return best
for w in range(3,12):
    row=[]
    for j in range(1,w-2):
        r=(j+1)*w+1
        L=cyc_levels(r,w)
        row.append((j,hd(L,r)))
    print('w',w,'d',w+1,row)
