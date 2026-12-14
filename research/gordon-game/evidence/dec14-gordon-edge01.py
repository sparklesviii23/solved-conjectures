"""Two-fifths edge cases and pressure-based repair. Python 3, no third-party modules."""
from collections import Counter
from functools import lru_cache


def check(k):
    p=2*(5*k//2)+1
    def bit(A):
        return sum(1<<v for v in set(A))
    def arcs(x,D,Y):
        for d in range(1,p):
            z=(x+d)%p
            if D>>d&1 and Y>>z&1:
                yield d,z,D^(1<<d),Y^(1<<z)
    @lru_cache(None)
    def winning(x,D,Y):
        return any(not winning(y,E,Z) for _,y,E,Z in arcs(x,D,Y))

    C=Counter()
    def walk(i,D,Y):
        C['calls']+=1
        x=3*k+i
        for d,y,D1,Y1 in arcs(x,D,Y):
            C['white']+=1
            if k in (2,4,6) and i>=k-3:
                assert winning(y,D1,Y1)
                continue
            if i<k-1:
                j=min(d-1,p-d)
                assert k<=j<=2*k-2
                e=(1-d)%p
                assert D1>>e&1 and Y1>>(x+1)&1 and (y+e)%p==x+1
                walk(i+1,D1^(1<<e),Y1^(1<<(x+1)))
                continue
            assert i==k-1 and y==2*k and d==p-(2*k-1)
            assert D1==bit(range(2*k+1,p-2*k+1))
            C['orphan']+=1
            b=0 if Y1>>(4*k+1)&1 else 1
            z=4*k+1+b
            e=z-y
            assert D1>>e&1 and Y1>>z&1
            for f,u,D2,Y2 in arcs(z,D1^(1<<e),Y1^(1<<z)):
                C['long']+=1
                assert b==0 and u==2*k+1
                v=4*k+3
                g=v-u
                assert D2>>g&1 and Y2>>v&1
                assert not list(arcs(v,D2^(1<<g),Y2^(1<<v)))

    walk(0,bit(set(range(k+1,p-k+1))-{2*k}),bit(set(range(2*k,p))-{3*k}))
    print(k,dict(C),winning.cache_info().currsize,flush=True)


if __name__=='__main__':
    for k in range(2,12):
        check(k)
