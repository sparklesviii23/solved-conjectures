"""Walecki address-pair continuation: literal vertex and color replay."""
from collections import Counter
from functools import lru_cache


def check(n,k,r,C):
    p=2*n+1
    P=[j//2 if j%2==0 else k-1-j//2 for j in range(k)]
    P+= [k+x for x in reversed(P)]
    assert P[-1]==k and len(P)==2*k
    P.append(k+r)
    I=[(b-a)%p for a,b in zip(P,P[1:])]
    assert len(P)==len(set(P)) and all(0<=x<p for x in P)
    assert len(I)==len(set(I)) and 0 not in I
    X=P[-1]
    bit=lambda A:sum(1<<i for i in A)
    D=((1<<p)-2)^bit(I)
    Y=((1<<p)-1)^bit(P)
    assert D==bit(set(range(k+1,p+1-k))-{r})
    C['boards']+=1

    @lru_cache(None)
    def run(x,D,Y):
        C['states']+=1
        assert 0<=x-X<=r-k-1
        options=0
        for d in range(1,p):
            y=(x+d)%p
            if not(D>>d&1 and Y>>y&1):continue
            options+=1
            j=min(d-1,p-d)
            assert k<=j<=r-2
            assert y<X or y>=X+k+1
            e=(1-d)%p
            assert d!=e and D>>e&1
            z=(y+e)%p
            assert z==x+1 and z!=y and Y>>z&1
            C['replies']+=1
            run(z,D^(1<<d)^(1<<e),Y^(1<<y)^(1<<z))
        if options==0:C['terminal']+=1
    run(X,D,Y)
    run.cache_clear()


if __name__=='__main__':
    C=Counter()
    for n in range(3,37):
        for k in range(2,n):
            for r in range(max(k+1,n-k//2),min(n,2*k-1)+1):
                check(n,k,r,C)
    assert C==Counter(boards=1941,states=4311364,terminal=970228,replies=6558565)
    print(dict(C))
