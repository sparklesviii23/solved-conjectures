#!/usr/bin/env python3
"""Independent finite audit of the local reflection input, all dummy windows.
Reports stronger endpoint safety and the deliberately weaker reading separately.
"""
import sys
from itertools import accumulate

def maximal(N,m,B):
    D=B//2
    while D>=4:
        q=N//D; i=m//q
        for u in (i-1,i,i+1):
            if u<=0 or not u&1 or 3*u>=D: continue
            M=q*u
            if (abs(m-M)*(B-1)+m)*(D-1)<=M*(B-1): return False
        D//=2
    return True

def split(a,b):
    q=1<<((a^b).bit_length()-1)
    return (b//q)*q

def run(n):
    N=1<<n; cap=(N+2)//6; cov=[0]*(cap+3); big=[]
    for d in range(2,n):
        B=1<<d; q=N//B
        for a in range(1,(B+2)//3,2):
            if 3*a>=B: continue
            m=a*q
            # Largest possible positive odd delta with delta < m/(B-1).
            delta=(m-1)//(B-1)
            if not delta&1:delta-=1
            if delta<=0:continue
            start=m-delta; stop=m+delta
            if start>cap:continue
            cov[start]+=1;cov[min(stop+1,cap+1)]-=1
            if q*q>=N and maximal(N,m,B):big.append((start,m,q,d,a))
    count=list(accumulate(cov)); gap=0; strong=0; weakonly=0; bad=[]; last=None
    for t in range(1,cap+1,2):
        if not count[t]:
            if last is not None:
                gap+=1
                assert last+t==2*split(last,t),(n,last,t,'safe')
            last=t
    # Check nearest surviving odd sigma before each maximal large window's first odd T.
    prev=None; i=0; big.sort()
    for t in range(1,cap+1,2):
        while i<len(big) and big[i][0]==t:
            if prev is not None:
                _,m,q,d,a=big[i]
                if count[t]==1:
                    strong+=1
                    assert prev+t==2*split(prev,t),(n,prev,t,'strong',q,d,a)
                else:
                    weakonly+=1
                    if prev+t!=2*split(prev,t):bad.append((prev,t,m,q,d,a,count[t]))
            i+=1
        if not count[t]:prev=t
    print(n,gap,strong,weakonly,bad[:4],flush=True)

for n in range(3,int(sys.argv[1])+1 if len(sys.argv)>1 else 20):run(n)
