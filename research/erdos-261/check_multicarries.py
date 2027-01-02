"""Centered block arithmetic and exact endpoint checks. Keep assertions enabled."""
from random import Random


def D(x):
    assert x>=0
    a=0
    while x:
        b=x&-x
        a+=(b.bit_length()-1)*b
        x-=b
    return a


def signed(x):
    return D(x) if x>=0 else 2-D(-x-1)


def centered(x,m,L):
    N=1<<m
    y=x
    a=[]
    for i in range(L):
        y,r=divmod(y+N//2,N)
        a.append(r-N//2)
    a.append(y)
    assert sum(z<<(i*m) for i,z in enumerate(a))==x
    e,G=0,0
    for i,z in enumerate(a):
        u=z-e
        B=signed(u)-2*e
        assert B==(-signed(-z) if e else signed(z))
        G+=(i*m*z+B)<<(i*m)
        e=int(u<0)
    assert not e and G==D(x)
    return a


def eligible(m,c,L):
    return 4*(3*(abs(c)+(L+2)*m+4))**(L+1)<1<<m


def build(m,c,L,t):
    assert c in (0,-2) and 0<=t<m and L>=1
    a=[1]
    for i in range(L,0,-1):
        a.append((i*m-c-t)*a[-1]+D(a[-1]))
    a.reverse()
    return a,a[0]-(3 if c==0 else 1)*(1<<t)


def bisect_t(m,c,L):
    lo,hi=0,m
    while lo<hi:
        t=(lo+hi)//2
        if build(m,c,L,t)[1]>0:lo=t+1
        else:hi=t
    if lo==m:return None
    a,rem=build(m,c,L,lo)
    if rem:return None
    x=sum(v<<(m*i) for i,v in enumerate(a))
    s=(L+1)*m-lo-1
    d=x>>lo
    q=(1<<s)-d
    H=(1<<m)+c
    assert (d<<lo)==x and d%2 and 0<q<1<<s
    assert H*q-D(q)==(H-s)<<s
    assert centered(x,m,L)==a
    return (lo,s,q)


def direct(n,H):
    # All strict integer states at each level, keeping counts of prefixes.
    states={n:(1,0)}
    for j in range(n+1,H):
        W={}
        for r,(cnt,q) in states.items():
            for e in (0,1):
                u=2*r-j*e
                if 0<u<j+2:
                    W[u]=(W.get(u,(0,0))[0]+cnt,2*q+e)
        states=W
        assert len(states)<=2
    if H%2 or H//2 not in states:return 0,0
    cnt,q=states[H//2]
    return cnt,2*q+1


if __name__=="__main__":
    rng=Random(261)
    for i in range(12000):
        m=rng.randrange(5,38)
        L=rng.randrange(1,10)
        x=rng.randrange(1,1<<((L+1)*m-1))
        centered(x,m,L)
        t=rng.randrange(m)
        z=rng.randrange(-1000000,1000000)
        assert signed(z<<t)==(signed(z)+t*z)<<t
    tested=success=0
    cases={(m,1) for m in range(22,95)}
    cases|={(m,L) for m in (64,96,129,160,256) for L in range(2,7)}
    cases|={(3*(1<<j)+j,1) for j in (5,6,7)}
    cases|={((1<<j)-2+j,1) for j in (5,6,7)}
    for m,L in sorted(cases):
        for c in (-11,-4,-2,-1,0,1,2,13):
            if not eligible(m,c,L):continue
            val=bisect_t(m,c,L) if c in (0,-2) else None
            if c in (0,-2):
                heights=[build(m,c,L,t)[1] for t in range(m)]
                assert all(i>j for i,j in zip(heights,heights[1:]))
            H=(1<<m)+c
            for t in range(m):
                s=(L+1)*m-t-1
                cnt,q=direct(H-s,H)
                assert cnt==int(val is not None and val[0]==t)
                if cnt:
                    assert val[1:]==(s,q)
                    success+=1
                tested+=1
    print("PASS 12000 centered expansions and signed shifts,",tested,
          "exact endpoint comparisons,",success,"successes")
