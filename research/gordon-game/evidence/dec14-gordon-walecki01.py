"""Ordinary-coordinate replay. Python 3 standard library; leave assertions on."""
from collections import Counter
from functools import lru_cache


def check(n,k,counts):
    p=2*n+1
    path=[i//2 if i%2==0 else k-1-i//2 for i in range(k)]
    path+= [k+v for v in path[::-1]]
    path+=[2*k+1]
    colors=[(y-x)%p for x,y in zip(path,path[1:])]
    assert path[0]==0 and all(0<=x<p for x in path)
    assert len(path)==len(set(path))==2*k+1
    assert len(colors)==len(set(colors))==2*k and 0 not in colors
    bits=lambda xs:sum(1<<x for x in set(xs))
    V=(1<<p)-1
    D=V^1^bits(colors)
    Y=V^bits(path)
    assert D==bits([p-k,*range(k+2,p-k)])
    counts['boards']+=1

    @lru_cache(None)
    def walk(x,D,Y,a,t):
        counts['calls']+=1
        assert x==2*k+a+t and 1<=a+t<k
        assert D>>(p-k)&1 and not (Y>>x&1)
        for u in range(n-k):
            pair=D&bits([n+1-u,n+1+u])
            if u<t:assert pair==0
            elif u==t:assert pair==(1<<(n+1-u))
            else:assert pair.bit_count() in (0,2)
        legal=0
        for d in range(1,p):
            y=(x+d)%p
            if not((D>>d&1) and (Y>>y&1)):continue
            legal+=1
            assert y==x+d and d>=k+2
            D1=D^(1<<d)
            Y1=Y^(1<<y)
            if d==n+1-t:
                counts['special']+=1
                t1=next(u for u in range(t+1,n-k) if D1>>(n+1+u)&1)
                assert t<t1<=a<=n-2*k-1
                b=n+1+t1
            else:
                counts['ordinary']+=1
                t1=t
                b=(1-d)%p
            z=(y+b)%p
            assert D1>>b&1 and Y1>>z&1
            walk(z,D1^(1<<b),Y1^(1<<z),a+1,t1)
        if not legal:counts['leaves']+=1

    walk(path[-1],D,Y,1,0)
    walk.cache_clear()


if __name__=='__main__':
    c=Counter()
    for n in range(3,25):
        for k in range(2,n):
            if 2*(n-k)**2<=3*k*k:check(n,k,c)
    assert c==Counter(boards=153,calls=95858,leaves=21623,ordinary=149433,special=3)
    print(dict(c))
