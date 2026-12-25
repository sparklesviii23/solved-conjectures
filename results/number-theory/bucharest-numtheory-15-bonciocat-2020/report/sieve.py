"""Sieve the index of a positive Pell orbit by finite residue conditions."""
from pell import *
from math import gcd
from functools import lru_cache

def prime_sieve(n):
    v=bytearray(b'\1')*(n+1)
    for i in range(2,isqrt(n)+1):
        if v[i]:v[i*i::i]=b'\0'*((n-i*i)//i+1)
    return [i for i in range(2,n+1) if v[i]]

PS=prime_sieve(150000)
BOUND=10**100

def build():
    factors=[6,2,2,5,3,7,2,11,13,2,5,17,3,19,23,2,7,3,29,31,5,2,11,37,41,43,47]+[p for p in PS if p>=53][:80]
    used=set()
    M=1
    for a in factors:
        M*=a
        good=[]
        for p in PS:
            if p==2 or p>max(2500,1000*a):continue
            for sign in (-1,1):
                if (p,sign) not in used and M%(p-sign)==0:
                    good.append((p,sign));used.add((p,sign))
        yield a,M,good
        if M>BOUND*10**19:break
STEPS=list(build())
assert STEPS[-1][1]>BOUND

def seqmul(U,V,D,p):
    x,y=U;z,w=V
    return (x*z+D*y*w)%p,(x*w+y*z)%p

def power(U,k,D,p):
    a=(1,0)
    while k:
        if k&1:a=seqmul(a,U,D,p)
        U=seqmul(U,U,D,p)
        k//=2
    return a

@lru_cache(maxsize=256)
def squares(p):
    u=bytearray(p)
    for i in range(p//2+1):
        u[i*i%p]=1
    return u

def test(a,b,c,n,verbose=False):
    (r,s),reps=orbits(a,b,n)
    D=a*b
    m=1
    sol=[(i,0) for i in range(len(reps))]
    stats=[]
    for f,M,checks in STEPS:
        if not sol:break
        prev=len(sol)
        sol=[(i,k+j*m)for i,k in sol for j in range(f)]
        assert M==f*m
        for p,sg in checks:
            if not sol:break
            if (D%p)==0 or pow(D,(p-1)//2,p)!=sg%p:continue
            d=D%p
            unit=r%p,s%p
            period=p-sg
            assert power(unit,period,d,p)==(1,0)
            sq=squares(p) if p<5000 else None
            t=c*pow(a,-1,p)%p
            w=(1-t)*n%p
            red={}
            for i in {e[0] for e in sol}:red[i]=reps[i][0]%p,(a*reps[i][1])%p
            nextsol=[]
            cached={}
            for i,k in sol:
                x,y=red[i]
                e=k%period
                if e not in cached:cached[e]=power(unit,e,d,p)
                u,v=cached[e]
                z=(u*x+v*y)%p
                val=(t*z*z+w)%p
                if (sq[val] if sq is not None else pow(val,(p-1)//2,p)<=1):nextsol.append((i,k))
            sol=nextsol
            # Every subsequent test can only remove indices. Keep some slack to avoid oversieving.
            if len(sol)<=1 or (M>10**7 and len(sol)<=min(prev,18)):break
        if verbose:stats.append((f,len(sol)))
        if len(sol)>200000:raise ValueError((a,b,c,n,f,len(sol)))
        m=M
    if verbose:print('input',a,b,c,n,'orbits',len(reps),'steps',stats,flush=True)
    unresolved=[]
    for i,k in sol:
        if k>=BOUND:continue
        if k>100:
            unresolved.append((i,k))
            continue
        x,y=reps[i]
        for j in range(k):
            x,y=r*x+a*s*y,b*s*x+r*y
        d=(x*x-n)//a
        if d<=0 or d in (a,b,c) or c*d+n<0:continue
        if isqrt(c*d+n)**2==c*d+n:unresolved.append((i,k))
    return len(reps),len(sol),unresolved

if __name__=='__main__':
    import sys
    for i,t in enumerate(triples()):
        if len(sys.argv)>1 and i>=int(sys.argv[1]):break
        print(i,t,test(*t,verbose=i==0),flush=True)
