#!/usr/bin/env python3
"""Compare exact closed-form deletion window sieve to orbit/block definition."""
import sys
from functools import lru_cache
def inv(x):
    b=0
    while x: b ^= x; x >>= 1
    return b
def g(r): return r^(r>>1)
def reps(n):
    seen=set(); result={}
    M=(1<<n)-1
    for r in range(M,-1,-1):
        w=g(r)
        if w in seen: continue
        v=w; length=0
        while v not in seen:
            seen.add(v); length+=1
            v=((v<<1)&M)|(v>>(n-1))
        result[w]=length
    return result
@lru_cache(None)
def R(n):return reps(n)
def primitive_odd(n):
    return (w for w,d in R(n).items() if d==n and w.bit_count()&1)
def height_one(w,n):
    if R(n).get(w)!=n or (w>>(n-2))!=2: return False # I_0∪I_1 = words not starting '10'
    for d in range(2,n):
        if n%d: continue
        u=w>>(n-d)
        v=u if u.bit_count()&1 else u^1
        if R(d).get(v)!=d: continue
        m=(1<<d)-1
        if all(((w>>t)&m) in (v,v^1) for t in range(0,n,d)):return False
    return True
for n in range(3,int(sys.argv[1])+1 if len(sys.argv)>1 else 17):
    N=1<<n; deleted=[0]*(N+2); windows=0
    for d in range(2,n):
        B=1<<d; q=N//B
        for w in primitive_odd(d):
            A=B-inv(w); assert A&1 and 3*A<B
            m=A*q
            # Odd t are deleted exactly when |t-m|*(B-1)<A*q.
            Rceil=(A*q+B-2)//(B-1)
            r=Rceil-(Rceil&1)
            if r:
                deleted[m-r+1]+=1; deleted[m+r+1]-=1; windows+=1
    active=0; survive=[]
    for t in range(1,(N+2)//3):
        active+=deleted[t]
        if not t&1: continue
        Ho=height_one(g(N-t),n); He=height_one(g(N-t-1),n)
        assert (not active)==Ho==He,(n,t,active,Ho,He)
        if not active:survive.append(t)
    # Rank-trie reflection of adjacent pairs, not just alternating parity.
    for a,b in zip(survive,survive[1:]):
        assert (g(N-a-1)^g(N-b)).bit_count()==1
    print(n, windows, len(survive), survive[-1] if survive else None)
