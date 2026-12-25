"""Exact generalized Pell orbits for extension of a pair."""
from math import gcd,isqrt,prod
from functools import lru_cache

def factor(n):
    p=2
    while p*p<=n:
        a=0
        while n%p==0:
            n//=p
            a+=1
        if a:yield p,a
        p=3 if p==2 else p+2
    if n>1:yield n,1

def prime_roots(d,p):
    d%=p
    if p==2 or not d:return [d]
    if pow(d,(p-1)//2,p)!=1:return []
    if p%4==3:x=pow(d,(p+1)//4,p)
    else:
        z=2
        while pow(z,(p-1)//2,p)==1:z+=1
        q=p-1
        while not q%2:q//=2
        c=pow(z,q,p)
        x=pow(d,(q+1)//2,p)
        t=pow(d,q,p)
        while t!=1:
            a=t;i=0
            while a!=1:
                a=(a*a)%p;i+=1
            g=c
            assert pow(g,1<<i,p)!=1
            while pow(g,1<<(i+1),p)!=1:g=g*g%p
            x=x*g%p
            c=g*g%p
            t=t*c%p
    assert x*x%p==d
    return [x,p-x]

def root_lifts(d,p,n):
    if n==0:return [0]
    m=p
    sol=prime_roots(d,p)
    for i in range(1,n):
        new=[]
        for x in sol:
            rhs=(d-x*x)//m%p
            if (2*x)%p:
                new.append(x+m*(rhs*pow(2*x,-1,p)%p))
            elif not rhs:
                new.extend(x+m*t for t in range(p))
        sol=new
        m*=p
    return sol

def roots(d,fac):
    # Return h, m, k for all square divisors h^2, m=prod(fac)/h^2, k^2=d mod m.
    values=[(1,1,0)]
    for p,s in fac.items():
        new=[]
        for a in range(s//2+1):
            exponent=s-2*a
            q=p**exponent
            rs=root_lifts(d,p,exponent)
            for h,m,k in values:
                for r in rs:
                    new.append((h*p**a,m*q,k+m*((r-k)*pow(m,-1,q)%q)))
        values=new
    return values

def convergent(D,m,k,sign):
    """Produce one element of norm sign*m with residue k, or certify absence."""
    root=isqrt(D)
    assert root*root<D and (k*k-D)%m==0
    p,q=-k,m
    u0,u1,v0,v1=0,1,1,0
    parity=-1
    seen=set()
    while (p,q,parity) not in seen:
        seen.add((p,q,parity))
        f=(p+root+(q<0))//q
        u0,u1=u1,u0+f*u1
        v0,v1=v1,v0+f*v1
        p=f*q-p
        assert (D-p*p)%q==0
        q=(D-p*p)//q
        if parity*q==sign:
            U=m*u1+k*v1
            assert U*U-D*v1*v1==sign*m
            return U,v1
        parity=-parity
    if m==1 and sign==1:raise RuntimeError('missing fundamental solution')

@lru_cache(maxsize=96)
def orbits(a,b,n):
    assert 0<a<b and n!=0
    D=a*b
    r,s=convergent(D,1,0,1)
    assert r>1 and s>0 and r*r-D*s*s==1
    fac={}
    for val in (abs(n),b,b-a):
        for p,e in factor(val):fac[p]=fac.get(p,0)+e
    reps=set()
    for h,m,k in roots(D,fac):
        sol=convergent(D,m,k,1 if n>0 else -1)
        if sol is None:continue
        u,v=sol
        u*=h
        v*=h
        if u%b:continue
        x,y=u//b,v
        if (x*x-n)%a:continue
        if (x if n>0 else y)<0:x,y=-x,-y
        while x<0 or y<0:x,y=r*x+a*s*y,b*s*x+r*y
        while r*x>=a*s*y and r*y>=b*s*x:x,y=r*x-a*s*y,r*y-b*s*x
        assert b*x*x-a*y*y==n*(b-a)
        assert not (x*x-n)%a
        reps.add((x,y))
    return (r,s),sorted(reps)

def triples():
    from pathlib import Path
    for f in sorted(Path(__file__).parent.glob('*triples*1e8.txt')):
        n=int(f.stem.split('_n')[1].split('_')[0])
        for line in f.read_text().splitlines():
            if line.startswith('T'):
                a,b,c=map(int,line.split()[1:])
                assert all(isqrt(x*y+n)**2==x*y+n for x,y in [(a,b),(a,c),(b,c)])
                yield a,b,c,n

if __name__=='__main__':
    from collections import Counter
    count,largest=Counter(),Counter()
    for i,(a,b,c,n) in enumerate(triples()):
        (r,s),reps=orbits(a,b,n)
        count[n]+=len(reps)
        largest[n]=max(largest[n],r.bit_length())
        assert any((x*x-n)//a==c or r*x+a*s*y<=isqrt(a*c+n) for x,y in reps)
    print(i+1,count,largest,orbits.cache_info())
