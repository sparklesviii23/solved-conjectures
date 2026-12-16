# Conjecture 3.4 of arXiv:2306.11015 equivalent to beta_k^{d0}(I)>=0 for all k<=d0, d0=floor((N+r)/2)
# (Theorem 3.3 there gives hdepth(I) <= (N+r)/2, and hdepth = max{d : beta^d >= 0}).
import sys, itertools
from math import comb
def alpha_I(ns):
    p=[1]
    for n in ns:
        q=[comb(n,k) for k in range(n+1)]; q[0]=0
        c=[0]*(len(p)+len(q)-1)
        for i,x in enumerate(p):
            for j,y in enumerate(q): c[i+j]+=x*y
        p=c
    return p
def parts(N, r, maxpart):
    # nonincreasing partitions of N into exactly r parts
    if r==0:
        if N==0: yield ()
        return
    for p in range(min(N-(r-1), maxpart), 0, -1):
        if p*r < N: break
        for rest in parts(N-p, r-1, p): yield (p,)+rest
maxN=int(sys.argv[1]); minN=int(sys.argv[2]) if len(sys.argv)>2 else 3
for N in range(minN, maxN+1):
    cnt=bad=0
    for r in range(3, N+1):
        for ns in parts(N, r, N):
            if sum(1 for x in ns if x%2==0)<2: continue
            cnt+=1
            a=alpha_I(ns); d=(N+r)//2
            neg=[k for k in range(d+1) if sum((-1)**(k-j)*comb(d-j,k-j)*a[j] for j in range(k+1))<0]
            if neg: bad+=1; print("COUNTEREX",ns,"d0",d,"neg k",neg,flush=True)
    print("N",N,"checked",cnt,"bad",bad,flush=True)
