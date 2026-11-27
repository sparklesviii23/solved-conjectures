#!/usr/bin/env python3
"""Test tuning-entry window uniqueness and bracketing; finite evidence only."""
import sys
from functools import lru_cache
def inv(w):
    k=0
    while w:k^=w;w>>=1
    return k
def gray(r):return r^(r>>1)
@lru_cache(None)
def reps(n):
    seen=set();ret=[];M=(1<<n)-1
    for r in range(M,-1,-1):
        w=gray(r)
        if w in seen:continue
        x=w;d=0
        while x not in seen:
            seen.add(x);d+=1
            x=((x<<1)&M)|(x>>(n-1))
        ret.append((r,w,d))
    return ret
def window(n,d,A):
    B=1<<d;q=1<<(n-d);m=A*q
    return m,(A*q+B-2)//(B-1)
def deleted(t,x):
    d,A,n=x;B=1<<d;q=1<<(n-d)
    return abs(t-A*q)*(B-1)<A*q
for n in range(3,int(sys.argv[1])+1):
    N=1<<n
    ds=[]
    for d in range(2,n):
        B=1<<d
        ds += [(d,B-r,n) for r,w,p in reps(d) if p==d and w.bit_count()&1]
    heap=[0]*(N//3+3)
    for d,A,_ in ds:
        m,r=window(n,d,A);r-=r&1
        if r:
            start,end=max(m-r+1,1),min(m+r+1,len(heap)-1)
            if start<end:heap[start]+=1;heap[end]-=1
    active=0;survive=[]
    for t in range(1,len(heap)):
        active+=heap[t]
        if t&1 and t<(N+2)//3 and not active:survive.append(t)
    counts=[0,0,0]
    bad=[]
    for d,A,_ in ds:
        if n%d:continue
        B=1<<d;q=1<<(n-d);T=A*q-A*(q-1)//(B-1)
        if any(deleted(T,x) for x in ds if x[0]<d):continue
        counts[0]+=1
        if any(deleted(T,x) for x in ds if x[0]>d):bad.append((d,A,T,'overlap'))
        if not any(x>T for x in survive):
            counts[1]+=1
        if not any(x<T for x in survive):
            counts[2]+=1
    print(n,len(survive),*counts,'bad',bad[:10])
    assert not bad
